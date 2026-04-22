# Sector Rotation Homework — Financials

**Course:** AI Finance · Lecture 2 · *AI Eyes on Financial Data*
**Author:** Dekene Da Agoons
**Sector selected:** **Financials** (JPM, BAC, GS, MS, WFC)
**Date:** April 22, 2026
**Data sources:** Yahoo Finance (`yfinance`) + StockAnalysis.com (live, Apr 2026)

---

## 1. Five-Year Price Analysis

Downloaded 5-year daily prices via `yfinance` for the five largest US banks by market cap: JPMorgan Chase (JPM), Bank of America (BAC), Goldman Sachs (GS), Morgan Stanley (MS), and Wells Fargo (WFC).

![Normalized Price Chart](financials_price.png)

![Correlation Heatmap](financials_corr.png)

**Observations on the correlation matrix:**
- All five banks are **highly correlated** (0.63 – 0.83 on daily returns) — they share the same macro drivers: the Fed funds rate, the yield curve, credit spreads, and capital markets activity.
- The two **money-center commercial banks** (JPM ↔ BAC ↔ WFC) cluster tightest (0.78 – 0.83). They live and die on net interest income.
- The two **capital-markets-heavy banks** (GS ↔ MS) also cluster tightly (0.78). Their revenue depends more on trading, M&A, and wealth management.
- Implication for portfolio construction: these five tickers offer **weak diversification within the sector**. You get one bet on the US financial cycle, not five.

## 2. Valuation Table (live, Apr 2026)

| Ticker | Price | Trail EPS | Trail P/E | Fwd P/E | **PEG** | Implied g (%) | Earnings Yld (%) | Exp. Return (%) | Div Yld (%) | Beta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JPM | $303.25 | $20.02 | 15.15 | 14.09 | 1.65 | 9.2 | 7.10 | 16.30 | 1.98 | 1.05 |
| **BAC** | $46.72 | $3.81 | 12.26 | **10.78** | **0.84** | **14.6** | **9.27** | **23.87** | **2.40** | 1.26 |
| GS | $929.00 | $51.95 | 17.88 | 15.18 | 1.26 | 14.2 | 6.59 | 20.79 | 1.75 | 1.25 |
| MS | $189.31 | $11.04 | 17.15 | 14.60 | 1.57 | 10.9 | 6.85 | 17.75 | 1.80 | 1.21 |
| WFC | $88.56 | $6.07 | 14.42 | 13.60 | 0.93 | 15.5 | 7.35 | 22.85 | 1.97 | 1.11 |

*Implied g* = Trailing P/E ÷ PEG. *Expected Return* = (E₁/P₀) + g (Gordon constant-growth model).

**Cross-check between ChatGPT and Claude:** both models reproduced the same formulas (P/E = P₀ ÷ EPS; PEG = P/E ÷ g%) and the same rank ordering (BAC < WFC < GS < MS < JPM on PEG). Minor numeric differences came from which "growth rate" each model defaulted to — trailing EPS growth vs analyst 5-yr forward growth. I used the PEG already published on StockAnalysis.com to avoid that ambiguity.

## 3. Buy Recommendation — **BAC (Bank of America)**

**Paragraph 1 — Why BAC on the numbers.** BAC is the only name in the group that simultaneously clears the three screens Peter Lynch would run: PEG below 1 (0.84), single-digit forward P/E (10.78×), and a dividend yield above 2% (2.40%). Its expected return under the Gordon model — 9.3% earnings yield + ~14.6% implied growth — is the highest of the five at roughly 24%. Equally important, BAC has **not yet re-rated** the way MS (+38% in 52 weeks) or WFC (+35%) have; its stock is up only 17%, which means the valuation case hasn't been arbitraged away. At a current price of ~$47 against a consensus 12-month target of $57.58, the analyst-implied upside is +23%, consistent with the DDM output. Trailing ROE of 10.2% is the lowest of the five, but that's also the mean-reversion opportunity: BAC's profitability was dragged down in 2022–2023 by the AFS-securities mark-to-market drag from the Fed hiking cycle; as those low-coupon securities roll off, NII should compound structurally higher.

**Paragraph 2 — What the model misses.** The single biggest risk the Gordon model ignores is **regime change**. PEG of 0.84 assumes today's growth rate persists; if the Fed cuts aggressively in 2026–2027, NII compresses, and BAC's own sensitivity (beta 1.26, highest in the group) amplifies the downside. Second, the model assumes constant discount rate `r`; a credit cycle turn — Jamie Dimon's "complex set of risks" warning, plus the $50B JPM private-credit exposure flagged this quarter — would spike `r` for the entire sector. Third, PEG treats growth as a point estimate; for banks, earnings are **cyclical**, not secular, so a low PEG in a late-cycle year can look cheap and then evaporate when provisions normalize. Mitigants: BAC's CET1 ratio and Basel III endgame capital position are solid, its deposit franchise is the second-largest in the US, and its consumer-bank scale gives it operating leverage few peers can match. Net: valuation + under-ownership + cyclical optionality tilt the risk-reward toward BAC.

## 4. Patterns vs. Big Tech

| Dimension | Financials (this homework) | Big Tech (lecture) |
|---|---|---|
| PEG range | 0.84 – 1.65 | 0.69 – 2.57 |
| Median forward P/E | ~14× | ~26× |
| Implied growth | 9% – 16% | 10% – 35% |
| Dividend yield | 1.75% – 2.40% | 0% – 0.5% (AAPL, MSFT) |
| Intra-sector correlation | **0.63 – 0.83** (high) | ~0.35 – 0.65 (moderate) |
| Beta to SPY | 1.05 – 1.26 | ~0.9 – 1.8 (NVDA outlier) |
| Dominant driver | Macro: rates + credit cycle | Micro: product + TAM expansion |

**Takeaways:**
- **Banks trade at roughly half the P/E of Big Tech** because the market prices growth, not earnings. A 10× P/E on a cyclical business is not obviously cheap if next-cycle EPS is 30% lower.
- **Bank correlations are much tighter** than Big Tech correlations. You cannot diversify rate risk by holding five banks; you can partly diversify AI cycle risk by holding AAPL + AMZN + NVDA because their growth drivers aren't identical.
- **Dividends reverse the picture.** If you add the 2%+ yield to the expected return, banks look competitive with Big Tech on total return even before any multiple expansion.
- **NVDA's PEG of 0.69 and BAC's PEG of 0.84 mean very different things.** NVDA is cheap *relative to* a 35% growth rate — one hiccup and the multiple collapses. BAC is cheap in *absolute* terms — a 10× P/E with steady 14% EPS growth leaves more margin for error.
- **Event-study relevance:** the lecture's FFJR (1969) framework applies differently here. Bank prices move on **macro announcements** (FOMC, CPI, PPI) more than on firm-specific events, whereas Big Tech names move hardest on earnings and product launches. Any event-study on banks needs to control for macro surprises on the event day.

## 5. Reproducing the Analysis Locally

```bash
pip install yfinance pandas matplotlib seaborn
python financials_analysis.py
```

The script downloads real 5-year daily prices, plots them, computes the return-correlation heatmap, and pulls live P/E + PEG for the five tickers via `yfinance.Ticker().info`. Output files: `financials_price.png`, `financials_corr.png`, `financials_ratios.csv`, `financials_summary.csv`.

---
*Generated with Claude — cross-checked against StockAnalysis.com and ChatGPT. All figures are live as of April 2026 and should be re-verified at submission time.*
