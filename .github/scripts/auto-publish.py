#!/usr/bin/env python3
"""Monks Of Market scheduled auto-publish (runs inside GitHub Actions).

Picks the earliest row in scheduled/queue.json that is not yet live AND
whose publish_date has arrived (IST), then stages it for release:
  1. copies scheduled/<row>/article.md  -> the repo article path
  2. copies scheduled/<row>/schema.json -> the repo schema path
     Both copies are stamped with the REAL publish date (the IST date of
     the run, not the Nov 2026 build date the staged files carry, and
     not the queue publish_date if the run is late): frontmatter `date:`,
     the visible "*By Kaizen · <date> · Monks Of Market*" byline, and the
     schema Article node's datePublished + dateModified. Everything
     else is byte-identical to the staged files.
  3. merges the row's wiring into src/pages/articles/[...slug].astro:
     - adds the schema import (after the last schema import)
     - adds 'slug_key': Import to the schemaBySlug map
     - adds the tool-CTA branch before the fallback CTA
  4. appends a line to scheduled/publish-log.md

Safety rules (never broken):
  - exactly ONE article per run, strictly in queue order, never skipped
  - a row whose publish_date is in the future is never published early
  - a row flagged amazon_placeholder (placeholder Amazon buy links, no
    Associates IDs) is REFUSED: exit 2, nothing is written, nothing is
    pushed. A human must fix the staged files first.
  - if the route file's structure is not as expected (import block,
    schemaBySlug map, CTA fallback missing), exit 1 without writing.
  - if the staged date patterns are not exactly as expected (one
    frontmatter `date: YYYY-MM-DD`, one byline carrying the same date
    in long form, one schema Article node whose datePublished equals
    it), exit 1 without writing — never publish backdated. The staged
    files under scheduled/ are never modified; only the copies that
    land in src/ carry the stamped date.
  - --dry-run prints what would happen (including the date that would
    be stamped) and writes nothing.

The workflow commits + pushes afterwards, runs `npm run build` BEFORE
pushing (a failed build publishes nothing), then curls the live URL.
Exit codes: 0 published / nothing due / queue complete; 1 structural
error; 2 blocked (placeholder links).
"""
import copy
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QUEUE_PATH = ROOT / "scheduled" / "queue.json"
ROUTE_PATH = ROOT / "src/pages/articles" / "[...slug].astro"
LOG_PATH = ROOT / "scheduled" / "publish-log.md"

IST = timezone(timedelta(hours=5, minutes=30))
CTA_FALLBACK = "  : { href: '/tools/crypto-futures/', label: 'Calculate your futures costs' };"


def today_ist() -> str:
    return datetime.now(timezone.utc).astimezone(IST).date().isoformat()


def fail(msg: str, code: int = 1) -> int:
    print(f"AUTO-PUBLISH ERROR: {msg}")
    return code


MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November",
               "December"]


def long_date(iso: str) -> str:
    """'2026-12-28' -> '28 December 2026' (the byline's format)."""
    d = date.fromisoformat(iso)
    return f"{d.day} {MONTH_NAMES[d.month - 1]} {d.year}"


