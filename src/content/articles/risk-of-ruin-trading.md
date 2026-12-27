---
title: "Risk of Ruin in Trading: Formula, Examples & Calculator"
description: "A winning strategy can still kill your account: at 10% risk, ruin is a 54% coin flip. Formula, three worked examples, and sizing rules that keep you alive."
meta_description: "A winning strategy can still kill your account: at 10% risk, ruin is a 54% coin flip. Formula, three worked examples, and sizing rules that keep you alive."
date: 2026-10-04
author: Kaizen
tag: "Trading mathematics · Risk"
keywords: ["risk of ruin trading", "risk of ruin calculator", "how to calculate risk of ruin", "position sizing risk of ruin", "trading risk management"]
---

## Risk of Ruin: The Probability Your Account Dies Before Your Edge Pays

Risk of ruin is the probability that your trading account hits zero — or a loss threshold you define as ruin — before a winning strategy has enough trades for its edge to pay off. At 10% risk per trade, even a winning strategy carries a ~54% chance of ruin.

The whole article in one line: **ruin is controlled by position size, not luck.** Two traders can run the exact same strategy, with the exact same win rate and the exact same entries, and one survives for years while the other blows up in a month. The difference is never the market. It is how much each of them risked per trade.

Risk of ruin turns that gut feeling into a number. It answers one question: *given your win rate, your average win and loss, and the share of your account you risk per trade — what are the odds this account eventually dies?* Once you can compute that, sizing stops being a feeling. It becomes arithmetic.

### A simple analogy: the coin-flip gambler with a finite wallet

Imagine two gamblers flipping the same biased coin. It lands heads 55% of the time, and every correct call pays 1:1. Both gamblers have an edge — over enough flips, both should win money.

The first gambler bets 1% of his wallet on every flip. The second bets 25%.

The second gambler's wallet will, with near certainty, hit zero on an ordinary losing streak — and losing streaks are ordinary. Ten losses in a row at 45% loss probability is not freak bad luck; it is a scheduled event. At 25% per flip, a 10-loss streak leaves the wallet at roughly 5.6% of its starting size (0.75^10), deep in territory no recovery can fix. The first gambler, betting 1%, loses about 9.6% on the same streak and keeps playing.

Same coin. Same edge. Same streak. One wallet survives, one dies. That is risk of ruin: **the edge was never the problem — the bet size was.**

## The Math, Explained Gently: Win Rate, Reward-to-Risk, and Risk Per Trade

Risk of ruin is computed from three inputs. Label each one before you touch the formula:

- **W — win rate.** The fraction of your trades that win, as a decimal. 45% win rate means W = 0.45.
- **L — loss rate.** Simply 1 − W. At 45% wins, L = 0.55.
- **Rp — payoff ratio.** Your average win divided by your average loss. A strategy that wins ₹2,000 on average and loses ₹1,000 on average has Rp = 2 (a 2:1 reward-to-risk).
- **Risk fraction — the share of your account risked per trade.** Risking 2% per trade means a risk fraction of 0.02, and U = 1 / 0.02 = 50. Think of U as "how many consecutive losses it takes to lose the account" — the number of units your account is divided into.

The formula, used consistently from here on:

**A = (W × Rp − L) / (W × Rp + L)**

**Risk of Ruin = ((1 − A) / (1 + A))^U**

A is your edge compressed into a single number between −1 and 1. When A is positive, you have a mathematical edge; the bigger A, the stronger it is. When A is zero or negative, the strategy has no edge, and ruin is not a probability — it is a certainty (more on that in the next section).

One useful companion number: the **break-even win rate = 1 / (1 + R)**, where R is your reward-to-risk ratio. At 2:1, you break even winning just 1/(1+2) = 33.3% of trades. Anything above that, before costs, is edge.

Notice what's missing from the formula: entries, indicators, timeframes, markets. Risk of ruin doesn't care *how* you make your edge. It cares that the edge exists — and how hard you bet on it.

### Expectancy comes first: negative expectancy cannot be sized away

Before computing ruin, compute [expectancy](/articles/what-is-trading-expectancy/):

**Expectancy = (win rate × average win) − (loss rate × average loss)**

This is your expected profit per trade, in rupees. If it is positive, the strategy earns money per trade on average. If it is negative, the strategy loses money per trade on average — and **no position size on earth can fix that.** Look at the formula: with negative expectancy, the numerator of A (W × Rp − L) goes negative, and the whole ruin calculation collapses to 100%. Small bets do not save a losing strategy; they only make it die slower.

Most traders get this order backwards. They ask "how much should I risk?" before asking "does this make money per trade?" The formula is blunt: positive expectancy is the entry ticket. Sizing decides whether you survive long enough to collect.

<figure class="article-visual" data-reveal>
<svg viewBox="0 0 680 300" role="img" aria-label="Trading expectancy breakdown bar chart — average wins vs average losses vs costs per trade" class="viz viz-bars">
<line x1="380" y1="22" x2="380" y2="258" stroke="#21332b" stroke-width="1"/>
<rect x="380" y="38" width="216" height="34" rx="6" fill="#14d991" fill-opacity="0.85" class="bar-grow" style="--w:216px"/>
<text x="150" y="60" text-anchor="end" fill="#92a59c" font-size="12">Avg-win contribution</text>
<text x="604" y="60" text-anchor="start" fill="#14d991" font-size="13" font-weight="700" font-family="monospace">+₹900</text>
<rect x="248" y="100" width="132" height="34" rx="6" fill="#ff4f65" fill-opacity="0.85" class="bar-grow" style="--w:132px"/>
<text x="150" y="122" text-anchor="end" fill="#92a59c" font-size="12">Avg-loss drag</text>
<text x="240" y="122" text-anchor="end" fill="#ff4f65" font-size="13" font-weight="700" font-family="monospace">−₹550</text>
<rect x="364.9" y="162" width="15.1" height="34" rx="6" fill="#f6bd52" fill-opacity="0.85" class="bar-grow" style="--w:15.1px"/>
<text x="150" y="184" text-anchor="end" fill="#92a59c" font-size="12">Cost drag</text>
<text x="356.9" y="184" text-anchor="end" fill="#f6bd52" font-size="13" font-weight="700" font-family="monospace">−₹63</text>
<line x1="448.9" y1="22" x2="448.9" y2="258" stroke="#14d991" stroke-width="2" stroke-dasharray="6 4"/>
<text x="448.9" y="16" text-anchor="middle" fill="#14d991" font-size="12" font-weight="700">Net expectancy: +₹287/trade</text>
</svg>
<figcaption>Expectancy per trade: wins contribute +₹900, losses drag −₹550, costs take −₹63 — leaving +₹287 of net edge.</figcaption>
</figure>

## Risk of Ruin vs Drawdown vs Going Broke in Real Life

Traders mix up three different things. Keep them separate:

- **Risk of ruin** is a *probability about the future*, computed before you trade. "Given my stats, I have a 13% chance of eventually losing this account." It is a forecast, and like all forecasts, it is only as good as its inputs.
- **Drawdown** is a *measurement of the past or present*: the peak-to-trough decline of your account, in percent. "I am down 20% from my high" is a drawdown. It is a fact, not a forecast — and a 20% drawdown does not mean your risk of ruin is 20%. The two numbers answer different questions.
- **Going broke in real life** is the *event itself*, and it is messier than any formula. Margin calls, forced liquidation by your broker, topping up the account mid-drawdown (which the formula does not model), quitting in frustration at −40% — real ruin includes psychology and plumbing the math never sees.

Risk of ruin is the cleanest of the three — which is exactly why you need to remember what it leaves out. The limitations section returns to that.

### Why a 50% drawdown is almost ruin: the recovery asymmetry

Losses and gains are not symmetric. Losing 50% requires a 100% gain just to get back to where you started — and a 100% gain is a far rarer event than a 50% loss. The deeper the hole, the steeper the walls:

| Drawdown | Gain needed to recover |
|---|---|
| 10% | 11.1% |
| 20% | 25% |
| 30% | 42.9% |
| 50% | 100% |
| 90% | 900% |

<figure class="article-visual" data-reveal>
<svg viewBox="0 0 620 380" role="img" aria-label="Drawdown recovery asymmetry chart — a 50% loss needs a 100% gain to recover" class="viz">
<rect x="84.0" y="290.5" width="34" height="29.5" rx="5" fill="#ff4f65" fill-opacity="0.8" class="bar-grow-v"/>
<text x="101.0" y="282.5" text-anchor="middle" fill="#ff4f65" font-size="12" font-weight="700">−10%</text>
<rect x="126.0" y="288.9" width="34" height="31.1" rx="5" fill="#f6bd52" fill-opacity="0.85" class="bar-grow-v"/>
<text x="143.0" y="280.9" text-anchor="middle" fill="#f6bd52" font-size="12" font-weight="700">+11%</text>
<text x="122.0" y="342" text-anchor="middle" fill="#92a59c" font-size="11">Drawdown 10%</text>
<text x="122.0" y="358" text-anchor="middle" fill="#92a59c" font-size="11">needs +11.1%</text>
<rect x="188.0" y="278.3" width="34" height="41.7" rx="5" fill="#ff4f65" fill-opacity="0.8" class="bar-grow-v"/>
<text x="205.0" y="270.3" text-anchor="middle" fill="#ff4f65" font-size="12" font-weight="700">−20%</text>
<rect x="230.0" y="273.3" width="34" height="46.7" rx="5" fill="#f6bd52" fill-opacity="0.85" class="bar-grow-v"/>
<text x="247.0" y="265.3" text-anchor="middle" fill="#f6bd52" font-size="12" font-weight="700">+25%</text>
<text x="226.0" y="342" text-anchor="middle" fill="#92a59c" font-size="11">Drawdown 20%</text>
<text x="226.0" y="358" text-anchor="middle" fill="#92a59c" font-size="11">needs +25.0%</text>
<rect x="292.0" y="268.9" width="34" height="51.1" rx="5" fill="#ff4f65" fill-opacity="0.8" class="bar-grow-v"/>
<text x="309.0" y="260.9" text-anchor="middle" fill="#ff4f65" font-size="12" font-weight="700">−30%</text>
<rect x="334.0" y="258.9" width="34" height="61.1" rx="5" fill="#f6bd52" fill-opacity="0.85" class="bar-grow-v"/>
<text x="351.0" y="250.9" text-anchor="middle" fill="#f6bd52" font-size="12" font-weight="700">+43%</text>
<text x="330.0" y="342" text-anchor="middle" fill="#92a59c" font-size="11">Drawdown 30%</text>
<text x="330.0" y="358" text-anchor="middle" fill="#92a59c" font-size="11">needs +42.9%</text>
<rect x="396.0" y="254.0" width="34" height="66.0" rx="5" fill="#ff4f65" fill-opacity="0.8" class="bar-grow-v"/>
<text x="413.0" y="246.0" text-anchor="middle" fill="#ff4f65" font-size="12" font-weight="700">−50%</text>
<rect x="438.0" y="226.7" width="34" height="93.3" rx="5" fill="#f6bd52" fill-opacity="0.85" class="bar-grow-v"/>
<text x="455.0" y="218.7" text-anchor="middle" fill="#f6bd52" font-size="12" font-weight="700">+100%</text>
<text x="434.0" y="342" text-anchor="middle" fill="#92a59c" font-size="11">Drawdown 50%</text>
<text x="434.0" y="358" text-anchor="middle" fill="#92a59c" font-size="11">needs +100%</text>
<rect x="500.0" y="231.5" width="34" height="88.5" rx="5" fill="#ff4f65" fill-opacity="0.8" class="bar-grow-v"/>
<text x="517.0" y="223.5" text-anchor="middle" fill="#ff4f65" font-size="12" font-weight="700">−90%</text>
<rect x="542.0" y="40.0" width="34" height="280.0" rx="5" fill="#f6bd52" fill-opacity="0.85" class="bar-grow-v"/>
<text x="559.0" y="32.0" text-anchor="middle" fill="#f6bd52" font-size="12" font-weight="700">+900%</text>
<text x="538.0" y="342" text-anchor="middle" fill="#92a59c" font-size="11">Drawdown 90%</text>
<text x="538.0" y="358" text-anchor="middle" fill="#92a59c" font-size="11">needs +900%</text>
<rect x="70" y="8" width="12" height="12" rx="3" fill="#ff4f65"/><text x="88" y="18" fill="#92a59c" font-size="12">Drawdown</text>
<rect x="200" y="8" width="12" height="12" rx="3" fill="#f6bd52"/><text x="218" y="18" fill="#92a59c" font-size="12">Gain needed to recover</text>
</svg>
<figcaption>The deeper the drawdown, the steeper the recovery: a 50% loss needs a 100% gain just to break even.</figcaption>
</figure>

The formula for the right column is drawdown ÷ (1 − drawdown). Read the last row twice: after a 90% drawdown, you need to multiply your remaining capital *ten times* just to break even. This is why professionals treat a 50% drawdown as near-death. It is not that recovery is impossible — it is that the mathematics of recovery has quietly turned against you, and every further loss makes it exponentially worse. Survival is not about avoiding all losses. It is about never letting a loss get big enough to trigger this asymmetry.

