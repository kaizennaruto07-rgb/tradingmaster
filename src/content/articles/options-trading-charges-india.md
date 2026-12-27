---
title: "Options Trading Charges & STT in India: ₹63 a Lot"
description: "One NIFTY lot at ₹100 premium costs ~₹63 in total charges. Every line of the bill — STT, brokerage, exchange fees, GST, stamp duty — and the true breakeven."
meta_description: "One NIFTY lot at ₹100 premium costs ~₹63 in total charges. Every line of the bill — STT, brokerage, exchange fees, GST, stamp duty — and the true breakeven."
date: 2026-10-02
author: Kaizen
tag: "Indian options · Charges"
keywords: ["options trading charges india", "STT on options", "options brokerage charges", "NIFTY options cost"]
---

## The short answer: what you'll actually pay on an options trade

Here's the headline number: **buying and selling one NIFTY option lot (premium ₹100, one lot of 65 shares) costs roughly ₹63 in total charges — ₹26.53 on the buy leg and ₹36.08 on the sell leg.** That's about ₹0.96 per share just to get in and out. The option has to move in your favour by that much before you've made a single rupee of profit.

Below: every charge line by line, the exact maths for buying and for selling, and why most traders undercount what they really pay.

*Charge figures verified as of September 2026. Broker fee schedules change — always confirm with your broker's latest schedule before trading.*

## Why options traders underestimate their costs

Most traders look at one number: brokerage. A discount broker advertises "₹20 per order" (the Zerodha-style flat fee, verified September 2026 — the norm, though not universal; full-service brokers charge differently), and the trader files it away as "my cost is ₹20."

That is the advertised-brokerage trap. On a typical options round trip, brokerage is the single biggest line item — but it's only about 60% of the total bill. The rest comes from four charges the broker doesn't set and can't waive: **Securities Transaction Tax (STT), exchange transaction charges, SEBI turnover fee, and stamp duty**, plus **GST** on some of them. None of these show up in the broker's marketing. All of them come out of your P&L.

The other trap is assuming these are negligible. On a small option premium they are not. Paying ₹62.61 on ₹13,000 of round-trip premium turnover is roughly 0.48% of the trade — paid in full whether you win or lose.

## The six options trading charges, explained one by one

Every options trade in India carries some combination of these six charges:

| # | Charge | Rate | Who pays | Which leg |
|---|--------|------|----------|-----------|
| 1 | Brokerage | Flat ~₹20 per executed order (discount-broker norm) | Both buyer and seller | Both legs |
| 2 | STT (Securities Transaction Tax) | 0.15% of premium on sale; 0.15% of intrinsic value on exercise | Seller (sale) / purchaser (exercise) | Sale leg only |
| 3 | Exchange transaction charges | NSE: ₹35.53 per lakh (0.03553%); BSE Sensex/Bankex: ₹3,250 per crore (Oct-2024 figure) | Both | Both legs |
| 4 | SEBI turnover fee | ₹10 per crore (0.0001%) | Both | Both legs |
| 5 | Stamp duty | 0.003% of premium turnover | Both | **Buy side only** |
| 6 | GST | 18% on (brokerage + exchange transaction charges + SEBI turnover fee) | Both | Both legs |

Two rules govern the whole bill: **all charges are computed on premium turnover, never on notional value**, and **there are no DP (depository) charges in F&O** — that's an equity-delivery concept that doesn't apply here.

### Brokerage — the advertised number

Brokerage is what your broker charges per executed order. The discount-broker norm is a flat **₹20 per executed order** (Zerodha, verified September 2026), so a round trip — buy and sell, two orders — costs ₹40 in brokerage. Full-service brokers may charge a percentage instead, and even discount brokers' plans can vary by segment, so check your broker's schedule rather than assuming ₹20.

### STT — the one most traders get wrong

STT has two different treatments for options, and mixing them up is the most common costing mistake:

- **On the sale of an option:** 0.15% of the premium, paid by the seller. This rate is effective **1 April 2026** (it was 0.10% before). There is **no STT on buying** an option.
- **On an exercised option:** 0.15% of the intrinsic value, paid by the purchaser. If the option expires worthless, there is no exercise STT.

So STT follows whoever is selling premium or exercising — not whoever opens the trade. That split is what makes buyers and writers pay different totals, as the next section shows.

## How to Calculate STT on Options in India

STT on options is a percentage of the premium you sell, not of the contract value: STT = premium × 0.15%. One NIFTY lot at a ₹100 premium is ₹6,500 of premium, so the STT on the sale leg is 0.15% × ₹6,500 = ₹9.75. If the option is exercised instead, STT is 0.15% of the intrinsic value, paid by the purchaser.