def stamp_publish_date(article: str, schema: str, today: str) -> tuple[str, str, str]:
    """Stamp the real publish date into copies of the staged files.

    Rewrites exactly three things, preserving every other byte:
      - frontmatter `date: YYYY-MM-DD`            -> today
      - byline `*By Kaizen · D Month YYYY · ...*` -> today (long form)
      - schema Article datePublished              -> today, and
        dateModified set to today (rewritten if present, inserted
        right after datePublished if absent — no staged row has one)
    The staged trio must agree on the original build date. Any pattern
    mismatch raises ValueError; the caller exits 1 and writes nothing,
    so an article can never go live backdated by accident.
    Returns (stamped_article, stamped_schema, original_date).
    """
    date.fromisoformat(today)  # validate the stamp itself

    # --- article frontmatter date -------------------------------------
    fm_match = re.match(r"---\n(.*?)\n---(?=\n|$)", article, re.S)
    if not fm_match:
        raise ValueError("article.md: frontmatter block not found")
    fm = fm_match.group(1)
    fm_dates = re.findall(r"^date: (\d{4}-\d{2}-\d{2})$", fm, re.M)
    if len(fm_dates) != 1:
        raise ValueError(f"article.md: expected exactly one frontmatter "
                         f"'date: YYYY-MM-DD' line, found {len(fm_dates)}")
    original = fm_dates[0]
    date.fromisoformat(original)  # must be a real calendar date
    new_fm, n = re.subn(r"^date: \d{4}-\d{2}-\d{2}$", f"date: {today}",
                        fm, count=1, flags=re.M)
    if n != 1:
        raise ValueError("article.md: frontmatter date rewrite failed")
    article = article[:fm_match.start(1)] + new_fm + article[fm_match.end(1):]

    # --- visible byline date (must carry the same original date) -------
    byline_old = f"*By Kaizen · {long_date(original)} · Monks Of Market*"
    byline_new = f"*By Kaizen · {long_date(today)} · Monks Of Market*"
    if article.count(byline_old) != 1:
        raise ValueError(f"article.md: expected exactly one byline "
                         f"{byline_old!r}, found {article.count(byline_old)}")
    article = article.replace(byline_old, byline_new, 1)

    # --- schema Article node (semantic check before textual edit) -----
    try:
        data = json.loads(schema)
    except json.JSONDecodeError as exc:
        raise ValueError(f"schema.json: invalid JSON ({exc})") from exc
    if not isinstance(data, dict):
        raise ValueError("schema.json: top level is not a JSON object")
    nodes = data.get("@graph")
    if nodes is None:
        nodes = [data]
    if not isinstance(nodes, list):
        raise ValueError("schema.json: @graph is not a list")
    article_idx = [i for i, node in enumerate(nodes)
                   if isinstance(node, dict)
                   and (node.get("@type") == "Article"
                        or (isinstance(node.get("@type"), list)
                            and "Article" in node["@type"]))]
    if len(article_idx) != 1:
        raise ValueError(f"schema.json: expected exactly one Article node, "
                         f"found {len(article_idx)}")
    node = nodes[article_idx[0]]
    if node.get("datePublished") != original:
        raise ValueError(f"schema.json: Article datePublished "
                         f"{node.get('datePublished')!r} does not match "
                         f"frontmatter date {original!r}")
    has_modified = "dateModified" in node
    if has_modified and not isinstance(node["dateModified"], str):
        raise ValueError("schema.json: Article dateModified is not a string")

    # --- schema textual edit (indent/comma preserved, rest untouched) --
    pub_pattern = rf'^( *)"datePublished": "{re.escape(original)}"(,?)$'
    pub_matches = re.findall(pub_pattern, schema, re.M)
    if len(pub_matches) != 1:
        raise ValueError(f"schema.json: expected exactly one "
                         f"'\"datePublished\": \"{original}\"' line, "
                         f"found {len(pub_matches)}")
    indent, comma = pub_matches[0]
    mod_pattern = r'^( *)"dateModified": "[^"]*"(,?)$'
    mod_matches = re.findall(mod_pattern, schema, re.M)
    if has_modified and len(mod_matches) != 1:
        raise ValueError(f"schema.json: Article has dateModified but found "
                         f"{len(mod_matches)} '\"dateModified\": \"...\"' lines")
    if not has_modified and mod_matches:
        raise ValueError("schema.json: a dateModified line exists outside "
                         "the Article node — refusing to guess")
    if has_modified:
        schema, n = re.subn(pub_pattern,
                            rf'\g<1>"datePublished": "{today}"\g<2>',
                            schema, count=1, flags=re.M)
        if n != 1:
            raise ValueError("schema.json: datePublished rewrite failed")
        schema, n = re.subn(mod_pattern,
                            rf'\g<1>"dateModified": "{today}"\g<2>',
                            schema, count=1, flags=re.M)
        if n != 1:
            raise ValueError("schema.json: dateModified rewrite failed")
    elif comma:
        schema, n = re.subn(
            pub_pattern,
            f'{indent}"datePublished": "{today}",\n'
            f'{indent}"dateModified": "{today}",',
            schema, count=1, flags=re.M)
        if n != 1:
            raise ValueError("schema.json: datePublished rewrite failed")
    else:  # datePublished is the last key: it gains a comma, the new
        # dateModified line takes its place as the last key.
        schema, n = re.subn(
            pub_pattern,
            f'{indent}"datePublished": "{today}",\n'
            f'{indent}"dateModified": "{today}"',
            schema, count=1, flags=re.M)
        if n != 1:
            raise ValueError("schema.json: datePublished rewrite failed")

    # --- verify: stamped schema parses and differs ONLY in the dates --
    expected = copy.deepcopy(data)
    expected_nodes = expected.get("@graph")
    if expected_nodes is None:
        expected_nodes = [expected]
    expected_nodes[article_idx[0]]["datePublished"] = today
    expected_nodes[article_idx[0]]["dateModified"] = today
    if json.loads(schema) != expected:
        raise ValueError("schema.json: stamped schema differs from the "
                         "staged schema beyond datePublished/dateModified")
    return article, schema, original


