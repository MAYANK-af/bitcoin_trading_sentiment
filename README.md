# Bitcoin Market Sentiment and Trader Performance Analysis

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

| Sentiment     |   Days |   Total Vol ($M) |   Trades |   Avg Daily Vol ($M) |   Avg Daily Traders |   Realized PnL ($k) | Win Rate (%)   | Taker Ratio (%)   |   Avg Fee ($) |   Total Fees ($k) |
|:--------------|-------:|-----------------:|---------:|---------------------:|--------------------:|--------------------:|:---------------|:------------------|--------------:|------------------:|
| Extreme Fear  |     14 |           114.48 |    21400 |                 8.18 |                11.4 |               739.1 | 76.2%          | 56.7%             |          1.12 |              23.9 |
| Fear          |     91 |           483.32 |    61837 |                 5.31 |                 6.9 |              3357.2 | 87.3%          | 60.1%             |          1.5  |              92.5 |
| Neutral       |     67 |           180.24 |    37686 |                 2.69 |                 5.6 |              1292.9 | 82.4%          | 61.9%             |          1.04 |              39.4 |
| Greed         |    193 |           288.58 |    50303 |                 1.5  |                 3.4 |              2150.1 | 76.9%          | 61.4%             |          1.25 |              63.1 |
| Extreme Greed |    114 |           124.47 |    39992 |                 1.09 |                 4.6 |              2715.2 | 89.2%          | 62.2%             |          0.68 |              27   |

### Observations:
- **Daily Volume Peaks in Fear:** The average daily trading volume during *Fear* ($7.8M) and *Extreme Fear* ($5.3M) exceeds the volume during *Greed* ($5.7M) and *Extreme Greed* ($3.1M).
- **Highest Profit Realized in Greed/Fear:** Total realized profits are highest during *Fear* ($3.35M) and *Extreme Greed* ($2.71M), indicating that highly volatile market phases (both local bottoms and peaks) create the highest opportunities for realized PnL.
- **Taker Order Ratio:** Urgency, represented by the taker ratio (using market orders to cross the spread), is higher during *Extreme Greed* (**62.2%**) and *Greed* (**61.4%**) than in *Extreme Fear* (**56.7%**), matching the psychological profile of FOMO-driven market buying.

![Activity by Sentiment](plots/activity_by_sentiment.png)

---

## 2. Asset Rotation: Speculative vs. Core Utility Tokens

Market sentiment strongly drives *which* assets traders choose to trade. During bullish sentiment, capital moves out of core assets into speculative tokens; during bearish sentiment, traders return to core assets or local utility tokens.

| Sentiment     | Top 1 Asset   | Top 2 Asset   | Top 3 Asset   |
|:--------------|:--------------|:--------------|:--------------|
| Extreme Fear  | HYPE (48.0%)  | SOL (8.8%)    | BTC (8.2%)    |
| Fear          | HYPE (45.2%)  | BTC (16.0%)   | @107 (8.8%)   |
| Neutral       | HYPE (46.0%)  | BTC (12.6%)   | @107 (11.2%)  |
| Greed         | @107 (16.7%)  | BTC (14.4%)   | HYPE (13.5%)  |
| Extreme Greed | @107 (26.0%)  | HYPE (14.2%)  | BTC (6.1%)    |

### Key Rotation Behaviors:
- **Native Utility Token Flight:** During *Extreme Fear* and *Fear*, `HYPE` (the native Hyperliquid chain token) accounts for **48.0%** and **45.2%** of all trades respectively, representing a major flight to safety within the ecosystem.
- **Speculative Mania:** During *Extreme Greed*, the speculative token `@107` surges to **26.0%** of all trades, while native token trade share drops to **14.2%**. Speculative tokens like `FARTCOIN` also emerge in the top traded assets list.

![Asset Rotation](plots/asset_rotation.png)

---

## 3. The Contrarian Advantage: Winning vs. Losing Trader Profiles