### Exchange transaction charges (NSE and BSE)

The exchanges charge a percentage of premium turnover on both the buy and sell sides:

- **NSE:** ₹35.53 per lakh of premium turnover — that's 0.03553%.
- **BSE (Sensex/Bankex options):** ₹3,250 per crore of premium turnover — the last verified figure is from October 2024. A cut to this rate has been reported for 2026 but is **unverified**, so use the Oct-2024 figure and **check the current BSE circular** before trading.

### SEBI turnover fee, stamp duty, and GST

- **SEBI turnover fee:** ₹10 per crore of premium turnover (0.0001%), on both sides. Tiny, but always there.
- **Stamp duty:** 0.003% of premium turnover, on the **buy side only**. This is the mirror image of STT: where STT hits the sale, stamp duty hits the purchase.
- **GST:** 18%, charged only on **brokerage + exchange transaction charges + the SEBI turnover fee**. STT and stamp duty sit outside GST — you do not pay GST on either.

## Option buyers vs option sellers: what differs and why

The charge schedule is identical for everyone — what differs is *which side of each trade you're on*. Since STT applies to the sale leg and stamp duty applies to the buy leg, a round trip distributes the two charges differently depending on your role:

| Round trip | Entry leg | Exit leg |
|------------|-----------|----------|
| **Buyer** (buy first, sell later) | Stamp duty, no STT | STT, no stamp duty |
| **Writer/seller** (sell first, buy back later) | STT, no stamp duty | Stamp duty, no STT |

Brokerage, exchange transaction charges, and the SEBI fee apply to both legs for both roles. The asymmetry means a buyer's cheapest leg is the entry and the seller's cheapest leg is the exit — and it means you cannot reuse one "options cost" number for both roles. Now, the actual maths.

## Worked example 1: buying a NIFTY option, rupee by rupee

**Setup:** You buy 1 lot of a NIFTY call option at a premium of **₹100** (NIFTY lot size: 65 shares, effective January 2026). Premium turnover per leg = 100 × 65 = **₹6,500**. You sell it later at the same ₹100 premium, so this example shows pure cost — how much you must overcome just to break even.

### Buy leg (entry)

| Charge | Calculation | Amount |
|--------|-------------|--------|
| Brokerage | Flat per order | ₹20.00 |
| NSE transaction charge | 0.03553% × ₹6,500 | ₹2.31 |
| SEBI turnover fee | 0.0001% × ₹6,500 | ₹0.01 |
| Stamp duty (buy side) | 0.003% × ₹6,500 | ₹0.20 |
| STT | None on purchase | ₹0.00 |
| GST | 18% × (₹20.00 + ₹2.31 + ₹0.01) | ₹4.02 |
| **Buy leg total** | | **₹26.53** |

### Sell leg (exit)

| Charge | Calculation | Amount |
|--------|-------------|--------|
| Brokerage | Flat per order | ₹20.00 |
| NSE transaction charge | 0.03553% × ₹6,500 | ₹2.31 |
| SEBI turnover fee | 0.0001% × ₹6,500 | ₹0.01 |
| Stamp duty | None on sale | ₹0.00 |
| STT on sale of option | 0.15% × ₹6,500 | ₹9.75 |
| GST | 18% × (₹20.00 + ₹2.31 + ₹0.01) | ₹4.02 |
| **Sell leg total** | | **₹36.08** |

### Round-trip total

| | Amount |
|--|--------|
| Buy leg | ₹26.53 |
| Sell leg | ₹36.08 |
| **Total cost of the round trip** | **₹62.61** |

The round trip costs **₹62.61** — the headline figure quoted at the top. STT on the sale leg (₹9.75) is the single biggest non-brokerage charge. Spread across 65 shares, your cost is ₹62.61 ÷ 65 = **₹0.96 per share**. The option must move at least ₹0.96 in your favour before you break even.

*Figures rounded to paise; totals may differ by a paisa either way.*

## Worked example 2: selling an option, rupee by rupee

**Setup:** You sell (write) 1 lot of a NIFTY put at a premium of **₹150** (65 shares per lot). Premium turnover per leg = 150 × 65 = **₹9,750**. You buy it back later at the same ₹150 to close. Notice how the STT and stamp-duty positions flip versus the buyer example.

### Sell leg (entry for the writer)