def main() -> int:
    dry = "--dry-run" in sys.argv
    if not QUEUE_PATH.exists():
        return fail("scheduled/queue.json not found — nothing staged yet.")
    queue = json.loads(QUEUE_PATH.read_text())
    today = today_ist()

    picked = None
    for entry in queue:
        if (ROOT / entry["article_repo_path"]).exists():
            continue  # already live
        if entry["publish_date"] <= today:
            picked = entry
        else:
            print(f"Nothing due: next is row #{entry['row']} {entry['slug']} "
                  f"on {entry['publish_date']} (today {today}).")
            return 0
        break
    if picked is None:
        print("Queue complete: every staged bundle is live.")
        return 0

    if picked.get("amazon_placeholder"):
        return fail(
            f"BLOCKED row #{picked['row']} {picked['slug']} ({picked['title']}): "
            f"{picked.get('amazon_placeholder_count', '?')} placeholder Amazon buy link(s) "
            f"with no Associates IDs. Fix the staged files (real IDs + rel=\"sponsored\") "
            f"and clear the flag in scheduled/queue.json before this row can go live.", 2)

    row = picked["row"]
    staged_article = ROOT / "scheduled" / str(row) / "article.md"
    staged_schema = ROOT / "scheduled" / str(row) / "schema.json"
    if not staged_article.exists() or not staged_schema.exists():
        return fail(f"row #{row}: staged files missing under scheduled/{row}/")
    article_dest = ROOT / picked["article_repo_path"]
    schema_dest = ROOT / picked["schema_repo_path"]

    # Stamp the real publish date (IST date of this run) into the copies
    # that will land in src/. Done before any write — including on
    # --dry-run, so a dry run validates the patterns and reports the
    # date it would stamp. A mismatch refuses the publish entirely.
    try:
        stamped_article, stamped_schema, build_date = stamp_publish_date(
            staged_article.read_bytes().decode("utf-8"),
            staged_schema.read_bytes().decode("utf-8"),
            today)
    except (ValueError, UnicodeDecodeError) as exc:
        return fail(f"row #{row}: date stamping failed — {exc}. Refusing "
                    f"to publish backdated; fix the staged files under "
                    f"scheduled/{row}/ first.")

    route = ROUTE_PATH.read_text()
    imp = picked["schema_import"]
    schema_file = picked["schema_file"]
    slug_key = picked["slug_key"]
    import_line = f"import {imp} from './{schema_file}';"
    map_entry = f"  '{slug_key}': {imp},"
    cta_branch = (f"  : slug === '{slug_key}'\n"
                  f"  ? {{ href: '{picked['cta_href']}', label: '{picked['cta_label']}' }}")

    # --- validate the route structure before touching it -----------------
    imports = list(re.finditer(r"^import \w+ from '\./article-schema-[^']+\.json';$",
                               route, re.M))
    if not imports:
        return fail("route file: no schema imports found.")
    map_start = route.find("const schemaBySlug = {")
    map_end = route.find("\n};", map_start)
    if map_start < 0 or map_end < 0:
        return fail("route file: schemaBySlug map not found.")
    if CTA_FALLBACK not in route:
        return fail("route file: CTA fallback line not found.")

    if import_line in route and map_entry in route and cta_branch in route:
        print(f"Row #{row} wiring already present in route file — nothing to merge.")
    else:
        if import_line not in route:
            pos = imports[-1].end()
            route = route[:pos] + "\n" + import_line + route[pos:]
        if map_entry not in route:
            map_start = route.find("const schemaBySlug = {")
            map_end = route.find("\n};", map_start)
            route = route[:map_end] + "\n" + map_entry + route[map_end:]
        if cta_branch not in route:
            route = route.replace(CTA_FALLBACK, cta_branch + "\n" + CTA_FALLBACK, 1)
        # re-verify: each piece exactly once
        for piece, name in [(import_line, "import"), (map_entry, "map entry"),
                            (cta_branch, "CTA branch")]:
            if route.count(piece) != 1:
                return fail(f"route merge failed: {name} occurs "
                            f"{route.count(piece)}x, expected 1x.")

    print(f"PUBLISH row #{row}: {picked['slug']} — {picked['title']}")
    print(f"  date: {picked['publish_date']} (today {today})  url: {picked['url']}")
    print(f"  stamp: {build_date} -> {today} (frontmatter date, byline, "
          f"schema datePublished + dateModified)")
    print(f"  article: {picked['article_repo_path']}")
    print(f"  schema:  {picked['schema_repo_path']}")
    print(f"  route:   +import {imp}, +map '{slug_key}', +CTA {picked['cta_href']}")
    if dry:
        print("DRY RUN — no files written.")
        return 0

    article_dest.parent.mkdir(parents=True, exist_ok=True)
    schema_dest.parent.mkdir(parents=True, exist_ok=True)
    article_dest.write_bytes(stamped_article.encode("utf-8"))
    schema_dest.write_bytes(stamped_schema.encode("utf-8"))
    ROUTE_PATH.write_text(route)
    with open(LOG_PATH, "a") as f:
        f.write(f"| {today} | {row} | {picked['slug']} | {picked['title']} |\n")

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a") as f:
            f.write(f"published=true\nslug={picked['slug']}\n"
                    f"row={row}\nurl={picked['url']}\n"
                    f"title={picked['title']}\n")
    print("Staged for commit (workflow pushes after the build check).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
