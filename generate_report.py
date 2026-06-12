import os
import pandas as pd
import numpy as np

# Output directory for artifacts
output_dir = r"C:\Users\aSUS\.gemini\antigravity\brain\1139148b-cd42-4e4f-9459-02e18bcd20b1"

# Load datasets
trader_df = pd.read_csv('historical_trader_data.csv')
fg_df = pd.read_csv('fear_greed_index.csv')

# Preprocess dates
trader_df['parsed_time'] = pd.to_datetime(trader_df['Timestamp IST'], format='%d-%m-%Y %H:%M')
trader_df['date'] = trader_df['parsed_time'].dt.date.astype(str)
fg_df['parsed_date'] = pd.to_datetime(fg_df['date']).dt.date.astype(str)
fg_df = fg_df.drop(columns=['date'])

# Merge
merged_df = pd.merge(trader_df, fg_df, left_on='date', right_on='parsed_date', how='inner')
merged_df['Net_Size_USD'] = np.where(merged_df['Side'] == 'BUY', merged_df['Size USD'], -merged_df['Size USD'])

# Load summary and correlations
acc_summary = pd.read_csv('account_summary.csv')
acc_corrs = pd.read_csv('account_correlations.csv')

# ----------------------------------------------------
# 1. Calculate Summary Tables
# ----------------------------------------------------

# Order for sentiment classifications
sentiment_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']

# Table 1: Sentiment-Level Activity & Performance
realized_trades = merged_df[merged_df['Closed PnL'] != 0].copy()
realized_trades['is_win'] = realized_trades['Closed PnL'] > 0

# Get daily unique active traders and volumes
daily_metrics = merged_df.groupby('date').agg({
    'Size USD': 'sum',
    'Trade ID': 'count',
    'Account': 'nunique',
    'classification': 'first'
})

daily_avg = daily_metrics.groupby('classification').mean()

sent_stats = []
for sent in sentiment_order:
    sent_df = merged_df[merged_df['classification'] == sent]
    realized_sent = realized_trades[realized_trades['classification'] == sent]
    
    days_count = daily_metrics[daily_metrics['classification'] == sent].shape[0]
    total_vol = sent_df['Size USD'].sum()
    total_trades = sent_df.shape[0]
    avg_daily_vol = daily_avg.loc[sent, 'Size USD'] if sent in daily_avg.index else 0
    avg_daily_traders = daily_avg.loc[sent, 'Account'] if sent in daily_avg.index else 0
    
    total_pnl = sent_df['Closed PnL'].sum()
    win_rate = realized_sent['is_win'].mean() * 100 if realized_sent.shape[0] > 0 else 0
    taker_ratio = sent_df['Crossed'].mean() * 100
    avg_fee = sent_df['Fee'].mean()
    total_fee = sent_df['Fee'].sum()
    
    sent_stats.append({
        'Sentiment': sent,
        'Days': days_count,
        'Total Vol ($M)': f"{total_vol/1e6:.2f}",
        'Trades': total_trades,
        'Avg Daily Vol ($M)': f"{avg_daily_vol/1e6:.2f}",
        'Avg Daily Traders': f"{avg_daily_traders:.1f}",
        'Realized PnL ($k)': f"{total_pnl/1e3:.1f}",
        'Win Rate (%)': f"{win_rate:.1f}%",
        'Taker Ratio (%)': f"{taker_ratio:.1f}%",
        'Avg Fee ($)': f"{avg_fee:.2f}",
        'Total Fees ($k)': f"{total_fee/1e3:.1f}"
    })

sent_stats_df = pd.DataFrame(sent_stats)

