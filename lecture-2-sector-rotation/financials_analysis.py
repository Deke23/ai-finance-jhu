"""
Sector Rotation Homework — Financials (JPM, BAC, GS, MS, WFC)

This script reproduces the Big-Tech lecture workflow on the US banking sector.
Run locally with `pip install yfinance pandas matplotlib seaborn`.
"""
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

TICKERS = ['JPM', 'BAC', 'GS', 'MS', 'WFC']

# ----- 1. Download 5-year daily prices -----
end = datetime.today()
start = end - timedelta(days=5 * 365)
prices = yf.download(TICKERS, start=start, end=end,
                     auto_adjust=True, progress=False)['Close'][TICKERS].dropna()

# ----- 2. Normalized price chart -----
norm = prices / prices.iloc[0] * 100
ax = norm.plot(figsize=(11, 6), linewidth=1.6,
               title="Financials — 5-Yr Normalized Price (Base=100)")
ax.set_ylabel("Normalized Price"); ax.grid(alpha=0.3); plt.tight_layout()
plt.savefig("financials_price.png", dpi=120); plt.close()

# ----- 3. Correlation of daily returns -----
ret = prices.pct_change().dropna()
corr = ret.corr()
plt.figure(figsize=(6.5, 5.5))
sns.heatmap(corr, annot=True, fmt=".3f", cmap="coolwarm",
            vmin=0.3, vmax=1.0, square=True, linewidths=0.5)
plt.title("Financials — Daily-Return Correlation (5Y)")
plt.tight_layout()
plt.savefig("financials_corr.png", dpi=120); plt.close()

# ----- 4. P/E & PEG table (via yfinance .info) -----
rows = []
for t in TICKERS:
    i = yf.Ticker(t).info
    rows.append({
        'Ticker':   t,
        'Price':    i.get('currentPrice'),
        'FwdEPS':   i.get('forwardEps'),
        'TrailPE':  i.get('trailingPE'),
        'FwdPE':    i.get('forwardPE'),
        'PEG':      i.get('trailingPegRatio') or i.get('pegRatio'),
        'Beta':     i.get('beta'),
        'DivYield': i.get('dividendYield'),
    })
ratios = pd.DataFrame(rows).set_index('Ticker').round(3)
print(ratios)
ratios.to_csv("financials_ratios.csv")

# ----- 5. Summary stats -----
ann_ret = (prices.iloc[-1] / prices.iloc[0]) ** (1/5) - 1
ann_vol = ret.std() * np.sqrt(252)
summary = pd.DataFrame({'AnnReturn': ann_ret, 'AnnVol': ann_vol,
                        'Sharpe(rf=0)': ann_ret / ann_vol}).round(3)
print(summary)
summary.to_csv("financials_summary.csv")