## How to Calculate Risk of Ruin: Three Worked Examples

We will run the same formula three times. Follow the arithmetic once and you can do it for your own trading forever.

### Example 1: Intraday NIFTY options trader (illustrative example)

*All inputs below are an illustrative example, not a real strategy's statistics.*

- W = 0.45 (45% win rate), L = 0.55
- Rp = 2 (2:1 reward-to-risk: average win twice the average loss)
- Risk per trade = 2% of the account → U = 1 / 0.02 = 50

Step 1 — compute A:

A = (0.45 × 2 − 0.55) / (0.45 × 2 + 0.55) = (0.90 − 0.55) / (0.90 + 0.55) = 0.35 / 1.45 ≈ **0.2414**

Step 2 — compute the base:

(1 − A) / (1 + A) = 0.7586 / 1.2414 ≈ **0.6111**

Step 3 — raise to U:

Risk of Ruin = 0.6111^50 ≈ 2.0 × 10⁻⁹ % — **effectively zero.**

A disciplined intraday options trader with a genuine 45% win rate and a 2:1 edge, risking 2% per trade, faces essentially no mathematical risk of ruin. The account will still suffer ugly losing streaks and drawdowns — ruin math says nothing about pain — but the account itself is not in danger. This is what correct sizing buys you.

### Example 2: Crypto futures trader (Delta Exchange context)

Same drill, different market. A crypto perps trader on an exchange like Delta Exchange, trading with leverage:

- W = 0.40, L = 0.60
- Rp = 2.5 (2.5:1 — wider targets are common in trending crypto moves)
- Risk per trade = 5% → U = 20

A = (0.40 × 2.5 − 0.60) / (0.40 × 2.5 + 0.60) = (1.00 − 0.60) / (1.00 + 0.60) = 0.40 / 1.60 = **0.25**

Base = 0.75 / 1.25 = **0.60**

Risk of Ruin = 0.60^20 ≈ **0.0037%**

At 5% risk per trade, this trader's ruin probability is 0.0037% — about 1 in 27,000. Tiny, but not zero. Drop the same trader to 2% risk (U = 50) and 0.60^50 is effectively zero. Same strategy, same market, same leverage — the extra 3% of risk per trade was buying essentially all of the ruin.

One crypto-specific note: leverage does not change the formula; it changes your risk fraction, because the fraction is computed on what the stop-loss costs you as a share of equity, not on notional size — which is exactly why leveraged traders must be stricter about sizing, not looser.

### Example 3: The caution case — same edge, destroyed by sizing

- W = 0.45, L = 0.55
- Rp = 1.3 (1.3:1 — a thinner edge, but still positive expectancy: 0.45 × 1.3 − 0.55 = +0.035 per unit risked)
- Risk per trade = 10% → U = 10

A = (0.45 × 1.3 − 0.55) / (0.45 × 1.3 + 0.55) = (0.585 − 0.55) / (0.585 + 0.55) = 0.035 / 1.135 ≈ **0.0308**

Base = 0.9692 / 1.0308 ≈ **0.9402**

Risk of Ruin = 0.9402^10 ≈ **54%**

The point, plainly: a strategy with a genuine positive edge has a **~54% chance of killing the account** — a coin flip on survival — purely because of 10% position sizing. Now run the *identical* strategy at 2% risk (U = 50): 0.9402^50 ≈ 4.6%. Same edge, same trader, same market. The only thing that changed was the bet size, and ruin fell from a coin flip to under 5%.

This is the whole article in one example. **Edge is necessary. Sizing is decisive.**

## Why Position Size Is the Whole Game: The Exponential Effect of Risk Per Trade

Take one fixed strategy — 55% win rate at 1:1 reward-to-risk (Rp = 1) — and change nothing but the risk per trade:

| Risk per trade | U | Risk of ruin |
|---|---|---|
| 10% | 10 | ~13.4% |
| 5% | 20 | ~1.8% |
| 2.5% | 40 | ~0.03% |
| 1% | 100 | ~0% |

(For this strategy, A = (0.55 − 0.45)/(0.55 + 0.45) = 0.10, so each row is 0.8182^U.)

Look at the shape of that table. It is not linear — it is exponential. Halving your risk per trade doesn't halve your ruin — it crushes it, and each successive halving crushes it harder: the first halving cuts ruin roughly sevenfold (13.4% to 1.8%), the next more than fiftyfold (1.8% to 0.03%), the next effectively to zero. Going from 10% risk to 1% — a tenfold reduction in size — collapses ruin by more than four orders of magnitude.

<figure class="article-visual" data-reveal>
<svg viewBox="0 0 620 360" role="img" aria-label="Risk of ruin vs position size curve — ruin probability collapsing as risk per trade shrinks, from 13.4% at 10% risk down to ~0% at 1%" class="viz">
<line x1="70" y1="37.3" x2="590" y2="37.3" stroke="#21332b" stroke-width="0.5"/>
<text x="62" y="41.3" text-anchor="end" fill="#92a59c" font-size="10">10%</text>
<line x1="70" y1="61.7" x2="590" y2="61.7" stroke="#21332b" stroke-width="0.5"/>
<text x="62" y="65.7" text-anchor="end" fill="#92a59c" font-size="10">1%</text>
<line x1="70" y1="86.0" x2="590" y2="86.0" stroke="#21332b" stroke-width="0.5"/>
<text x="62" y="90.0" text-anchor="end" fill="#92a59c" font-size="10">0.1%</text>
<line x1="70" y1="110.3" x2="590" y2="110.3" stroke="#21332b" stroke-width="0.5"/>
<text x="62" y="114.3" text-anchor="end" fill="#92a59c" font-size="10">0.01%</text>
<line x1="70" y1="159.0" x2="590" y2="159.0" stroke="#21332b" stroke-width="0.5"/>
<text x="62" y="163.0" text-anchor="end" fill="#92a59c" font-size="10">1e-4%</text>
<line x1="70" y1="207.7" x2="590" y2="207.7" stroke="#21332b" stroke-width="0.5"/>
<text x="62" y="211.7" text-anchor="end" fill="#92a59c" font-size="10">1e-6%</text>
<line x1="70" y1="256.3" x2="590" y2="256.3" stroke="#21332b" stroke-width="0.5"/>
<text x="62" y="260.3" text-anchor="end" fill="#92a59c" font-size="10">1e-8%</text>
<text x="70.0" y="330" text-anchor="middle" fill="#92a59c" font-size="11">0.5%</text>
<text x="190.3" y="330" text-anchor="middle" fill="#92a59c" font-size="11">1%</text>
<text x="349.4" y="330" text-anchor="middle" fill="#92a59c" font-size="11">2.5%</text>
<text x="469.7" y="330" text-anchor="middle" fill="#92a59c" font-size="11">5%</text>
<text x="590.0" y="330" text-anchor="middle" fill="#92a59c" font-size="11">10%</text>
<text x="330.0" y="350" text-anchor="middle" fill="#92a59c" font-size="11">Risk per trade</text>
<text x="14" y="167.5" text-anchor="middle" fill="#92a59c" font-size="11" transform="rotate(-90 14 167.5)">Risk of ruin (log scale)</text>
<path d="M 70.0 305.0 L 78.5 305.0 L 86.9 305.0 L 95.4 305.0 L 103.9 305.0 L 112.3 305.0 L 120.8 305.0 L 129.3 305.0 L 137.8 300.0 L 146.2 286.4 L 154.7 273.3 L 163.2 261.0 L 171.6 249.1 L 180.1 237.9 L 188.6 227.2 L 197.0 217.0 L 205.5 207.3 L 214.0 198.0 L 222.4 189.2 L 230.9 180.8 L 239.4 172.8 L 247.8 165.2 L 256.3 158.0 L 264.8 151.1 L 273.3 144.5 L 281.7 138.2 L 290.2 132.3 L 298.7 126.6 L 307.1 121.2 L 315.6 116.0 L 324.1 111.1 L 332.5 106.4 L 341.0 102.0 L 349.5 97.8 L 357.9 93.7 L 366.4 89.9 L 374.9 86.2 L 383.4 82.7 L 391.8 79.4 L 400.3 76.2 L 408.8 73.2 L 417.2 70.4 L 425.7 67.6 L 434.2 65.0 L 442.6 62.6 L 451.1 60.2 L 459.6 57.9 L 468.0 55.8 L 476.5 53.8 L 485.0 51.8 L 493.5 50.0 L 501.9 48.2 L 510.4 46.5 L 518.9 44.9 L 527.3 43.4 L 535.8 42.0 L 544.3 40.6 L 552.7 39.3 L 561.2 38.0 L 569.7 36.8 L 578.1 35.7 L 586.6 34.6" fill="none" stroke="#14d991" stroke-width="2.5" class="draw-line"/>
<circle cx="590.0" cy="34.2" r="5" fill="#14d991" stroke="#050907" stroke-width="2"/>
<text x="590.0" y="22.2" text-anchor="middle" fill="#14d991" font-size="12" font-weight="700">13.4%</text>
<circle cx="469.7" cy="55.4" r="5" fill="#14d991" stroke="#050907" stroke-width="2"/>
<text x="469.7" y="43.4" text-anchor="middle" fill="#14d991" font-size="12" font-weight="700">1.8%</text>
<circle cx="349.4" cy="97.8" r="5" fill="#14d991" stroke="#050907" stroke-width="2"/>
<text x="349.4" y="85.8" text-anchor="middle" fill="#14d991" font-size="12" font-weight="700">0.03%</text>
<circle cx="190.3" cy="225.0" r="5" fill="#14d991" stroke="#050907" stroke-width="2"/>
<text x="190.3" y="213.0" text-anchor="middle" fill="#14d991" font-size="12" font-weight="700">~0%</text>
</svg>
<figcaption>Same strategy (55% win rate, 1:1). Halving risk per trade crushes ruin exponentially — not linearly.</figcaption>
</figure>

This is the mathematical reason experienced traders sound almost religious about small [position sizes](/articles/position-sizing/). They are not being timid. They have seen this table. Once risk per trade drops into the low single digits, ruin does not get a little smaller — it falls off a cliff. The expensive direction is the other one: every extra percent of risk buys disproportionately more ruin.

### Losing streaks are guaranteed; ruin from them is optional

A 55% win-rate strategy loses 45% of its trades. Over a career of a few thousand trades, a run of 10 consecutive losses is not bad luck — it is statistically expected (about once every 5,000 trades). Every long-term trader will live through several. The question is never *whether* the streak comes. It is what the streak *costs*.

With fixed-percentage sizing, losses compound:

- At **1% risk per trade**, 10 consecutive losses cost 1 − 0.99^10 ≈ **9.6%** of the account. Painful. Survivable. You keep trading.
- At **10% risk per trade**, the same 10 losses cost 1 − 0.90^10 ≈ **65%** of the account. You are now in recovery-asymmetry hell, needing ~186% gains to break even — and you are expected to keep executing the strategy flawlessly while staring at that hole.

Same streak. Same strategy. The 1% trader experiences a bad month; the 10% trader experiences an event they may never recover from. **[Losing streaks](/articles/how-losing-streaks-affect-trading-accounts/) are guaranteed. Ruin from them is a choice you make when you set your size.**