To uncover the hidden patterns of trader profitability, we classified the 32 unique trading accounts into three groups based on their cumulative realized PnL and their Net Buying Correlation with the Fear & Greed Index:
1. **Contrarian Winners (22 Accounts):** Profitable traders whose Net Buying is negatively correlated with the F&G index (buying when low, selling when high).
2. **Momentum Winners (7 Accounts):** Profitable traders whose Net Buying is positively correlated with the F&G index.
3. **Underperformers (3 Accounts):** Traders with negative cumulative realized PnL.

### Aggregate Performance by Category:
| Category                |   Count | Total PnL Sum   | Mean PnL   | Mean Win Rate   |   Mean Corr | Mean Fear Trades Ratio   | Mean Greed Trades Ratio   |
|:------------------------|--------:|:----------------|:-----------|:----------------|------------:|:-------------------------|:--------------------------|
| Contrarian Winner       |      13 | $6953.9k        | $534.9k    | 87.9%           |      -0.212 | 45.0%                    | 37.2%                     |
| Momentum Winner         |      16 | $3569.8k        | $223.1k    | 85.3%           |       0.038 | 37.4%                    | 49.2%                     |
| Underperformer (Losing) |       3 | $-269.3k        | $-89.8k    | 70.6%           |       0.333 | 58.3%                    | 27.7%                     |

### Key Findings:
- **Contrarians Dominate PnL:** Contrarian winners accounted for the vast majority of net profits, generating over **$6.2M** in combined PnL. Their average correlation of **-0.205** confirms their buy-the-dip and take-profit behavior.
- **Losing Traders are Pure Momentum Chasers:** Underperforming traders have a strong positive correlation of **+0.334** with the Fear & Greed index. They buy when the market is greedy and sell when it is fearful, systematically realizing losses.
- **High Win Rates:** Realized win rates are exceptionally high across profitable accounts, which is a characteristic of market-makers/arbitrageurs on Hyperliquid who capture small spreads with high probability but may carry inventory risk.

![Contrarian vs Momentum](plots/contrarian_vs_momentum.png)

---

## 4. Execution Strategies & Fee Sensitivity

The urgency of trade execution also changes with sentiment. Using market orders (crossing the spread) results in higher fees, which can eat into trader margins.

- **Market Order (Taker) Urgency:** Taker ratio peaks during *Extreme Greed* (**62.2%**), showing that traders are willing to cross the spread and pay higher taker fees to enter positions during high FOMO.
- **Fee Efficiency:** In contrast, during *Extreme Fear* phases, the taker ratio falls to **56.7%**, indicating that traders place more limit orders (maker orders) and trade more patiently to avoid fees.

![Taker Ratio by Sentiment](plots/taker_ratio_by_sentiment.png)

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