| Charge | Calculation | Amount |
|--------|-------------|--------|
| Brokerage | Flat per order | ₹20.00 |
| NSE transaction charge | 0.03553% × ₹9,750 | ₹3.46 |
| SEBI turnover fee | 0.0001% × ₹9,750 | ₹0.01 |
| STT on sale of option | 0.15% × ₹9,750 | ₹14.63 |
| Stamp duty | None on sale | ₹0.00 |
| GST | 18% × (₹20.00 + ₹3.46 + ₹0.01) | ₹4.23 |
| **Sell leg total** | | **₹42.32** |

### Buy-back leg (exit for the writer)

| Charge | Calculation | Amount |
|--------|-------------|--------|
| Brokerage | Flat per order | ₹20.00 |
| NSE transaction charge | 0.03553% × ₹9,750 | ₹3.46 |
| SEBI turnover fee | 0.0001% × ₹9,750 | ₹0.01 |
| Stamp duty (buy side) | 0.003% × ₹9,750 | ₹0.29 |
| STT | None on purchase | ₹0.00 |
| GST | 18% × (₹20.00 + ₹3.46 + ₹0.01) | ₹4.23 |
| **Buy-back leg total** | | **₹27.99** |

### Round-trip total: **₹70.32**

| | Amount |
|--|--------|
| Sell leg | ₹42.32 |
| Buy-back leg | ₹27.99 |
| **Total cost of the round trip** | **₹70.32** |

That's ₹70.32 ÷ 65 = **₹1.08 per share**. The writer breaks even only if the buy-back premium is at least ₹1.08 below the sale premium (₹148.92 or lower against a ₹150 sale). Two things to take from that: the writer pays STT up front on entry (₹14.63 — the biggest single non-brokerage charge in this trade), and because charges scale with premium, a higher-premium option costs more in absolute rupees than the ₹100 example — even though the structure is identical.

## True breakeven: how costs change which trades are worth taking

Breakeven on an options trade is not the strike price, and it's not the premium you paid. **True breakeven is your entry premium plus (for a buyer) or minus (for a seller) the per-share cost of the round trip.** Everything between gross P&L and net P&L is charges, and ignoring them means taking trades that can't win.

From the two worked examples:

| | Buyer (₹100 premium) | Writer (₹150 premium) |
|--|--|--|
| Round-trip charges | ₹62.61 | ₹70.32 |
| Cost per share | ₹0.96 | ₹1.08 |
| Breakeven premium move | +₹0.96 (exit ≥ ₹100.96) | −₹1.08 (buy-back ≤ ₹148.92) |

Put it in profit terms: if the buyer sells the ₹100 option at ₹120, the gross profit is (120 − 100) × 65 = ₹1,300, but the **net profit is ₹1,300 − ₹62.61 = ₹1,237.39**. The smaller the move, the more that gap matters — a ₹0.50 favourable move shows a "profit" on the screen but is a loss after charges.

This is where an [options breakeven calculator](/tools/options-cost/) earns its keep: plug in the premium, lot size, and exchange before you trade, and it tells you the real number the trade has to beat. Anything that can't clear that number isn't a trade — it's a donation.

## Estimate charges before you trade — and re-check what changes

Costs are knowable before you enter — treat the estimate as part of the trade plan, not an afterthought:

1. **Estimate the round trip before entering.** You know the premium, the lot size, and the exchange. That's everything needed to compute all six charges. If your broker's calculator is clunky, build the formula yourself — the rates in the table above are all you need.
2. **Know which exchange you're trading on.** NSE and BSE charge different transaction fees; the BSE Sensex/Bankex figure in this article is the Oct-2024 verified one, and a reported 2026 cut is unverified — check the current circular.
3. **Watch what you do near expiry.** If an in-the-money option is exercised instead of squared off, STT applies at 0.15% of intrinsic value, paid by the purchaser. On a deep-ITM option, intrinsic-value STT can dwarf every other charge. Squaring off before expiry is usually cheaper — verify the maths for your position.
4. **Count the conditional costs.** Auto square-off charges and call-and-trade fees (around ₹50 + GST per order) are not always-on costs, but if your broker squares you off or you phone in an order, they land on the bill. Add them to the estimate when they apply.
5. **Re-check rates periodically.** SEBI and exchanges revise fee schedules; STT itself changed in April 2026. A calculation from last year's rates is a guess, not an estimate.

## Risks and limitations you must accept

Charges are only half the picture. The other half is that most options traders lose money — a SEBI study found that **roughly 9 out of 10 individual F&O traders lose money** (figures covering approximately the three years to FY24; treat the headline carefully, but the direction is unambiguous). Understanding charges does not change those odds by itself.

What understanding charges *does* change is your trade selection: it stops you from taking trades that can't win, and it forces honest P&L accounting. It does not guarantee profit, it does not make a strategy safe, and breakeven maths is not a trading signal.