<figure class="article-visual" data-reveal>
<svg viewBox="0 0 640 400" role="img" aria-label="Risk of ruin trading simulation — Monte Carlo equity curve fan showing ruin vs survival paths" class="viz">
<line x1="55" y1="306.2" x2="620" y2="306.2" stroke="#ff4f65" stroke-width="1.5" stroke-dasharray="8 5"/>
<text x="616" y="298.2" text-anchor="end" fill="#ff4f65" font-size="12" font-weight="700">Ruin line (−50%)</text>
<text x="47" y="245.7" text-anchor="end" fill="#92a59c" font-size="11">100</text>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 239.2 L 72.0 233.9 L 77.6 228.4 L 83.2 231.3 L 88.9 234.1 L 94.6 236.8 L 100.2 231.5 L 105.8 225.9 L 111.5 220.1 L 117.2 214.1 L 122.8 217.2 L 128.4 211.0 L 134.1 204.7 L 139.8 208.0 L 145.4 211.2 L 151.1 204.8 L 156.7 208.2 L 162.3 211.4 L 168.0 205.0 L 173.6 208.4 L 179.3 211.6 L 185.0 205.2 L 190.6 198.6 L 196.2 202.1 L 201.9 195.3 L 207.6 188.3 L 213.2 181.0 L 218.8 184.8 L 224.5 188.5 L 230.2 192.2 L 235.8 195.7 L 241.5 199.2 L 247.1 202.7 L 252.8 195.9 L 258.4 199.4 L 264.1 202.9 L 269.7 206.2 L 275.4 209.5 L 281.0 212.7 L 286.6 215.9 L 292.3 209.7 L 297.9 203.3 L 303.6 196.6 L 309.2 189.6 L 314.9 182.3 L 320.6 174.8 L 326.2 167.0 L 331.9 171.0 L 337.5 163.0 L 343.1 154.7 L 348.8 146.1 L 354.4 137.1 L 360.1 141.8 L 365.8 146.3 L 371.4 150.8 L 377.0 142.0 L 382.7 146.6 L 388.3 137.6 L 394.0 128.3 L 399.6 133.2 L 405.3 137.9 L 410.9 142.6 L 416.6 147.1 L 422.2 151.6 L 427.9 156.0 L 433.6 147.4 L 439.2 138.5 L 444.8 129.2 L 450.5 119.5 L 456.1 109.5 L 461.8 114.7 L 467.4 119.8 L 473.1 109.8 L 478.8 115.0 L 484.4 104.8 L 490.1 110.1 L 495.7 115.3 L 501.4 105.1 L 507.0 94.4 L 512.7 100.0 L 518.3 89.1 L 524.0 94.8 L 529.6 100.3 L 535.2 89.5 L 540.9 78.2 L 546.5 84.1 L 552.2 89.8 L 557.9 78.6 L 563.5 66.9 L 569.1 54.7 L 574.8 61.0 L 580.5 67.2 L 586.1 55.1 L 591.8 42.5 L 597.4 35.0 L 603.0 36.1 L 608.7 42.8 L 614.4 49.4 L 620.0 55.8" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 236.5 L 66.3 239.2 L 72.0 241.8 L 77.6 244.4 L 83.2 239.3 L 88.9 242.0 L 94.6 236.8 L 100.2 231.5 L 105.8 234.2 L 111.5 237.0 L 117.2 239.7 L 122.8 234.4 L 128.4 237.1 L 134.1 231.8 L 139.8 234.6 L 145.4 237.3 L 151.1 232.0 L 156.7 234.7 L 162.3 237.5 L 168.0 232.1 L 173.6 234.9 L 179.3 237.6 L 185.0 240.3 L 190.6 242.9 L 196.2 237.8 L 201.9 232.4 L 207.6 226.9 L 213.2 229.8 L 218.8 232.6 L 224.5 235.4 L 230.2 230.0 L 235.8 224.3 L 241.5 227.2 L 247.1 230.1 L 252.8 224.5 L 258.4 227.4 L 264.1 221.7 L 269.7 224.7 L 275.4 227.6 L 281.0 221.9 L 286.6 224.8 L 292.3 227.8 L 297.9 222.0 L 303.6 225.0 L 309.2 219.2 L 314.9 213.1 L 320.6 216.3 L 326.2 219.4 L 331.9 213.3 L 337.5 207.0 L 343.1 210.3 L 348.8 213.5 L 354.4 207.2 L 360.1 210.5 L 365.8 204.1 L 371.4 197.4 L 377.0 190.4 L 382.7 194.0 L 388.3 187.0 L 394.0 179.6 L 399.6 172.0 L 405.3 176.0 L 410.9 168.2 L 416.6 172.2 L 422.2 176.2 L 427.9 168.4 L 433.6 160.3 L 439.2 164.5 L 444.8 156.3 L 450.5 147.7 L 456.1 152.1 L 461.8 156.5 L 467.4 160.8 L 473.1 165.0 L 478.8 169.1 L 484.4 161.0 L 490.1 152.7 L 495.7 143.9 L 501.4 134.9 L 507.0 139.6 L 512.7 144.2 L 518.3 148.7 L 524.0 153.2 L 529.6 144.5 L 535.2 135.4 L 540.9 126.0 L 546.5 130.9 L 552.2 121.3 L 557.9 111.3 L 563.5 100.9 L 569.1 90.1 L 574.8 78.9 L 580.5 67.2 L 586.1 73.3 L 591.8 61.4 L 597.4 67.6 L 603.0 73.7 L 608.7 61.8 L 614.4 67.9 L 620.0 74.0" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 246.8 L 72.0 249.3 L 77.6 244.4 L 83.2 246.9 L 88.9 242.0 L 94.6 236.8 L 100.2 231.5 L 105.8 225.9 L 111.5 228.8 L 117.2 223.1 L 122.8 226.1 L 128.4 228.9 L 134.1 223.3 L 139.8 226.2 L 145.4 229.1 L 151.1 232.0 L 156.7 234.7 L 162.3 229.3 L 168.0 223.6 L 173.6 226.6 L 179.3 229.5 L 185.0 232.3 L 190.6 235.1 L 196.2 229.6 L 201.9 232.4 L 207.6 235.2 L 213.2 237.9 L 218.8 232.6 L 224.5 235.4 L 230.2 230.0 L 235.8 224.3 L 241.5 227.2 L 247.1 230.1 L 252.8 224.5 L 258.4 218.6 L 264.1 221.7 L 269.7 215.7 L 275.4 218.8 L 281.0 221.9 L 286.6 215.9 L 292.3 219.0 L 297.9 222.0 L 303.6 225.0 L 309.2 219.2 L 314.9 222.2 L 320.6 216.3 L 326.2 210.1 L 331.9 213.3 L 337.5 207.0 L 343.1 200.4 L 348.8 203.9 L 354.4 197.2 L 360.1 200.6 L 365.8 204.1 L 371.4 207.4 L 377.0 200.8 L 382.7 194.0 L 388.3 187.0 L 394.0 190.7 L 399.6 194.3 L 405.3 197.8 L 410.9 190.9 L 416.6 183.7 L 422.2 187.4 L 427.9 191.1 L 433.6 194.7 L 439.2 198.2 L 444.8 201.7 L 450.5 194.9 L 456.1 198.4 L 461.8 191.5 L 467.4 195.1 L 473.1 198.6 L 478.8 191.7 L 484.4 184.6 L 490.1 177.1 L 495.7 181.0 L 501.4 173.4 L 507.0 177.3 L 512.7 181.2 L 518.3 173.6 L 524.0 177.6 L 529.6 169.8 L 535.2 173.9 L 540.9 177.8 L 546.5 181.7 L 552.2 174.1 L 557.9 166.2 L 563.5 158.0 L 569.1 149.5 L 574.8 153.9 L 580.5 158.3 L 586.1 149.8 L 591.8 154.2 L 597.4 158.5 L 603.0 150.0 L 608.7 141.2 L 614.4 132.0 L 620.0 136.8" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 246.8 L 72.0 249.3 L 77.6 251.7 L 83.2 246.9 L 88.9 242.0 L 94.6 236.8 L 100.2 239.5 L 105.8 242.1 L 111.5 244.7 L 117.2 247.2 L 122.8 242.3 L 128.4 237.1 L 134.1 231.8 L 139.8 234.6 L 145.4 237.3 L 151.1 232.0 L 156.7 234.7 L 162.3 229.3 L 168.0 232.1 L 173.6 234.9 L 179.3 237.6 L 185.0 240.3 L 190.6 242.9 L 196.2 237.8 L 201.9 240.4 L 207.6 235.2 L 213.2 237.9 L 218.8 240.6 L 224.5 243.2 L 230.2 245.7 L 235.8 240.7 L 241.5 243.3 L 247.1 238.2 L 252.8 240.9 L 258.4 243.5 L 264.1 238.4 L 269.7 241.0 L 275.4 243.6 L 281.0 238.6 L 286.6 241.2 L 292.3 236.0 L 297.9 230.6 L 303.6 225.0 L 309.2 219.2 L 314.9 222.2 L 320.6 225.2 L 326.2 219.4 L 331.9 222.4 L 337.5 216.5 L 343.1 219.5 L 348.8 222.6 L 354.4 225.5 L 360.1 219.7 L 365.8 222.7 L 371.4 216.8 L 377.0 219.9 L 382.7 213.9 L 388.3 207.6 L 394.0 201.0 L 399.6 204.4 L 405.3 197.8 L 410.9 201.3 L 416.6 204.6 L 422.2 198.0 L 427.9 201.5 L 433.6 194.7 L 439.2 198.2 L 444.8 191.3 L 450.5 194.9 L 456.1 198.4 L 461.8 201.9 L 467.4 205.2 L 473.1 208.5 L 478.8 202.1 L 484.4 195.3 L 490.1 198.8 L 495.7 191.9 L 501.4 184.8 L 507.0 188.5 L 512.7 192.1 L 518.3 185.0 L 524.0 177.6 L 529.6 169.8 L 535.2 161.8 L 540.9 153.4 L 546.5 144.7 L 552.2 135.7 L 557.9 140.4 L 563.5 145.0 L 569.1 149.5 L 574.8 153.9 L 580.5 145.3 L 586.1 149.8 L 591.8 140.9 L 597.4 131.7 L 603.0 122.2 L 608.7 127.2 L 614.4 132.0 L 620.0 136.8" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 236.5 L 66.3 231.1 L 72.0 233.9 L 77.6 236.7 L 83.2 239.3 L 88.9 234.1 L 94.6 228.6 L 100.2 231.5 L 105.8 234.2 L 111.5 228.8 L 117.2 231.6 L 122.8 234.4 L 128.4 237.1 L 134.1 231.8 L 139.8 226.2 L 145.4 220.4 L 151.1 214.4 L 156.7 217.6 L 162.3 220.6 L 168.0 214.6 L 173.6 208.4 L 179.3 211.6 L 185.0 205.2 L 190.6 208.6 L 196.2 211.8 L 201.9 205.4 L 207.6 208.7 L 213.2 202.3 L 218.8 205.6 L 224.5 208.9 L 230.2 202.5 L 235.8 195.7 L 241.5 188.7 L 247.1 192.4 L 252.8 195.9 L 258.4 188.9 L 264.1 181.7 L 269.7 185.4 L 275.4 189.2 L 281.0 192.8 L 286.6 196.3 L 292.3 199.8 L 297.9 203.3 L 303.6 206.6 L 309.2 209.9 L 314.9 213.1 L 320.6 216.3 L 326.2 219.4 L 331.9 222.4 L 337.5 225.4 L 343.1 228.3 L 348.8 231.1 L 354.4 233.9 L 360.1 228.4 L 365.8 222.7 L 371.4 225.7 L 377.0 228.6 L 382.7 231.4 L 388.3 234.2 L 394.0 228.8 L 399.6 223.1 L 405.3 217.2 L 410.9 211.0 L 416.6 204.6 L 422.2 208.0 L 427.9 201.5 L 433.6 194.7 L 439.2 198.2 L 444.8 201.7 L 450.5 194.9 L 456.1 187.8 L 461.8 191.5 L 467.4 184.3 L 473.1 176.9 L 478.8 169.1 L 484.4 173.1 L 490.1 177.1 L 495.7 181.0 L 501.4 184.8 L 507.0 188.5 L 512.7 181.2 L 518.3 173.6 L 524.0 165.7 L 529.6 169.8 L 535.2 173.9 L 540.9 177.8 L 546.5 170.1 L 552.2 174.1 L 557.9 178.0 L 563.5 181.9 L 569.1 174.3 L 574.8 166.5 L 580.5 158.3 L 586.1 149.8 L 591.8 140.9 L 597.4 145.5 L 603.0 136.5 L 608.7 127.2 L 614.4 132.0 L 620.0 122.5" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 239.2 L 72.0 233.9 L 77.6 236.7 L 83.2 231.3 L 88.9 234.1 L 94.6 228.6 L 100.2 231.5 L 105.8 225.9 L 111.5 220.1 L 117.2 214.1 L 122.8 207.8 L 128.4 211.0 L 134.1 204.7 L 139.8 208.0 L 145.4 211.2 L 151.1 204.8 L 156.7 198.2 L 162.3 191.3 L 168.0 194.9 L 173.6 198.4 L 179.3 191.5 L 185.0 195.1 L 190.6 198.6 L 196.2 202.1 L 201.9 205.4 L 207.6 208.7 L 213.2 202.3 L 218.8 195.5 L 224.5 188.5 L 230.2 181.2 L 235.8 185.0 L 241.5 188.7 L 247.1 181.4 L 252.8 185.2 L 258.4 188.9 L 264.1 181.7 L 269.7 185.4 L 275.4 189.2 L 281.0 181.9 L 286.6 185.7 L 292.3 189.4 L 297.9 182.1 L 303.6 174.6 L 309.2 166.7 L 314.9 170.8 L 320.6 174.8 L 326.2 167.0 L 331.9 171.0 L 337.5 163.0 L 343.1 167.2 L 348.8 171.3 L 354.4 163.3 L 360.1 167.4 L 365.8 171.5 L 371.4 175.5 L 377.0 167.7 L 382.7 171.7 L 388.3 175.7 L 394.0 167.9 L 399.6 159.8 L 405.3 151.4 L 410.9 155.7 L 416.6 147.1 L 422.2 151.6 L 427.9 156.0 L 433.6 147.4 L 439.2 151.9 L 444.8 156.3 L 450.5 160.5 L 456.1 164.8 L 461.8 156.5 L 467.4 160.8 L 473.1 165.0 L 478.8 156.8 L 484.4 161.0 L 490.1 165.2 L 495.7 169.4 L 501.4 161.3 L 507.0 165.5 L 512.7 157.3 L 518.3 161.5 L 524.0 165.7 L 529.6 157.5 L 535.2 161.8 L 540.9 153.4 L 546.5 157.8 L 552.2 162.0 L 557.9 153.7 L 563.5 145.0 L 569.1 149.5 L 574.8 140.7 L 580.5 131.5 L 586.1 136.2 L 591.8 126.9 L 597.4 131.7 L 603.0 136.5 L 608.7 127.2 L 614.4 117.4 L 620.0 122.5" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 236.5 L 66.3 239.2 L 72.0 241.8 L 77.6 244.4 L 83.2 246.9 L 88.9 249.4 L 94.6 251.8 L 100.2 254.2 L 105.8 249.6 L 111.5 244.7 L 117.2 247.2 L 122.8 242.3 L 128.4 244.8 L 134.1 247.4 L 139.8 249.8 L 145.4 245.0 L 151.1 247.5 L 156.7 242.6 L 162.3 245.1 L 168.0 240.1 L 173.6 234.9 L 179.3 229.5 L 185.0 223.8 L 190.6 217.9 L 196.2 221.0 L 201.9 224.0 L 207.6 218.1 L 213.2 212.0 L 218.8 215.2 L 224.5 218.3 L 230.2 221.3 L 235.8 224.3 L 241.5 218.5 L 247.1 212.4 L 252.8 206.0 L 258.4 199.4 L 264.1 192.6 L 269.7 185.4 L 275.4 189.2 L 281.0 181.9 L 286.6 185.7 L 292.3 189.4 L 297.9 193.0 L 303.6 185.9 L 309.2 189.6 L 314.9 193.2 L 320.6 196.8 L 326.2 200.2 L 331.9 203.7 L 337.5 197.0 L 343.1 190.0 L 348.8 182.8 L 354.4 186.5 L 360.1 190.2 L 365.8 193.8 L 371.4 186.8 L 377.0 179.4 L 382.7 183.2 L 388.3 175.7 L 394.0 167.9 L 399.6 172.0 L 405.3 164.0 L 410.9 168.2 L 416.6 160.0 L 422.2 164.3 L 427.9 168.4 L 433.6 172.4 L 439.2 164.5 L 444.8 168.6 L 450.5 172.7 L 456.1 164.8 L 461.8 168.9 L 467.4 172.9 L 473.1 165.0 L 478.8 169.1 L 484.4 173.1 L 490.1 177.1 L 495.7 181.0 L 501.4 173.4 L 507.0 165.5 L 512.7 169.6 L 518.3 161.5 L 524.0 153.2 L 529.6 144.5 L 535.2 135.4 L 540.9 140.1 L 546.5 144.7 L 552.2 135.7 L 557.9 126.3 L 563.5 131.2 L 569.1 136.0 L 574.8 140.7 L 580.5 145.3 L 586.1 149.8 L 591.8 154.2 L 597.4 158.5 L 603.0 162.8 L 608.7 166.9 L 614.4 158.8 L 620.0 163.0" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 246.8 L 72.0 249.3 L 77.6 244.4 L 83.2 239.3 L 88.9 234.1 L 94.6 236.8 L 100.2 239.5 L 105.8 234.2 L 111.5 228.8 L 117.2 231.6 L 122.8 234.4 L 128.4 237.1 L 134.1 239.8 L 139.8 242.4 L 145.4 237.3 L 151.1 232.0 L 156.7 226.4 L 162.3 220.6 L 168.0 214.6 L 173.6 208.4 L 179.3 211.6 L 185.0 214.8 L 190.6 217.9 L 196.2 221.0 L 201.9 224.0 L 207.6 226.9 L 213.2 221.2 L 218.8 215.2 L 224.5 218.3 L 230.2 221.3 L 235.8 224.3 L 241.5 227.2 L 247.1 221.5 L 252.8 224.5 L 258.4 227.4 L 264.1 230.3 L 269.7 224.7 L 275.4 218.8 L 281.0 212.7 L 286.6 215.9 L 292.3 219.0 L 297.9 212.9 L 303.6 216.1 L 309.2 209.9 L 314.9 213.1 L 320.6 216.3 L 326.2 219.4 L 331.9 222.4 L 337.5 216.5 L 343.1 210.3 L 348.8 213.5 L 354.4 207.2 L 360.1 210.5 L 365.8 213.7 L 371.4 216.8 L 377.0 219.9 L 382.7 213.9 L 388.3 207.6 L 394.0 201.0 L 399.6 204.4 L 405.3 207.8 L 410.9 211.0 L 416.6 204.6 L 422.2 208.0 L 427.9 211.2 L 433.6 204.8 L 439.2 208.2 L 444.8 201.7 L 450.5 205.0 L 456.1 208.4 L 461.8 201.9 L 467.4 195.1 L 473.1 198.6 L 478.8 202.1 L 484.4 195.3 L 490.1 198.8 L 495.7 202.3 L 501.4 205.6 L 507.0 199.0 L 512.7 202.5 L 518.3 205.8 L 524.0 209.1 L 529.6 212.4 L 535.2 206.0 L 540.9 209.3 L 546.5 212.5 L 552.2 206.2 L 557.9 209.5 L 563.5 203.0 L 569.1 206.4 L 574.8 209.7 L 580.5 212.9 L 586.1 216.1 L 591.8 209.9 L 597.4 213.1 L 603.0 206.8 L 608.7 210.1 L 614.4 213.3 L 620.0 216.4" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 236.5 L 66.3 231.1 L 72.0 233.9 L 77.6 236.7 L 83.2 239.3 L 88.9 234.1 L 94.6 236.8 L 100.2 231.5 L 105.8 234.2 L 111.5 237.0 L 117.2 239.7 L 122.8 234.4 L 128.4 228.9 L 134.1 231.8 L 139.8 234.6 L 145.4 229.1 L 151.1 232.0 L 156.7 226.4 L 162.3 229.3 L 168.0 232.1 L 173.6 234.9 L 179.3 229.5 L 185.0 232.3 L 190.6 235.1 L 196.2 237.8 L 201.9 240.4 L 207.6 235.2 L 213.2 237.9 L 218.8 240.6 L 224.5 243.2 L 230.2 245.7 L 235.8 240.7 L 241.5 243.3 L 247.1 245.9 L 252.8 248.4 L 258.4 243.5 L 264.1 246.0 L 269.7 241.0 L 275.4 243.6 L 281.0 246.2 L 286.6 241.2 L 292.3 243.8 L 297.9 246.3 L 303.6 248.8 L 309.2 251.3 L 314.9 253.7 L 320.6 249.0 L 326.2 244.1 L 331.9 246.6 L 337.5 249.1 L 343.1 251.5 L 348.8 246.8 L 354.4 241.8 L 360.1 244.4 L 365.8 246.9 L 371.4 249.4 L 377.0 251.8 L 382.7 247.1 L 388.3 242.1 L 394.0 244.7 L 399.6 247.2 L 405.3 242.3 L 410.9 244.8 L 416.6 247.4 L 422.2 242.4 L 427.9 245.0 L 433.6 240.0 L 439.2 234.7 L 444.8 229.3 L 450.5 232.1 L 456.1 234.9 L 461.8 237.6 L 467.4 232.3 L 473.1 226.7 L 478.8 229.6 L 484.4 232.4 L 490.1 226.9 L 495.7 229.8 L 501.4 224.1 L 507.0 227.1 L 512.7 221.3 L 518.3 215.3 L 524.0 209.1 L 529.6 212.4 L 535.2 215.5 L 540.9 218.6 L 546.5 212.5 L 552.2 206.2 L 557.9 199.6 L 563.5 203.0 L 569.1 206.4 L 574.8 199.8 L 580.5 193.0 L 586.1 196.5 L 591.8 189.6 L 597.4 182.3 L 603.0 186.1 L 608.7 178.7 L 614.4 182.5 L 620.0 186.3" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 239.2 L 72.0 241.8 L 77.6 244.4 L 83.2 239.3 L 88.9 242.0 L 94.6 244.5 L 100.2 247.1 L 105.8 242.1 L 111.5 244.7 L 117.2 247.2 L 122.8 249.7 L 128.4 244.8 L 134.1 247.4 L 139.8 249.8 L 145.4 245.0 L 151.1 247.5 L 156.7 250.0 L 162.3 252.4 L 168.0 254.8 L 173.6 257.1 L 179.3 259.4 L 185.0 261.6 L 190.6 263.8 L 196.2 265.9 L 201.9 261.7 L 207.6 257.4 L 213.2 259.6 L 218.8 261.9 L 224.5 257.5 L 230.2 253.0 L 235.8 255.3 L 241.5 250.7 L 247.1 245.9 L 252.8 248.4 L 258.4 250.8 L 264.1 253.2 L 269.7 255.6 L 275.4 257.9 L 281.0 253.4 L 286.6 255.7 L 292.3 258.0 L 297.9 260.3 L 303.6 262.5 L 309.2 258.2 L 314.9 253.7 L 320.6 256.0 L 326.2 251.4 L 331.9 253.8 L 337.5 256.1 L 343.1 258.4 L 348.8 260.7 L 354.4 262.9 L 360.1 265.0 L 365.8 260.8 L 371.4 263.0 L 377.0 258.7 L 382.7 260.9 L 388.3 263.1 L 394.0 265.3 L 399.6 267.4 L 405.3 269.5 L 410.9 271.5 L 416.6 273.5 L 422.2 269.6 L 427.9 265.5 L 433.6 261.3 L 439.2 263.5 L 444.8 265.7 L 450.5 267.8 L 456.1 263.6 L 461.8 259.4 L 467.4 261.6 L 473.1 263.8 L 478.8 259.5 L 484.4 255.0 L 490.1 250.4 L 495.7 252.8 L 501.4 248.1 L 507.0 250.5 L 512.7 245.7 L 518.3 248.2 L 524.0 243.3 L 529.6 245.9 L 535.2 248.4 L 540.9 250.8 L 546.5 253.2 L 552.2 248.5 L 557.9 251.0 L 563.5 246.2 L 569.1 241.2 L 574.8 236.0 L 580.5 238.7 L 586.1 233.4 L 591.8 236.2 L 597.4 230.8 L 603.0 225.2 L 608.7 219.3 L 614.4 222.4 L 620.0 225.3" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 236.5 L 66.3 239.2 L 72.0 241.8 L 77.6 244.4 L 83.2 239.3 L 88.9 234.1 L 94.6 228.6 L 100.2 222.9 L 105.8 225.9 L 111.5 228.8 L 117.2 231.6 L 122.8 234.4 L 128.4 237.1 L 134.1 231.8 L 139.8 234.6 L 145.4 229.1 L 151.1 223.4 L 156.7 226.4 L 162.3 220.6 L 168.0 223.6 L 173.6 217.7 L 179.3 211.6 L 185.0 214.8 L 190.6 208.6 L 196.2 202.1 L 201.9 205.4 L 207.6 198.8 L 213.2 202.3 L 218.8 195.5 L 224.5 188.5 L 230.2 181.2 L 235.8 173.6 L 241.5 177.6 L 247.1 169.8 L 252.8 161.8 L 258.4 166.0 L 264.1 157.8 L 269.7 149.3 L 275.4 140.4 L 281.0 131.2 L 286.6 136.0 L 292.3 140.7 L 297.9 145.3 L 303.6 149.8 L 309.2 154.2 L 314.9 158.5 L 320.6 150.1 L 326.2 154.5 L 331.9 158.8 L 337.5 150.3 L 343.1 154.7 L 348.8 159.0 L 354.4 163.3 L 360.1 167.4 L 365.8 171.5 L 371.4 163.5 L 377.0 167.7 L 382.7 159.5 L 388.3 163.8 L 394.0 167.9 L 399.6 172.0 L 405.3 164.0 L 410.9 155.7 L 416.6 160.0 L 422.2 151.6 L 427.9 142.8 L 433.6 147.4 L 439.2 151.9 L 444.8 143.1 L 450.5 147.7 L 456.1 152.1 L 461.8 156.5 L 467.4 160.8 L 473.1 152.4 L 478.8 156.8 L 484.4 161.0 L 490.1 165.2 L 495.7 169.4 L 501.4 173.4 L 507.0 165.5 L 512.7 169.6 L 518.3 161.5 L 524.0 153.2 L 529.6 157.5 L 535.2 149.0 L 540.9 140.1 L 546.5 130.9 L 552.2 135.7 L 557.9 126.3 L 563.5 116.5 L 569.1 121.6 L 574.8 111.6 L 580.5 116.8 L 586.1 106.6 L 591.8 96.1 L 597.4 101.6 L 603.0 107.0 L 608.7 112.2 L 614.4 117.4 L 620.0 122.5" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 236.5 L 66.3 231.1 L 72.0 225.5 L 77.6 228.4 L 83.2 231.3 L 88.9 234.1 L 94.6 236.8 L 100.2 239.5 L 105.8 242.1 L 111.5 237.0 L 117.2 239.7 L 122.8 234.4 L 128.4 237.1 L 134.1 231.8 L 139.8 226.2 L 145.4 229.1 L 151.1 223.4 L 156.7 226.4 L 162.3 229.3 L 168.0 232.1 L 173.6 234.9 L 179.3 237.6 L 185.0 240.3 L 190.6 242.9 L 196.2 245.4 L 201.9 240.4 L 207.6 243.0 L 213.2 245.6 L 218.8 240.6 L 224.5 235.4 L 230.2 238.1 L 235.8 232.8 L 241.5 227.2 L 247.1 221.5 L 252.8 224.5 L 258.4 227.4 L 264.1 221.7 L 269.7 215.7 L 275.4 218.8 L 281.0 212.7 L 286.6 215.9 L 292.3 209.7 L 297.9 203.3 L 303.6 196.6 L 309.2 189.6 L 314.9 193.2 L 320.6 196.8 L 326.2 200.2 L 331.9 193.4 L 337.5 186.3 L 343.1 178.9 L 348.8 182.8 L 354.4 186.5 L 360.1 179.2 L 365.8 183.0 L 371.4 186.8 L 377.0 179.4 L 382.7 171.7 L 388.3 175.7 L 394.0 167.9 L 399.6 159.8 L 405.3 151.4 L 410.9 155.7 L 416.6 160.0 L 422.2 164.3 L 427.9 156.0 L 433.6 147.4 L 439.2 151.9 L 444.8 143.1 L 450.5 134.0 L 456.1 124.5 L 461.8 114.7 L 467.4 104.4 L 473.1 93.8 L 478.8 82.7 L 484.4 88.5 L 490.1 77.2 L 495.7 65.4 L 501.4 71.5 L 507.0 77.5 L 512.7 83.4 L 518.3 89.1 L 524.0 77.9 L 529.6 83.7 L 535.2 72.2 L 540.9 60.3 L 546.5 66.5 L 552.2 72.6 L 557.9 78.6 L 563.5 84.4 L 569.1 90.1 L 574.8 78.9 L 580.5 67.2 L 586.1 55.1 L 591.8 42.5 L 597.4 49.0 L 603.0 55.5 L 608.7 61.8 L 614.4 67.9 L 620.0 55.8" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 239.2 L 72.0 241.8 L 77.6 244.4 L 83.2 239.3 L 88.9 234.1 L 94.6 228.6 L 100.2 222.9 L 105.8 217.0 L 111.5 220.1 L 117.2 214.1 L 122.8 217.2 L 128.4 220.3 L 134.1 214.2 L 139.8 217.4 L 145.4 220.4 L 151.1 223.4 L 156.7 217.6 L 162.3 211.4 L 168.0 205.0 L 173.6 208.4 L 179.3 211.6 L 185.0 214.8 L 190.6 208.6 L 196.2 211.8 L 201.9 215.0 L 207.6 218.1 L 213.2 221.2 L 218.8 215.2 L 224.5 218.3 L 230.2 221.3 L 235.8 224.3 L 241.5 227.2 L 247.1 230.1 L 252.8 232.9 L 258.4 227.4 L 264.1 221.7 L 269.7 215.7 L 275.4 209.5 L 281.0 203.1 L 286.6 196.3 L 292.3 199.8 L 297.9 193.0 L 303.6 196.6 L 309.2 189.6 L 314.9 193.2 L 320.6 186.1 L 326.2 189.8 L 331.9 193.4 L 337.5 197.0 L 343.1 200.4 L 348.8 203.9 L 354.4 207.2 L 360.1 210.5 L 365.8 213.7 L 371.4 207.4 L 377.0 210.7 L 382.7 213.9 L 388.3 207.6 L 394.0 210.8 L 399.6 204.4 L 405.3 197.8 L 410.9 190.9 L 416.6 194.5 L 422.2 187.4 L 427.9 191.1 L 433.6 194.7 L 439.2 187.6 L 444.8 180.3 L 450.5 172.7 L 456.1 164.8 L 461.8 168.9 L 467.4 160.8 L 473.1 152.4 L 478.8 143.7 L 484.4 134.6 L 490.1 125.1 L 495.7 130.0 L 501.4 134.9 L 507.0 139.6 L 512.7 130.3 L 518.3 120.7 L 524.0 125.7 L 529.6 115.9 L 535.2 121.0 L 540.9 126.0 L 546.5 130.9 L 552.2 135.7 L 557.9 126.3 L 563.5 131.2 L 569.1 121.6 L 574.8 111.6 L 580.5 116.8 L 586.1 121.9 L 591.8 111.9 L 597.4 117.1 L 603.0 122.2 L 608.7 112.2 L 614.4 101.9 L 620.0 107.3" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 244.2 L 66.3 246.8 L 72.0 249.3 L 77.6 251.7 L 83.2 254.1 L 88.9 256.4 L 94.6 258.7 L 100.2 254.2 L 105.8 249.6 L 111.5 244.7 L 117.2 239.7 L 122.8 234.4 L 128.4 237.1 L 134.1 239.8 L 139.8 234.6 L 145.4 229.1 L 151.1 223.4 L 156.7 226.4 L 162.3 220.6 L 168.0 223.6 L 173.6 226.6 L 179.3 229.5 L 185.0 223.8 L 190.6 217.9 L 196.2 221.0 L 201.9 215.0 L 207.6 208.7 L 213.2 202.3 L 218.8 205.6 L 224.5 208.9 L 230.2 212.2 L 235.8 205.8 L 241.5 199.2 L 247.1 192.4 L 252.8 195.9 L 258.4 188.9 L 264.1 181.7 L 269.7 174.1 L 275.4 178.0 L 281.0 170.3 L 286.6 174.3 L 292.3 166.5 L 297.9 170.6 L 303.6 174.6 L 309.2 178.5 L 314.9 170.8 L 320.6 174.8 L 326.2 178.7 L 331.9 182.6 L 337.5 175.0 L 343.1 167.2 L 348.8 171.3 L 354.4 175.3 L 360.1 179.2 L 365.8 183.0 L 371.4 175.5 L 377.0 167.7 L 382.7 171.7 L 388.3 175.7 L 394.0 179.6 L 399.6 172.0 L 405.3 176.0 L 410.9 179.8 L 416.6 172.2 L 422.2 176.2 L 427.9 168.4 L 433.6 172.4 L 439.2 164.5 L 444.8 156.3 L 450.5 160.5 L 456.1 152.1 L 461.8 156.5 L 467.4 147.9 L 473.1 139.0 L 478.8 129.7 L 484.4 134.6 L 490.1 125.1 L 495.7 130.0 L 501.4 120.4 L 507.0 110.4 L 512.7 115.6 L 518.3 120.7 L 524.0 125.7 L 529.6 130.6 L 535.2 121.0 L 540.9 111.0 L 546.5 116.2 L 552.2 121.3 L 557.9 111.3 L 563.5 116.5 L 569.1 106.3 L 574.8 95.7 L 580.5 84.7 L 586.1 73.3 L 591.8 79.3 L 597.4 85.1 L 603.0 90.8 L 608.7 96.4 L 614.4 85.4 L 620.0 74.0" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 236.5 L 66.3 231.1 L 72.0 225.5 L 77.6 228.4 L 83.2 231.3 L 88.9 225.7 L 94.6 228.6 L 100.2 231.5 L 105.8 225.9 L 111.5 228.8 L 117.2 223.1 L 122.8 217.2 L 128.4 211.0 L 134.1 214.2 L 139.8 208.0 L 145.4 201.5 L 151.1 204.8 L 156.7 198.2 L 162.3 201.7 L 168.0 194.9 L 173.6 198.4 L 179.3 201.9 L 185.0 205.2 L 190.6 208.6 L 196.2 202.1 L 201.9 205.4 L 207.6 208.7 L 213.2 212.0 L 218.8 205.6 L 224.5 199.0 L 230.2 202.5 L 235.8 195.7 L 241.5 199.2 L 247.1 202.7 L 252.8 206.0 L 258.4 209.3 L 264.1 202.9 L 269.7 196.1 L 275.4 199.6 L 281.0 203.1 L 286.6 196.3 L 292.3 199.8 L 297.9 203.3 L 303.6 206.6 L 309.2 209.9 L 314.9 213.1 L 320.6 206.8 L 326.2 210.1 L 331.9 213.3 L 337.5 207.0 L 343.1 200.4 L 348.8 193.6 L 354.4 186.5 L 360.1 190.2 L 365.8 193.8 L 371.4 197.4 L 377.0 200.8 L 382.7 194.0 L 388.3 197.6 L 394.0 190.7 L 399.6 183.4 L 405.3 187.2 L 410.9 190.9 L 416.6 183.7 L 422.2 176.2 L 427.9 168.4 L 433.6 172.4 L 439.2 176.4 L 444.8 180.3 L 450.5 172.7 L 456.1 176.6 L 461.8 180.5 L 467.4 184.3 L 473.1 188.1 L 478.8 191.7 L 484.4 195.3 L 490.1 198.8 L 495.7 191.9 L 501.4 195.5 L 507.0 199.0 L 512.7 202.5 L 518.3 195.7 L 524.0 188.7 L 529.6 192.4 L 535.2 185.2 L 540.9 188.9 L 546.5 181.7 L 552.2 185.4 L 557.9 178.0 L 563.5 170.3 L 569.1 174.3 L 574.8 166.5 L 580.5 170.5 L 586.1 162.5 L 591.8 166.7 L 597.4 170.8 L 603.0 162.8 L 608.7 166.9 L 614.4 158.8 L 620.0 163.0" fill="none" stroke="#14d991" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 266.2 L 72.0 245.3 L 77.6 257.8 L 83.2 269.1 L 88.9 248.8 L 94.6 224.4 L 100.2 239.0 L 105.8 212.7 L 111.5 181.0 L 117.2 200.0 L 122.8 217.1 L 128.4 232.5 L 134.1 246.3 L 139.8 221.4 L 145.4 236.4 L 151.1 249.8 L 156.7 261.9 L 162.3 240.1 L 168.0 253.2 L 173.6 229.7 L 179.3 201.4 L 185.0 218.4 L 190.6 233.6 L 196.2 206.2 L 201.9 222.6 L 207.6 193.0 L 213.2 157.4 L 218.8 114.7 L 224.5 140.4 L 230.2 94.3 L 235.8 121.9 L 241.5 146.8 L 247.1 102.0 L 252.8 128.9 L 258.4 153.1 L 264.1 174.9 L 269.7 135.7 L 275.4 88.6 L 281.0 116.8 L 286.6 142.2 L 292.3 96.5 L 297.9 41.7 L 303.6 35.0 L 309.2 35.0 L 314.9 50.9 L 320.6 82.9 L 326.2 111.7 L 331.9 137.6 L 337.5 160.9 L 343.1 181.9 L 348.8 200.8 L 354.4 166.8 L 360.1 126.0 L 365.8 77.0 L 371.4 106.4 L 377.0 53.5 L 382.7 85.2 L 388.3 35.0 L 394.0 62.4 L 399.6 93.2 L 405.3 121.0 L 410.9 71.0 L 416.6 35.0 L 422.2 47.0 L 427.9 79.4 L 433.6 108.6 L 439.2 134.8 L 444.8 158.4 L 450.5 115.9 L 456.1 141.4 L 461.8 164.3 L 467.4 123.0 L 473.1 147.8 L 478.8 103.2 L 484.4 130.0 L 490.1 154.1 L 495.7 175.7 L 501.4 136.7 L 507.0 160.1 L 512.7 118.0 L 518.3 143.3 L 524.0 97.8 L 529.6 43.2 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 231.3 L 72.0 245.3 L 77.6 257.8 L 83.2 269.1 L 88.9 279.3 L 94.6 288.5 L 100.2 296.7 L 105.8 281.9 L 111.5 264.1 L 117.2 274.8 L 122.8 284.4 L 128.4 293.0 L 134.1 300.8 L 139.8 286.8 L 145.4 295.2 L 151.1 302.8 L 156.7 309.6 L 162.3 297.3 L 168.0 304.7 L 173.6 311.3 L 179.3 317.2 L 185.0 322.6 L 190.6 312.9 L 196.2 301.4 L 201.9 287.5 L 207.6 270.8 L 213.2 280.8 L 218.8 262.8 L 224.5 273.6 L 230.2 254.2 L 235.8 265.8 L 241.5 276.3 L 247.1 285.8 L 252.8 294.3 L 258.4 279.0 L 264.1 260.6 L 269.7 271.6 L 275.4 251.8 L 281.0 263.7 L 286.6 242.3 L 292.3 216.5 L 297.9 185.7 L 303.6 148.6 L 309.2 104.2 L 314.9 130.9 L 320.6 82.9 L 326.2 111.7 L 331.9 59.8 L 337.5 35.0 L 343.1 35.0 L 348.8 35.0 L 354.4 35.0 L 360.1 44.4 L 365.8 77.0 L 371.4 106.4 L 377.0 53.5 L 382.7 35.0 L 388.3 35.0 L 394.0 62.4 L 399.6 93.2 L 405.3 37.7 L 410.9 35.0 L 416.6 35.0 L 422.2 35.0 L 427.9 35.0 L 433.6 35.0 L 439.2 56.1 L 444.8 87.6 L 450.5 115.9 L 456.1 64.9 L 461.8 95.5 L 467.4 123.0 L 473.1 147.8 L 478.8 103.2 L 484.4 49.7 L 490.1 81.8 L 495.7 35.0 L 501.4 58.7 L 507.0 35.0 L 512.7 35.0 L 518.3 67.4 L 524.0 35.0 L 529.6 43.2 L 535.2 75.9 L 540.9 35.0 L 546.5 52.3 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 36.5 L 580.5 35.0 L 586.1 35.0 L 591.8 45.9 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#ff4f65" stroke-width="1.6" opacity="0.7" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 266.2 L 72.0 245.3 L 77.6 257.8 L 83.2 235.2 L 88.9 248.8 L 94.6 261.0 L 100.2 239.0 L 105.8 212.7 L 111.5 228.5 L 117.2 242.7 L 122.8 255.5 L 128.4 232.5 L 134.1 246.3 L 139.8 221.4 L 145.4 236.4 L 151.1 249.8 L 156.7 261.9 L 162.3 272.8 L 168.0 282.6 L 173.6 291.4 L 179.3 275.5 L 185.0 285.1 L 190.6 293.6 L 196.2 301.4 L 201.9 308.3 L 207.6 314.6 L 213.2 320.2 L 218.8 325.3 L 224.5 316.1 L 230.2 321.6 L 235.8 326.5 L 241.5 331.0 L 247.1 323.0 L 252.8 327.8 L 258.4 319.2 L 264.1 324.3 L 269.7 315.0 L 275.4 303.9 L 281.0 290.5 L 286.6 274.4 L 292.3 284.0 L 297.9 266.7 L 303.6 277.1 L 309.2 286.5 L 314.9 294.9 L 320.6 302.5 L 326.2 288.8 L 331.9 272.4 L 337.5 252.8 L 343.1 229.1 L 348.8 243.3 L 354.4 256.1 L 360.1 233.1 L 365.8 205.6 L 371.4 222.1 L 377.0 192.3 L 382.7 156.6 L 388.3 178.1 L 394.0 197.3 L 399.6 214.7 L 405.3 230.3 L 410.9 244.4 L 416.6 219.1 L 422.2 188.7 L 427.9 206.9 L 433.6 174.1 L 439.2 193.8 L 444.8 158.4 L 450.5 115.9 L 456.1 64.9 L 461.8 95.5 L 467.4 40.5 L 473.1 35.0 L 478.8 35.0 L 484.4 49.7 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 43.2 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#ff4f65" stroke-width="1.6" opacity="0.7" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 266.2 L 72.0 245.3 L 77.6 220.2 L 83.2 235.2 L 88.9 208.1 L 94.6 224.4 L 100.2 195.1 L 105.8 212.7 L 111.5 228.5 L 117.2 200.0 L 122.8 217.1 L 128.4 232.5 L 134.1 246.3 L 139.8 221.4 L 145.4 236.4 L 151.1 209.5 L 156.7 225.6 L 162.3 240.1 L 168.0 214.0 L 173.6 229.7 L 179.3 243.8 L 185.0 256.5 L 190.6 267.9 L 196.2 278.2 L 201.9 259.7 L 207.6 270.8 L 213.2 250.8 L 218.8 262.8 L 224.5 273.6 L 230.2 254.2 L 235.8 265.8 L 241.5 276.3 L 247.1 285.8 L 252.8 294.3 L 258.4 301.9 L 264.1 288.2 L 269.7 296.4 L 275.4 281.5 L 281.0 290.5 L 286.6 274.4 L 292.3 284.0 L 297.9 292.7 L 303.6 300.5 L 309.2 307.6 L 314.9 313.9 L 320.6 319.6 L 326.2 309.3 L 331.9 297.0 L 337.5 282.3 L 343.1 291.1 L 348.8 275.2 L 354.4 256.1 L 360.1 267.5 L 365.8 277.9 L 371.4 287.2 L 377.0 295.5 L 382.7 280.5 L 388.3 289.5 L 394.0 297.6 L 399.6 305.0 L 405.3 311.5 L 410.9 299.7 L 416.6 306.8 L 422.2 294.0 L 427.9 278.6 L 433.6 260.2 L 439.2 238.1 L 444.8 211.5 L 450.5 179.6 L 456.1 198.8 L 461.8 216.0 L 467.4 185.0 L 473.1 203.6 L 478.8 170.1 L 484.4 190.2 L 490.1 208.3 L 495.7 175.7 L 501.4 136.7 L 507.0 89.9 L 512.7 35.0 L 518.3 67.4 L 524.0 97.8 L 529.6 125.1 L 535.2 75.9 L 540.9 35.0 L 546.5 52.3 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#ff4f65" stroke-width="1.6" opacity="0.7" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 215.8 L 66.3 231.3 L 72.0 245.3 L 77.6 220.2 L 83.2 190.0 L 88.9 208.1 L 94.6 175.6 L 100.2 195.1 L 105.8 160.0 L 111.5 181.0 L 117.2 200.0 L 122.8 217.1 L 128.4 186.4 L 134.1 149.5 L 139.8 171.6 L 145.4 131.8 L 151.1 83.9 L 156.7 112.6 L 162.3 61.0 L 168.0 92.0 L 173.6 119.9 L 179.3 145.0 L 185.0 167.5 L 190.6 187.9 L 196.2 151.3 L 201.9 173.2 L 207.6 193.0 L 213.2 210.8 L 218.8 178.8 L 224.5 198.0 L 230.2 215.3 L 235.8 230.8 L 241.5 202.8 L 247.1 169.2 L 252.8 128.9 L 258.4 153.1 L 264.1 174.9 L 269.7 135.7 L 275.4 159.2 L 281.0 116.8 L 286.6 66.1 L 292.3 96.5 L 297.9 124.0 L 303.6 148.6 L 309.2 170.9 L 314.9 130.9 L 320.6 154.9 L 326.2 111.7 L 331.9 137.6 L 337.5 160.9 L 343.1 118.9 L 348.8 144.1 L 354.4 166.8 L 360.1 187.2 L 365.8 205.6 L 371.4 172.5 L 377.0 132.8 L 382.7 156.6 L 388.3 178.1 L 394.0 197.3 L 399.6 162.6 L 405.3 121.0 L 410.9 71.0 L 416.6 35.0 L 422.2 47.0 L 427.9 79.4 L 433.6 108.6 L 439.2 134.8 L 444.8 87.6 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 40.5 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 215.8 L 66.3 231.3 L 72.0 203.4 L 77.6 170.0 L 83.2 129.8 L 88.9 153.9 L 94.6 175.6 L 100.2 195.1 L 105.8 212.7 L 111.5 181.0 L 117.2 200.0 L 122.8 217.1 L 128.4 232.5 L 134.1 246.3 L 139.8 258.8 L 145.4 236.4 L 151.1 209.5 L 156.7 177.2 L 162.3 138.4 L 168.0 161.7 L 173.6 182.6 L 179.3 201.4 L 185.0 167.5 L 190.6 187.9 L 196.2 206.2 L 201.9 222.6 L 207.6 237.5 L 213.2 250.8 L 218.8 262.8 L 224.5 241.2 L 230.2 215.3 L 235.8 184.1 L 241.5 202.8 L 247.1 219.6 L 252.8 234.7 L 258.4 207.5 L 264.1 223.9 L 269.7 194.5 L 275.4 159.2 L 281.0 180.3 L 286.6 199.4 L 292.3 216.5 L 297.9 185.7 L 303.6 204.2 L 309.2 220.9 L 314.9 235.9 L 320.6 249.4 L 326.2 261.5 L 331.9 239.6 L 337.5 252.8 L 343.1 229.1 L 348.8 243.3 L 354.4 256.1 L 360.1 233.1 L 365.8 246.9 L 371.4 259.3 L 377.0 237.0 L 382.7 250.3 L 388.3 226.3 L 394.0 240.7 L 399.6 253.7 L 405.3 265.4 L 410.9 244.4 L 416.6 257.0 L 422.2 234.2 L 427.9 206.9 L 433.6 223.3 L 439.2 238.1 L 444.8 211.5 L 450.5 227.4 L 456.1 241.8 L 461.8 254.7 L 467.4 266.3 L 473.1 245.4 L 478.8 220.3 L 484.4 235.4 L 490.1 208.3 L 495.7 175.7 L 501.4 136.7 L 507.0 160.1 L 512.7 181.2 L 518.3 143.3 L 524.0 97.8 L 529.6 43.2 L 535.2 35.0 L 540.9 35.0 L 546.5 52.3 L 552.2 84.2 L 557.9 112.9 L 563.5 61.3 L 569.1 92.2 L 574.8 120.1 L 580.5 145.2 L 586.1 167.7 L 591.8 127.1 L 597.4 151.5 L 603.0 107.6 L 608.7 133.9 L 614.4 157.6 L 620.0 178.9" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 266.2 L 72.0 245.3 L 77.6 220.2 L 83.2 235.2 L 88.9 248.8 L 94.6 261.0 L 100.2 272.0 L 105.8 252.2 L 111.5 264.1 L 117.2 242.7 L 122.8 255.5 L 128.4 232.5 L 134.1 246.3 L 139.8 221.4 L 145.4 236.4 L 151.1 249.8 L 156.7 261.9 L 162.3 272.8 L 168.0 282.6 L 173.6 265.0 L 179.3 275.5 L 185.0 256.5 L 190.6 267.9 L 196.2 247.3 L 201.9 259.7 L 207.6 237.5 L 213.2 250.8 L 218.8 262.8 L 224.5 273.6 L 230.2 283.3 L 235.8 265.8 L 241.5 244.8 L 247.1 219.6 L 252.8 189.4 L 258.4 207.5 L 264.1 223.9 L 269.7 194.5 L 275.4 159.2 L 281.0 116.8 L 286.6 66.1 L 292.3 96.5 L 297.9 124.0 L 303.6 74.6 L 309.2 104.2 L 314.9 130.9 L 320.6 154.9 L 326.2 176.5 L 331.9 195.9 L 337.5 160.9 L 343.1 118.9 L 348.8 144.1 L 354.4 98.8 L 360.1 44.4 L 365.8 35.0 L 371.4 35.0 L 377.0 35.0 L 382.7 35.0 L 388.3 35.0 L 394.0 62.4 L 399.6 35.0 L 405.3 37.7 L 410.9 35.0 L 416.6 35.0 L 422.2 35.0 L 427.9 35.0 L 433.6 35.0 L 439.2 35.0 L 444.8 35.0 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 35.0 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 58.7 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 231.3 L 72.0 203.4 L 77.6 220.2 L 83.2 235.2 L 88.9 208.1 L 94.6 224.4 L 100.2 195.1 L 105.8 212.7 L 111.5 228.5 L 117.2 200.0 L 122.8 217.1 L 128.4 232.5 L 134.1 246.3 L 139.8 221.4 L 145.4 191.5 L 151.1 209.5 L 156.7 225.6 L 162.3 240.1 L 168.0 214.0 L 173.6 182.6 L 179.3 145.0 L 185.0 99.8 L 190.6 45.6 L 196.2 35.0 L 201.9 35.0 L 207.6 35.0 L 213.2 35.0 L 218.8 35.0 L 224.5 35.0 L 230.2 35.0 L 235.8 35.0 L 241.5 35.0 L 247.1 35.0 L 252.8 35.0 L 258.4 35.0 L 264.1 35.0 L 269.7 35.0 L 275.4 35.0 L 281.0 35.0 L 286.6 35.0 L 292.3 35.0 L 297.9 35.0 L 303.6 35.0 L 309.2 35.0 L 314.9 35.0 L 320.6 35.0 L 326.2 35.0 L 331.9 35.0 L 337.5 35.0 L 343.1 35.0 L 348.8 35.0 L 354.4 35.0 L 360.1 35.0 L 365.8 35.0 L 371.4 35.0 L 377.0 35.0 L 382.7 35.0 L 388.3 35.0 L 394.0 35.0 L 399.6 35.0 L 405.3 35.0 L 410.9 35.0 L 416.6 35.0 L 422.2 35.0 L 427.9 35.0 L 433.6 35.0 L 439.2 35.0 L 444.8 35.0 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 35.0 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 231.3 L 72.0 245.3 L 77.6 257.8 L 83.2 269.1 L 88.9 248.8 L 94.6 261.0 L 100.2 272.0 L 105.8 252.2 L 111.5 264.1 L 117.2 274.8 L 122.8 284.4 L 128.4 293.0 L 134.1 300.8 L 139.8 286.8 L 145.4 295.2 L 151.1 302.8 L 156.7 309.6 L 162.3 297.3 L 168.0 304.7 L 173.6 311.3 L 179.3 299.4 L 185.0 306.5 L 190.6 293.6 L 196.2 301.4 L 201.9 308.3 L 207.6 295.8 L 213.2 303.3 L 218.8 310.1 L 224.5 297.9 L 230.2 283.3 L 235.8 265.8 L 241.5 276.3 L 247.1 285.8 L 252.8 294.3 L 258.4 301.9 L 264.1 288.2 L 269.7 271.6 L 275.4 281.5 L 281.0 290.5 L 286.6 298.5 L 292.3 284.0 L 297.9 266.7 L 303.6 245.9 L 309.2 220.9 L 314.9 235.9 L 320.6 208.9 L 326.2 225.1 L 331.9 195.9 L 337.5 160.9 L 343.1 181.9 L 348.8 144.1 L 354.4 166.8 L 360.1 187.2 L 365.8 150.5 L 371.4 172.5 L 377.0 132.8 L 382.7 85.2 L 388.3 113.8 L 394.0 62.4 L 399.6 93.2 L 405.3 121.0 L 410.9 146.0 L 416.6 101.0 L 422.2 128.0 L 427.9 79.4 L 433.6 35.0 L 439.2 35.0 L 444.8 35.0 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 35.0 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#ff4f65" stroke-width="1.6" opacity="0.7" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 266.2 L 72.0 245.3 L 77.6 257.8 L 83.2 235.2 L 88.9 208.1 L 94.6 175.6 L 100.2 136.5 L 105.8 89.7 L 111.5 117.8 L 117.2 143.1 L 122.8 97.5 L 128.4 42.9 L 134.1 35.0 L 139.8 35.0 L 145.4 35.0 L 151.1 35.0 L 156.7 35.0 L 162.3 61.0 L 168.0 92.0 L 173.6 119.9 L 179.3 69.7 L 185.0 35.0 L 190.6 45.6 L 196.2 35.0 L 201.9 35.0 L 207.6 35.0 L 213.2 35.0 L 218.8 35.0 L 224.5 35.0 L 230.2 35.0 L 235.8 35.0 L 241.5 35.0 L 247.1 35.0 L 252.8 35.0 L 258.4 35.0 L 264.1 35.0 L 269.7 35.0 L 275.4 35.0 L 281.0 35.0 L 286.6 35.0 L 292.3 35.0 L 297.9 35.0 L 303.6 35.0 L 309.2 35.0 L 314.9 35.0 L 320.6 35.0 L 326.2 35.0 L 331.9 35.0 L 337.5 35.0 L 343.1 35.0 L 348.8 35.0 L 354.4 35.0 L 360.1 35.0 L 365.8 35.0 L 371.4 35.0 L 377.0 35.0 L 382.7 35.0 L 388.3 35.0 L 394.0 35.0 L 399.6 35.0 L 405.3 35.0 L 410.9 35.0 L 416.6 35.0 L 422.2 35.0 L 427.9 35.0 L 433.6 35.0 L 439.2 35.0 L 444.8 35.0 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 35.0 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 266.2 L 72.0 276.7 L 77.6 286.1 L 83.2 269.1 L 88.9 248.8 L 94.6 261.0 L 100.2 272.0 L 105.8 281.9 L 111.5 264.1 L 117.2 274.8 L 122.8 255.5 L 128.4 267.1 L 134.1 246.3 L 139.8 258.8 L 145.4 236.4 L 151.1 209.5 L 156.7 225.6 L 162.3 240.1 L 168.0 253.2 L 173.6 265.0 L 179.3 275.5 L 185.0 256.5 L 190.6 233.6 L 196.2 247.3 L 201.9 222.6 L 207.6 193.0 L 213.2 157.4 L 218.8 114.7 L 224.5 140.4 L 230.2 94.3 L 235.8 121.9 L 241.5 146.8 L 247.1 169.2 L 252.8 128.9 L 258.4 153.1 L 264.1 109.5 L 269.7 57.3 L 275.4 88.6 L 281.0 116.8 L 286.6 66.1 L 292.3 96.5 L 297.9 41.7 L 303.6 35.0 L 309.2 35.0 L 314.9 35.0 L 320.6 35.0 L 326.2 35.0 L 331.9 35.0 L 337.5 35.0 L 343.1 35.0 L 348.8 35.0 L 354.4 35.0 L 360.1 35.0 L 365.8 35.0 L 371.4 35.0 L 377.0 35.0 L 382.7 35.0 L 388.3 35.0 L 394.0 35.0 L 399.6 35.0 L 405.3 35.0 L 410.9 35.0 L 416.6 35.0 L 422.2 35.0 L 427.9 35.0 L 433.6 35.0 L 439.2 35.0 L 444.8 35.0 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 35.0 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 215.8 L 66.3 231.3 L 72.0 203.4 L 77.6 170.0 L 83.2 129.8 L 88.9 81.6 L 94.6 110.5 L 100.2 136.5 L 105.8 160.0 L 111.5 181.0 L 117.2 200.0 L 122.8 217.1 L 128.4 232.5 L 134.1 204.8 L 139.8 221.4 L 145.4 236.4 L 151.1 249.8 L 156.7 225.6 L 162.3 196.5 L 168.0 214.0 L 173.6 229.7 L 179.3 243.8 L 185.0 218.4 L 190.6 233.6 L 196.2 247.3 L 201.9 259.7 L 207.6 270.8 L 213.2 280.8 L 218.8 289.8 L 224.5 273.6 L 230.2 283.3 L 235.8 292.1 L 241.5 276.3 L 247.1 285.8 L 252.8 294.3 L 258.4 301.9 L 264.1 308.8 L 269.7 296.4 L 275.4 281.5 L 281.0 263.7 L 286.6 242.3 L 292.3 216.5 L 297.9 232.0 L 303.6 245.9 L 309.2 258.4 L 314.9 269.6 L 320.6 249.4 L 326.2 261.5 L 331.9 239.6 L 337.5 252.8 L 343.1 264.6 L 348.8 243.3 L 354.4 217.8 L 360.1 233.1 L 365.8 205.6 L 371.4 222.1 L 377.0 237.0 L 382.7 210.2 L 388.3 226.3 L 394.0 240.7 L 399.6 253.7 L 405.3 230.3 L 410.9 244.4 L 416.6 257.0 L 422.2 268.4 L 427.9 247.9 L 433.6 223.3 L 439.2 193.8 L 444.8 211.5 L 450.5 227.4 L 456.1 198.8 L 461.8 216.0 L 467.4 231.5 L 473.1 203.6 L 478.8 220.3 L 484.4 235.4 L 490.1 208.3 L 495.7 224.5 L 501.4 239.1 L 507.0 252.3 L 512.7 264.2 L 518.3 242.8 L 524.0 217.2 L 529.6 232.6 L 535.2 204.9 L 540.9 221.5 L 546.5 236.5 L 552.2 209.6 L 557.9 225.7 L 563.5 196.7 L 569.1 161.9 L 574.8 182.8 L 580.5 201.6 L 586.1 167.7 L 591.8 188.0 L 597.4 151.5 L 603.0 173.4 L 608.7 193.1 L 614.4 157.6 L 620.0 115.0" fill="none" stroke="#ff4f65" stroke-width="1.6" opacity="0.7" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 215.8 L 66.3 231.3 L 72.0 245.3 L 77.6 220.2 L 83.2 235.2 L 88.9 208.1 L 94.6 224.4 L 100.2 195.1 L 105.8 212.7 L 111.5 181.0 L 117.2 143.1 L 122.8 165.9 L 128.4 186.4 L 134.1 204.8 L 139.8 221.4 L 145.4 236.4 L 151.1 209.5 L 156.7 177.2 L 162.3 138.4 L 168.0 161.7 L 173.6 119.9 L 179.3 69.7 L 185.0 35.0 L 190.6 45.6 L 196.2 78.1 L 201.9 35.0 L 207.6 54.7 L 213.2 86.3 L 218.8 114.7 L 224.5 63.5 L 230.2 94.3 L 235.8 38.9 L 241.5 72.1 L 247.1 35.0 L 252.8 48.2 L 258.4 35.0 L 264.1 35.0 L 269.7 35.0 L 275.4 35.0 L 281.0 35.0 L 286.6 35.0 L 292.3 35.0 L 297.9 41.7 L 303.6 74.6 L 309.2 35.0 L 314.9 50.9 L 320.6 82.9 L 326.2 35.0 L 331.9 35.0 L 337.5 35.0 L 343.1 35.0 L 348.8 35.0 L 354.4 35.0 L 360.1 35.0 L 365.8 35.0 L 371.4 35.0 L 377.0 35.0 L 382.7 35.0 L 388.3 35.0 L 394.0 35.0 L 399.6 35.0 L 405.3 35.0 L 410.9 35.0 L 416.6 35.0 L 422.2 35.0 L 427.9 35.0 L 433.6 35.0 L 439.2 35.0 L 444.8 35.0 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 35.0 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 215.8 L 66.3 184.8 L 72.0 147.6 L 77.6 103.0 L 83.2 129.8 L 88.9 153.9 L 94.6 175.6 L 100.2 136.5 L 105.8 160.0 L 111.5 117.8 L 117.2 67.2 L 122.8 35.0 L 128.4 35.0 L 134.1 35.0 L 139.8 35.0 L 145.4 35.0 L 151.1 35.0 L 156.7 35.0 L 162.3 35.0 L 168.0 35.0 L 173.6 35.0 L 179.3 35.0 L 185.0 35.0 L 190.6 35.0 L 196.2 35.0 L 201.9 35.0 L 207.6 35.0 L 213.2 35.0 L 218.8 35.0 L 224.5 35.0 L 230.2 35.0 L 235.8 35.0 L 241.5 35.0 L 247.1 35.0 L 252.8 35.0 L 258.4 35.0 L 264.1 35.0 L 269.7 35.0 L 275.4 35.0 L 281.0 35.0 L 286.6 35.0 L 292.3 35.0 L 297.9 35.0 L 303.6 35.0 L 309.2 35.0 L 314.9 35.0 L 320.6 35.0 L 326.2 35.0 L 331.9 35.0 L 337.5 35.0 L 343.1 35.0 L 348.8 35.0 L 354.4 35.0 L 360.1 35.0 L 365.8 35.0 L 371.4 35.0 L 377.0 35.0 L 382.7 35.0 L 388.3 35.0 L 394.0 35.0 L 399.6 35.0 L 405.3 35.0 L 410.9 35.0 L 416.6 35.0 L 422.2 35.0 L 427.9 35.0 L 433.6 35.0 L 439.2 35.0 L 444.8 35.0 L 450.5 35.0 L 456.1 35.0 L 461.8 35.0 L 467.4 35.0 L 473.1 35.0 L 478.8 35.0 L 484.4 35.0 L 490.1 35.0 L 495.7 35.0 L 501.4 35.0 L 507.0 35.0 L 512.7 35.0 L 518.3 35.0 L 524.0 35.0 L 529.6 35.0 L 535.2 35.0 L 540.9 35.0 L 546.5 35.0 L 552.2 35.0 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#f6bd52" stroke-width="1.2" opacity="0.4" class="draw-line-fan"/>
<path d="M 55.0 241.7 L 60.6 254.6 L 66.3 231.3 L 72.0 245.3 L 77.6 257.8 L 83.2 235.2 L 88.9 248.8 L 94.6 261.0 L 100.2 272.0 L 105.8 281.9 L 111.5 264.1 L 117.2 274.8 L 122.8 284.4 L 128.4 293.0 L 134.1 300.8 L 139.8 286.8 L 145.4 295.2 L 151.1 302.8 L 156.7 309.6 L 162.3 297.3 L 168.0 304.7 L 173.6 291.4 L 179.3 275.5 L 185.0 256.5 L 190.6 267.9 L 196.2 247.3 L 201.9 259.7 L 207.6 237.5 L 213.2 210.8 L 218.8 226.8 L 224.5 241.2 L 230.2 254.2 L 235.8 230.8 L 241.5 202.8 L 247.1 219.6 L 252.8 234.7 L 258.4 248.3 L 264.1 260.6 L 269.7 271.6 L 275.4 281.5 L 281.0 263.7 L 286.6 274.4 L 292.3 255.1 L 297.9 232.0 L 303.6 204.2 L 309.2 170.9 L 314.9 130.9 L 320.6 154.9 L 326.2 176.5 L 331.9 195.9 L 337.5 213.4 L 343.1 181.9 L 348.8 200.8 L 354.4 217.8 L 360.1 233.1 L 365.8 246.9 L 371.4 222.1 L 377.0 237.0 L 382.7 210.2 L 388.3 178.1 L 394.0 197.3 L 399.6 162.6 L 405.3 183.5 L 410.9 202.2 L 416.6 219.1 L 422.2 188.7 L 427.9 206.9 L 433.6 223.3 L 439.2 193.8 L 444.8 211.5 L 450.5 227.4 L 456.1 241.8 L 461.8 216.0 L 467.4 231.5 L 473.1 245.4 L 478.8 220.3 L 484.4 235.4 L 490.1 208.3 L 495.7 224.5 L 501.4 195.3 L 507.0 212.8 L 512.7 181.2 L 518.3 200.2 L 524.0 217.2 L 529.6 232.6 L 535.2 204.9 L 540.9 171.8 L 546.5 132.0 L 552.2 84.2 L 557.9 35.0 L 563.5 35.0 L 569.1 35.0 L 574.8 35.0 L 580.5 35.0 L 586.1 35.0 L 591.8 35.0 L 597.4 35.0 L 603.0 35.0 L 608.7 35.0 L 614.4 35.0 L 620.0 35.0" fill="none" stroke="#ff4f65" stroke-width="1.6" opacity="0.7" class="draw-line-fan"/>
<text x="337.5" y="386" text-anchor="middle" fill="#92a59c" font-size="11">Trades (same 45% win rate, 2:1 reward — only size differs)</text>
<rect x="55" y="360" width="12" height="12" rx="3" fill="#14d991" opacity="0.6"/><text x="73" y="370" fill="#92a59c" font-size="12">2% risk: survived (15/15)</text>
<rect x="255" y="360" width="12" height="12" rx="3" fill="#f6bd52" opacity="0.6"/><text x="273" y="370" fill="#92a59c" font-size="12">10% risk: survived (9/15)</text>
<rect x="455" y="360" width="12" height="12" rx="3" fill="#ff4f65" opacity="0.8"/><text x="473" y="370" fill="#92a59c" font-size="12">Hit ruin (6)</text>
</svg>
<figcaption>Illustrative simulation: 30 paths, same 45% win rate and 2:1 edge. Only the risk per trade differs — 2% vs 10%.</figcaption>
</figure>