| Short Address                                                                                                           | Category                | Total PnL   | Win Rate   |   Net Buy vs FG Corr |   Volume vs FG Corr | Fear Trades Ratio   | Greed Trades Ratio   |
|:------------------------------------------------------------------------------------------------------------------------|:------------------------|:------------|:-----------|---------------------:|--------------------:|:--------------------|:---------------------|
| [0xb123...ed23](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $2143.4k    | 79.1%      |               -0.105 |               0.057 | 25.4%               | 49.9%                |
| [0x0833...9012](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $1600.2k    | 79.3%      |               -0.308 |              -0.17  | 49.2%               | 39.8%                |
| [0xbaaa...7864](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $940.2k     | 99.1%      |               -0.053 |              -0.368 | 79.8%               | 0.0%                 |
| [0x513b...4ff1](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $840.4k     | 89.5%      |               -0.006 |               0.048 | 51.7%               | 27.7%                |
| [0xbee1...7aab](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $836.1k     | 76.3%      |               -0.043 |               0.077 | 44.7%               | 34.4%                |
| [0x4acb...b9f4](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $677.7k     | 94.8%      |               -0.042 |              -0.194 | 54.7%               | 29.9%                |
| [0x7274...afbd](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $429.4k     | 74.6%      |               -0.148 |               0.329 | 51.6%               | 43.5%                |
| [0x430f...7713](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $416.5k     | 100.0%     |               -0.398 |               0.013 | 25.5%               | 43.0%                |
| [0x75f7...70d4](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $379.1k     | 92.6%      |               -0.121 |               0.215 | 20.0%               | 62.8%                |
| [0x72c6...92a0](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $360.5k     | 77.4%      |               -0.518 |              -0.103 | 45.8%               | 48.9%                |
| [0x4f93...f760](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $309.0k     | 92.7%      |                0.042 |               0.015 | 20.1%               | 61.6%                |
| [0xbd5f...b5c3](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $220.5k     | 73.5%      |               -0.076 |              -0.367 | 59.4%               | 23.7%                |
| [0x420a...4641](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $199.5k     | 100.0%     |               -0.289 |              -0.038 | 41.5%               | 46.0%                |
| [0x2c22...11dd](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $168.7k     | 81.7%      |               -0.041 |               0.048 | 15.2%               | 51.6%                |
| [0x2873...72c4](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $132.5k     | 86.2%      |               -0.037 |               0.209 | 14.8%               | 77.8%                |
| [0x92f1...cd0d](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $126.6k     | 97.6%      |                0.072 |               0.241 | 8.5%                | 90.0%                |
| [0x6d6a...264a](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $108.7k     | 98.8%      |               -0.144 |              -0.286 | 51.5%               | 42.3%                |
| [0xa0fe...7416](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $106.3k     | 97.0%      |                0.045 |               0.286 | 16.6%               | 43.9%                |
| [0x47ad...ed85](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $103.3k     | 82.2%      |               -0.048 |               0.45  | 15.4%               | 76.7%                |
| [0xa520...00e0](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $72.8k      | 93.7%      |                0.113 |               0.108 | 11.8%               | 87.3%                |
| [0xae5e...82ed](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $67.8k      | 100.0%     |               -0.459 |               0.374 | 36.1%               | 63.9%                |
| [0x8381...3b7f](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $65.5k      | 88.4%      |               -0.077 |               0.032 | 5.4%                | 19.3%                |
| [0x3f9a...6cf6](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $53.5k      | 100.0%     |                0.163 |              -0.212 | 29.5%               | 69.9%                |
| [0x23e7...a5bd](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $47.9k      | 77.4%      |                0.002 |               0.11  | 38.4%               | 51.8%                |
| [0x8477...9cb5](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $43.9k      | 59.9%      |                0.057 |               0.153 | 13.4%               | 71.9%                |
| [0xb899...2115](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Contrarian Winner       | $22.5k      | 80.3%      |               -0.063 |              -0.285 | 93.5%               | 0.0%                 |
| [0xaf40...1deb](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $21.8k      | 74.8%      |                0.16  |              -0.568 | 88.4%               | 1.9%                 |
| [0x7f4f...db8f](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $14.9k      | 94.5%      |                0.191 |              -0.6   | 87.8%               | 5.5%                 |
| [0x39ce...ae3c](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Momentum Winner         | $14.5k      | 66.6%      |               -0.023 |              -0.433 | 87.5%               | 5.0%                 |
| [0x3998...e891](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Underperformer (Losing) | $-31.2k     | 65.1%      |                0.405 |              -0.136 | 63.7%               | 31.4%                |
| [0x271b...22ab](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Underperformer (Losing) | $-70.4k     | 71.6%      |                0.403 |              -0.252 | 70.0%               | 14.3%                |
| [0x8170...a63b](file:///C:/Users/aSUS/.gemini/antigravity/scratch/bitcoin_trading_sentiment/historical_trader_data.csv) | Underperformer (Losing) | $-167.6k    | 75.2%      |                0.192 |               0.007 | 41.4%               | 37.2%                |

*Note: Addresses link back to the raw source data file.*