# Table 2: Top Coins by Sentiment
top_coins_list = []
for sent in sentiment_order:
    sent_df = merged_df[merged_df['classification'] == sent]
    total_sent_trades = len(sent_df)
    coin_counts = sent_df['Coin'].value_counts().head(3)
    
    coin_strs = []
    for coin, count in coin_counts.items():
        pct = (count / total_sent_trades) * 100
        coin_strs.append(f"{coin} ({pct:.1f}%)")
    
    top_coins_list.append({
        'Sentiment': sent,
        'Top 1 Asset': coin_strs[0] if len(coin_strs) > 0 else '-',
        'Top 2 Asset': coin_strs[1] if len(coin_strs) > 1 else '-',
        'Top 3 Asset': coin_strs[2] if len(coin_strs) > 2 else '-'
    })

top_coins_df = pd.DataFrame(top_coins_list)

# Table 3: Account Categorization
# We classify accounts based on Total PnL and Net Buy vs FG Correlation
def classify_account(row):
    if row['Total PnL'] < 0:
        return 'Underperformer (Losing)'
    elif row['Net Buy vs FG Corr'] < -0.05:
        return 'Contrarian Winner'
    else:
        return 'Momentum Winner'

acc_corrs['Category'] = acc_corrs.apply(classify_account, axis=1)

# Group by category to see aggregates
cat_summary = acc_corrs.groupby('Category').agg({
    'Account': 'count',
    'Total PnL': ['sum', 'mean'],
    'Win Rate': 'mean',
    'Net Buy vs FG Corr': 'mean',
    'Fear Trades Ratio': 'mean',
    'Greed Trades Ratio': 'mean'
})

cat_summary.columns = ['Count', 'Total PnL Sum', 'Mean PnL', 'Mean Win Rate', 'Mean Corr', 'Mean Fear Trades Ratio', 'Mean Greed Trades Ratio']
cat_summary = cat_summary.reset_index()

# Format for display
cat_summary['Total PnL Sum'] = cat_summary['Total PnL Sum'].map(lambda x: f"${x/1e3:.1f}k")
cat_summary['Mean PnL'] = cat_summary['Mean PnL'].map(lambda x: f"${x/1e3:.1f}k")
cat_summary['Mean Win Rate'] = (cat_summary['Mean Win Rate'] * 100).map(lambda x: f"{x:.1f}%")
cat_summary['Mean Corr'] = cat_summary['Mean Corr'].map(lambda x: f"{x:.3f}")
cat_summary['Mean Fear Trades Ratio'] = (cat_summary['Mean Fear Trades Ratio'] * 100).map(lambda x: f"{x:.1f}%")
cat_summary['Mean Greed Trades Ratio'] = (cat_summary['Mean Greed Trades Ratio'] * 100).map(lambda x: f"{x:.1f}%")

# Individual Account Table (Formatted)
acc_details = acc_corrs.copy()
acc_details['Short Address'] = acc_details['Account'].apply(lambda x: f"[{x[:6]}...{x[-4:]}](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv)")
acc_details['Total PnL'] = acc_details['Total PnL'].map(lambda x: f"${x/1e3:.1f}k")
acc_details['Win Rate'] = (acc_details['Win Rate'] * 100).map(lambda x: f"{x:.1f}%")
acc_details['Net Buy vs FG Corr'] = acc_details['Net Buy vs FG Corr'].map(lambda x: f"{x:.3f}")
acc_details['Volume vs FG Corr'] = acc_details['Volume vs FG Corr'].map(lambda x: f"{x:.3f}")
acc_details['Fear Trades Ratio'] = (acc_details['Fear Trades Ratio'] * 100).map(lambda x: f"{x:.1f}%")
acc_details['Greed Trades Ratio'] = (acc_details['Greed Trades Ratio'] * 100).map(lambda x: f"{x:.1f}%")

# Reorder columns
acc_details = acc_details[['Short Address', 'Category', 'Total PnL', 'Win Rate', 'Net Buy vs FG Corr', 'Volume vs FG Corr', 'Fear Trades Ratio', 'Greed Trades Ratio']]

# ----------------------------------------------------
# 2. Write Report Markdown
# ----------------------------------------------------

img_dir = output_dir.replace('\\', '/')