### Set your own ruin line: the custom threshold method

So far we have defined ruin as losing the whole account — U = 1 ÷ risk fraction. But nothing forces you to use zero. If ruin *for you* means a 50% drawdown, the number of risk units changes: **U = ln(1 − threshold) ÷ ln(1 − risk fraction)**. One worked line: for Example 1's trader (base 0.6111, 2% risk) with ruin defined as a 50% drawdown, U = ln(0.5) ÷ ln(0.98) ≈ 34.3 risk units, so ruin = 0.6111^34.3 — a few millionths of a percent, effectively zero. The method matters more than the answer: pick the drawdown that would end *your* trading, plug it in, and let the formula tell you what your personal survival odds really are.

## How Trading Costs Quietly Raise Your Risk of Ruin

Every rupee of cost — brokerage, STT, exchange charges, GST, funding — comes out of your average win and gets added to your average loss. That shrinks Rp, which shrinks A, which raises ruin. Costs do not sit next to your edge; they eat it from the inside.

A concrete illustration for Indian options traders. Suppose a strategy averages a ₹650 win and a ₹500 loss (Rp = 1.3, positive expectancy). Our cost breakdown found that a single NIFTY lot round trip costs roughly ₹63 in total charges — paid whether you win or lose. Net of costs, the average win is really ₹587 and the average loss is really ₹563: Rp falls to about 1.04, and expectancy drops to 0.45 × 587 − 0.55 × 563 ≈ **−₹45 per trade**. A strategy that looked borderline-positive is now mathematically doomed — negative expectancy, certain eventual ruin — and the trader never changed a thing about their entries.