The framework itself sets limits too: SEBI's F&O framework sets minimum contract sizes in the **₹15–20 lakh** range and one weekly expiry per exchange — options are leveraged instruments by construction, and leverage amplifies losses as readily as gains. This article is educational content, not financial advice, and nothing here should be read as a recommendation to trade.

## Key takeaways: the risk-first mindset

- A typical one-lot NIFTY option round trip costs **~₹63 in charges** (₹26.53 to buy, ₹36.08 to sell at ₹100 premium) — know this number before you trade, not after.
- Brokerage is the advertised cost; **STT, exchange charges, SEBI fee, stamp duty, and GST** make up the rest. The broker's headline number is not your cost.
- STT hits the **sale** leg (0.15% of premium); stamp duty hits the **buy** leg (0.003%). Buyers and writers therefore pay different totals for the same premium.
- All charges are computed on **premium turnover, never notional**. There are no DP charges in F&O.
- True breakeven = entry premium ± per-share round-trip cost. A trade that can't clear it is a loss by design.
- Around 9 in 10 individual F&O traders [lose money](/articles/why-do-most-traders-lose-money-in-india/) (SEBI study, ~3 years to FY24). Estimate your costs, [size for the worst case](/articles/position-sizing/), and treat every trade as risk first.

> **Educational disclaimer:** This article is for education only and is not financial advice. Options trading carries a [high risk of loss](/articles/risk-of-ruin-trading/) — never trade with money you can't afford to lose.

## Sources

- [SEBI — *Profitability of Individual Traders in the Equity Derivatives Segment (FY25–FY26)*, August 2026](https://www.sebi.gov.in/reports-and-statistics/research/aug-2026/study-profitability-of-individual-traders-in-the-equity-derivatives-segment-fy25-fy26-_103835.html) — SEBI's study of individual trader profitability and losses in equity derivatives, the source for the trader-loss figures cited in this article.
- [NSE circular NSE/FA/73061 — *Revision in Transaction Charges*, 27 February 2026 (effective 1 March 2026)](https://archives.nseindia.com/content/circulars/FA73061.pdf) — exchange transaction charges and IPFT contribution by segment.
- [Union Budget 2026–27 speech, para 140 (1 February 2026)](https://www.indiabudget.gov.in/doc/budget_speech.pdf) — STT rates on futures (0.05%) and on options premium and exercise (0.15%).

## Frequently Asked Questions

### How much does it cost to trade one NIFTY options lot in India?

Buying and selling one NIFTY option lot at a ₹100 premium (lot size 65) costs roughly **₹63 in total charges** — ₹26.53 on the buy leg and ₹36.08 on the sell leg, about ₹0.96 per share. Your exact number varies with the premium and your broker's plan, so estimate it before every trade.

### Do I pay STT when buying options?

No. STT on options is charged only when you **sell** — 0.15% of the premium, effective 1 April 2026. Stamp duty is the mirror image: 0.003% of premium turnover, charged on the **buy side only**.

### What is STT on options trading in India?

Two rates apply: 0.15% of the premium on the **sale of an option**, and 0.15% of the intrinsic value on an **exercised option**, paid by the purchaser. If the option expires worthless, there is no exercise and no exercise STT.

### Which trading charges are the same at every broker?

Almost everything except brokerage: STT, exchange transaction charges (0.03553% of premium on NSE), the SEBI turnover fee (₹10 per crore), stamp duty, and GST (18% on brokerage + exchange + SEBI charges) are set by the government, exchanges, and regulators. Only the brokerage itself varies — the discount-broker norm is a flat ~₹20 per executed order, while full-service brokers may charge a percentage.

### What happens to charges if I let my option expire?

If the option expires out of the money, it expires worthless — no sale leg, so no sale STT and no brokerage on exit. If it expires in the money and is exercised, STT of 0.15% applies on the intrinsic value, paid by the option holder — for deep in-the-money options this can be meaningful, so factor it in before deciding to hold into expiry.

### Do intraday and positional option trades pay different charges?

The charge structure is identical — same brokerage, same STT, same exchange and regulatory charges. What differs is the holding cost: positional trades may face overnight margin requirements, and any option held into expiry faces the exercise-STT question above.


### How is STT calculated on options in India?

Multiply the premium by 0.15% on the sale leg — one NIFTY lot at a ₹100 premium is ₹6,500 of premium, so the sale STT is ₹9.75. On an exercised option, STT is 0.15% of the intrinsic value, paid by the purchaser. There is no STT when you buy an option, and none if it expires worthless.