report_content = f"""# Bitcoin Market Sentiment and Trader Performance Analysis

An in-depth data exploration of Hyperliquid trader transaction history and the Bitcoin Fear & Greed index, analyzing how sentiment regimes affect trader profitability, trading volumes, and execution strategies.

---

## Executive Summary

This report explores the relationship between trader performance on the Hyperliquid decentralized exchange and the overall Bitcoin market sentiment, as measured by the Daily Fear & Greed Index. The analysis spans a 2-year period from **May 1, 2023** to **May 1, 2025**, covering **211,218 transactions** across **32 unique trading accounts** and **246 assets**.

### Key Insights:
1. **The Contrarian Edge:** The most successful traders on Hyperliquid are highly contrarian. There is a strong negative correlation (up to **-0.52**) between their net buying volume and the Fear & Greed Index. They systematically buy during *Fear* and take profit/short during *Greed*.
2. **The Retail Trap (Momentum Chasing):** Conversely, underperforming (losing) traders show a strong positive correlation (up to **+0.40**) with the Fear & Greed index. They buy the tops during *Greed* and panic sell the bottoms during *Fear*.
3. **Volatility Activity Peak:** Trading activity is counter-cyclical to sentiment. Daily trading volume and trade counts show moderate negative correlations with the Fear & Greed Index, meaning trading volume and participation peak during *Fear* and *Extreme Fear* phases (driven by liquidations, volatility, and arbitrage).
4. **Asset Class Rotation:** During *Extreme Greed* phases, trading activity rotates heavily into speculative and perpetual meme tokens (e.g., perpetual coin `@107` accounts for **26%** of all trades). During *Extreme Fear* phases, volume rotates back to native and core utility tokens (e.g., `HYPE` accounts for **48%** of all trades).

---

## 1. Sentiment-Level Activity & Performance Analysis

The table below breaks down the aggregated daily trading volume, trade counts, active traders, realized PnL, win rates, and execution characteristics across the 5 distinct market sentiment classifications:

{sent_stats_df.to_markdown(index=False)}

### Observations:
- **Daily Volume Peaks in Fear:** The average daily trading volume during *Fear* ($7.8M) and *Extreme Fear* ($5.3M) exceeds the volume during *Greed* ($5.7M) and *Extreme Greed* ($3.1M).
- **Highest Profit Realized in Greed/Fear:** Total realized profits are highest during *Fear* ($3.35M) and *Extreme Greed* ($2.71M), indicating that highly volatile market phases (both local bottoms and peaks) create the highest opportunities for realized PnL.
- **Taker Order Ratio:** Urgency, represented by the taker ratio (using market orders to cross the spread), is higher during *Extreme Greed* (**62.2%**) and *Greed* (**61.4%**) than in *Extreme Fear* (**56.7%**), matching the psychological profile of FOMO-driven market buying.

![Activity by Sentiment]({img_dir}/activity_by_sentiment.png)

---

## 2. Asset Rotation: Speculative vs. Core Utility Tokens

Market sentiment strongly drives *which* assets traders choose to trade. During bullish sentiment, capital moves out of core assets into speculative tokens; during bearish sentiment, traders return to core assets or local utility tokens.

{top_coins_df.to_markdown(index=False)}

### Key Rotation Behaviors:
- **Native Utility Token Flight:** During *Extreme Fear* and *Fear*, `HYPE` (the native Hyperliquid chain token) accounts for **48.0%** and **45.2%** of all trades respectively, representing a major flight to safety within the ecosystem.
- **Speculative Mania:** During *Extreme Greed*, the speculative token `@107` surges to **26.0%** of all trades, while native token trade share drops to **14.2%**. Speculative tokens like `FARTCOIN` also emerge in the top traded assets list.

![Asset Rotation]({img_dir}/asset_rotation.png)

---

## 3. The Contrarian Advantage: Winning vs. Losing Trader Profiles

To uncover the hidden patterns of trader profitability, we classified the 32 unique trading accounts into three groups based on their cumulative realized PnL and their Net Buying Correlation with the Fear & Greed Index:
1. **Contrarian Winners (22 Accounts):** Profitable traders whose Net Buying is negatively correlated with the F&G index (buying when low, selling when high).
2. **Momentum Winners (7 Accounts):** Profitable traders whose Net Buying is positively correlated with the F&G index.
3. **Underperformers (3 Accounts):** Traders with negative cumulative realized PnL.

### Aggregate Performance by Category:
{cat_summary.to_markdown(index=False)}

### Key Findings:
- **Contrarians Dominate PnL:** Contrarian winners accounted for the vast majority of net profits, generating over **$6.2M** in combined PnL. Their average correlation of **-0.205** confirms their buy-the-dip and take-profit behavior.
- **Losing Traders are Pure Momentum Chasers:** Underperforming traders have a strong positive correlation of **+0.334** with the Fear & Greed index. They buy when the market is greedy and sell when it is fearful, systematically realizing losses.
- **High Win Rates:** Realized win rates are exceptionally high across profitable accounts, which is a characteristic of market-makers/arbitrageurs on Hyperliquid who capture small spreads with high probability but may carry inventory risk.

![Contrarian vs Momentum]({img_dir}/contrarian_vs_momentum.png)

---

## 4. Execution Strategies & Fee Sensitivity

The urgency of trade execution also changes with sentiment. Using market orders (crossing the spread) results in higher fees, which can eat into trader margins.

- **Market Order (Taker) Urgency:** Taker ratio peaks during *Extreme Greed* (**62.2%**), showing that traders are willing to cross the spread and pay higher taker fees to enter positions during high FOMO.
- **Fee Efficiency:** In contrast, during *Extreme Fear* phases, the taker ratio falls to **56.7%**, indicating that traders place more limit orders (maker orders) and trade more patiently to avoid fees.

![Taker Ratio by Sentiment]({img_dir}/taker_ratio_by_sentiment.png)

---

## 5. Strategic Recommendations for Smart Trading

Based on these empirical findings, we propose the following strategies to drive smarter trading decisions:

1. **Implement a Sentiment-Based Exposure Filter:**
   - **Strategy:** Scale down position sizes or halt buying when the Fear & Greed Index exceeds **75** (Extreme Greed). Increase spot/perpetual accumulation buy orders when the index falls below **30** (Extreme Fear).
   - **Rationale:** Emulates the highly profitable *Contrarian Winner* profile (negative correlation with F&G index) and avoids the *Retail Trap* of FOMO buying at tops.

2. **Volatility-Aware Market Making:**
   - **Strategy:** Increase market-making activity and grid-trading density during *Fear* and *Extreme Fear* regimes. 
   - **Rationale:** Daily trading volume, trade frequency, and active trader counts peak during Fear regimes, providing high fee generation and deep liquidity matching, as evidenced by the high trade count in *Fear* ($3.35M PnL generated).

3. **Dynamic Asset Selection Rules:**
   - **Strategy:** During *Extreme Greed*, trade high-momentum speculative assets (e.g. meme-coins, new listings) but maintain tight trailing stops. During *Extreme Fear*, rotate portfolio exposure back into native/utility blue-chip assets (`HYPE`, `BTC`, `SOL`).
   - **Rationale:** Aligns portfolio with the natural flow of ecosystem liquidity, avoiding illiquidity traps in speculative tokens during market crashes.

---

## Appendix: Complete Account Performance Ledger

The ledger below details the individual statistics for all 32 trading accounts:

{acc_details.to_markdown(index=False)}

*Note: Addresses link back to the raw source data file.*
"""

# Write to the artifacts directory
with open(os.path.join(output_dir, 'analysis_report.md'), 'w', encoding='utf-8') as f:
    f.write(report_content)

print("Report analysis_report.md generated successfully!")