The key facts on Indian options costs, effective **1 April 2026** under Budget 2026: **STT on selling option premium is 0.15%**, and **STT on exercised in-the-money options is 0.15% of intrinsic value**. If you see a lower exercised-STT rate quoted anywhere, it is outdated. For the full rupee-by-rupee breakdown, read our [complete guide to options trading charges in India](/articles/options-trading-charges-india/).

Crypto traders face the same mechanism through funding: on perpetual futures, funding is charged on your full notional position, every 8 hours, win or lose — a recurring drag on expectancy that compounds with holding time and leverage. Our [crypto futures funding guide](/articles/crypto-futures-funding-rates/) works through exactly what that costs.

The practical rule: **always compute expectancy and risk of ruin on net-of-cost numbers.** Gross edge is a fantasy; the market pays you in net.

## Kelly Criterion: The Academic Answer to "How Much Should I Risk?"

If risk of ruin tells you the odds of dying at a given size, the Kelly criterion attacks from the other direction: it computes the bet size that maximizes long-run logarithmic growth of capital. The formula:

**f\* = (b × p − q) / b**

- **b** — net payoff ratio: average win ÷ average loss (the same Rp as above)
- **p** — probability of winning (your win rate W)
- **q** — probability of losing (1 − p)
- **f\*** — the fraction of capital to risk

Example: p = 0.45, b = 2 → f\* = (2 × 0.45 − 0.55) / 2 = 0.35 / 2 = **17.5%** of capital per trade.

Before anyone risks 17.5% on anything: **full Kelly is notoriously aggressive.** It maximizes growth *on paper*, assuming your edge is known exactly and never changes — and it produces drawdowns most human traders cannot psychologically survive. This is why the practitioner convention is **fractional Kelly: betting one-quarter to one-half of the full Kelly fraction.** Half-Kelly on the example above is 8.75%; quarter-Kelly is about 4.4% — well above what most disciplined traders actually risk, which tells you how wide the gap is between academic optimality and tradable reality.

Kelly connects directly back to this article's machinery: full-Kelly sizing sits at the peak of the growth-vs-ruin curve, and sizing *above* it increases both drawdowns and long-run risk of ruin — more pain for less growth. That is why fractional Kelly and the 1% rule are the same instinct expressed two ways: both deliberately step back from the mathematical maximum to buy survival.

Thorp's "The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market" (2006, a chapter in the Handbook of Asset and Liability Management, revisiting his earlier work) is the standard textbook treatment. The honest summary: Kelly is a ceiling for thinking, not a number to trade. It tells you the largest size that can be justified; wisdom lives well below it.

## Survival Rules From Traders Who Didn't Blow Up

Everything below is **practitioner convention** — habits passed down by traders who survived — not mathematical law. The math gives you probabilities; these rules are how people live inside them.

- **The 1% rule.** Risk no more than ~1% of your account on any single trade. As the table above showed, at 1% risk, ruin for a strategy with a solid edge rounds to zero — but thin edges are the exception: a 40% win rate at 1.55:1 still has positive expectancy yet carries ~3.8% ruin even at 1% risk. The 1% rule makes survival likely, not certain. It is a convention, not a theorem — but it is a convention with the exponential table behind it.
- **Daily loss limits.** Many traders stop for the day after losing ~3% of the account. The logic is not mathematical; it is psychological. Large losing days are when discipline breaks and revenge trading starts, and revenge trading has no win rate worth computing.
- **Know when to stop trading the strategy, not just the day.** A circuit breaker like "pause after a 15–20% drawdown and revalidate the edge before resuming" is a convention some traders use. The point: drawdowns beyond your plan are evidence your inputs (win rate, payoff) may no longer describe reality — and the formula is only as honest as its inputs.
- **Pick your acceptable ruin deliberately.** Some traders use **<1% risk of ruin as a personal threshold** — one trader's line in the sand, not a universal standard. There is no officially "correct" number. The right question is: *what probability of losing this account can you genuinely accept?* Compute your number, compare it to your threshold, and size down until the two agree.

## What the Formula Cannot Tell You: Honest Limitations

> **Before you trust any number here, read this.**
>
> - **Stationary, known inputs are assumed.** The formula treats your win rate and payoff ratio as fixed, known constants. In reality you *estimate* them from past trades, and past performance does not guarantee future results. Garbage inputs, garbage probability.
> - **Trades are assumed independent and identical (iid).** Real trading violates this constantly: markets regime-shift, volatility clusters, your execution degrades after losses, and correlated positions can lose together. The formula sees none of that.
> - **No account top-ups are modeled.** Adding fresh capital mid-drawdown resets the math in ways the formula does not capture — which also means "I'll just add funds" is not a risk management plan, it is a confession that you don't have one.
> - **This is an unbounded-sequence probability — "ever", not "within N trades."** The formula answers "what are the odds of *eventual* ruin over an infinite sequence?" It does not tell you your odds of ruin within your next 100 trades. For that, you need Monte Carlo simulation — running thousands of simulated trade sequences and counting how many die. For a quick version in your own spreadsheet: generate a few hundred random trade sequences with RAND(), count how many hit your ruin line, and divide by the total — that fraction is your finite-horizon estimate.
> - **Fixed-percent compounding vs fixed-cash risk differ.** This article's U assumes fixed-*fractional* sizing (risk X% of current equity, so losses compound). If you risk fixed rupees per trade instead, the math changes — fixed-cash risk is harsher in drawdowns because each loss takes a bigger percentage bite as the account shrinks.
> - **Always sensitivity-check.** Re-run your numbers with your win rate knocked down 5–10 percentage points and your payoff ratio trimmed. If your survival depends on your most optimistic estimates being exactly right, you do not have a margin of safety — you have a hope.

## Make It Personal: Estimating Your Own Risk of Ruin

You need about fifty to a hundred of your own trades — live or paper — with honest records. Then:

1. **Compute your win rate (W)** and loss rate (L = 1 − W).
2. **Compute your average win and average loss, net of all costs** — brokerage, STT, funding, everything. Divide: Rp = average win ÷ average loss.
3. **Compute expectancy** = (W × average win) − (L × average loss). If it is not positive, stop here — you have a strategy problem, not a sizing problem.
4. **Compute A** = (W × Rp − L) / (W × Rp + L), and **U** = 1 ÷ your risk fraction per trade.
5. **Compute ((1 − A) / (1 + A))^U.** That is your risk of ruin.
6. **Sensitivity-check it:** knock 5–10 points off your win rate, trim Rp, and recompute. Done once, on Example 1's trader: with W knocked from 0.45 to 0.40 and Rp trimmed from 2 to 1.8, A = 0.0909, the base becomes 0.8333, and 0.8333^50 ≈ 0.011% — still effectively zero, so the strategy passes the pessimistic test. If the pessimistic number came back at 5%+, you'd size down until it clears your threshold.

50 trades gives a rough sketch, not a measurement — this is exactly why the pessimistic rerun is the real number you should trade on.

A spreadsheet does all of this in minutes. Or skip the spreadsheet: our free [risk of ruin calculator](/tools/risk-of-ruin/) runs the same math instantly — plug in your win rate, payoff and risk per trade and get your number.

> **Educational disclaimer:** This article is for education only and is not financial advice. Trading involves substantial risk of loss. Nothing here tells you how much to risk — it teaches you how to measure the risk you're already taking.

## Sources

- [Union Budget 2026–27 speech, para 140 (1 February 2026)](https://www.indiabudget.gov.in/doc/budget_speech.pdf) — STT rates on futures (0.05%) and on options premium and exercise (0.15%).

## Frequently Asked Questions

### Is risking 1% per trade enough?

For a strategy with a genuine, solid positive edge, 1% per trade drives the mathematical risk of ruin to effectively zero — but thin edges survive less comfortably: a 40% win rate at 1.55:1 still carries ~3.8% ruin even at 1% risk. The 1% rule makes survival likely, not certain — your expectancy must be real and net of costs, and 1% protects the account's *life*, not your comfort.

### What is a good risk of ruin percentage?

Below 1% is the professional standard. The [Risk of Ruin Calculator](/tools/risk-of-ruin/) solves for the largest risk per trade that keeps your ruin probability at or below 1%. No one answer counts as universal — only deliberate ones: some traders adopt <1% as a personal threshold, others tolerate more for small speculative accounts. Make the threshold concrete: size until your *pessimistic-case* number — ruin recomputed with your win rate knocked down and payoff trimmed — clears 1%.

### Does leverage change my risk of ruin?

Leverage does not change the formula, but it changes the inputs: it multiplies how much account equity each price move represents, raising your *effective* risk fraction per trade. Compute ruin on what you actually stand to lose as a fraction of equity — not on the notional position size.

### Do trading costs change my risk of ruin?

Yes — directly: brokerage, STT, exchange charges, GST, and funding all reduce your average win and inflate your average loss, lowering your payoff ratio and expectancy. A strategy with thin edge can flip from positive to negative expectancy once costs are counted — and negative expectancy means certain eventual ruin regardless of sizing, so always run the formula on net-of-cost numbers.

### What should I do if I'm already in a deep drawdown?

Stop and measure first: compute your current drawdown and the gain needed to recover, then reduce size or pause, and revalidate your expectancy on recent trades, net of costs. If the edge is gone, the problem is the strategy, not your psychology — and if losses are affecting your wellbeing or finances, step away and seek appropriate professional help.


### How do I calculate risk of ruin?

From three inputs — win rate (W), payoff ratio (Rp, your average win ÷ average loss), and risk per trade. First compute A = (W × Rp − L) ÷ (W × Rp + L), where L = 1 − W. Then RoR = ((1 − A) ÷ (1 + A))^U, where U = 1 ÷ risk fraction — at 1% risk, U = 100. This article runs the full calculation in three worked examples, or use the free [Risk of Ruin Calculator](/tools/risk-of-ruin/) to do it for you.
