import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for premium look
sns.set_theme(style="darkgrid")
plt.rcParams.update({
    'font.size': 12,
    'axes.labelsize': 13,
    'axes.titlesize': 14,
    'xtick.labelsize': 11,
    'ytick.labelsize': 11,
    'figure.titlesize': 16,
    'figure.facecolor': '#111216',
    'axes.facecolor': '#1A1C23',
    'text.color': '#E1E4EA',
    'axes.labelcolor': '#E1E4EA',
    'xtick.color': '#A0A5B5',
    'ytick.color': '#A0A5B5',
    'grid.color': '#282C37',
    'legend.facecolor': '#1A1C23',
    'legend.edgecolor': '#282C37'
})

# Artifacts output directory
output_dir = r"C:\Users\aSUS\.gemini\antigravity\brain\1139148b-cd42-4e4f-9459-02e18bcd20b1"
os.makedirs(output_dir, exist_ok=True)

# Order for sentiment classifications
sentiment_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
sentiment_palette = {
    'Extreme Fear': '#FF4D4D',
    'Fear': '#FF9999',
    'Neutral': '#A0A5B5',
    'Greed': '#99FF99',
    'Extreme Greed': '#00CC44'
}

# Load data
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

# ----------------------------------------------------
# 1. Contrarian vs Momentum Scatter Plot
# ----------------------------------------------------
print("Generating contrarian_vs_momentum.png...")
corr_df = pd.read_csv('account_correlations.csv')

fig, ax = plt.subplots(figsize=(10, 7), facecolor='#111216')
ax.set_facecolor('#1A1C23')

# Color points by PnL (green for positive, red for negative)
colors = np.where(corr_df['Total PnL'] >= 0, '#00CC44', '#FF4D4D')
sizes = np.clip(np.abs(corr_df['Total PnL']) / 5000, 100, 1000)

scatter = ax.scatter(
    corr_df['Net Buy vs FG Corr'], 
    corr_df['Total PnL'] / 1000, # In thousands of USD
    c=colors, 
    s=sizes, 
    alpha=0.85, 
    edgecolors='#282C37', 
    linewidths=1.5
)

# Quadrant boundaries
ax.axhline(0, color='#A0A5B5', linestyle='--', alpha=0.5, linewidth=1)
ax.axvline(0, color='#A0A5B5', linestyle='--', alpha=0.5, linewidth=1)

# Annotate quadrants
ax.text(-0.55, 1800, 'CONTRARIAN WINNERS\n(Buy Fear, Sell Greed)', color='#00CC44', fontsize=10, fontweight='bold', alpha=0.7)
ax.text(0.1, 1800, 'MOMENTUM WINNERS\n(Buy Greed, Sell Fear)', color='#99FF99', fontsize=10, fontweight='bold', alpha=0.7)
ax.text(0.1, -120, 'MOMENTUM LOSERS\n(Chasing Tops)', color='#FF4D4D', fontsize=10, fontweight='bold', alpha=0.7)

# Annotate specific top accounts
top_accs = corr_df.head(3)
losing_accs = corr_df.tail(3)

for idx, row in pd.concat([top_accs, losing_accs]).iterrows():
    label = row['Account'][:6] + '...' + row['Account'][-4:]
    pnl_val = row['Total PnL'] / 1000
    ax.annotate(
        f"{label}\n(${pnl_val:.1f}k)",
        (row['Net Buy vs FG Corr'], pnl_val),
        textcoords="offset points",
        xytext=(0, 10 if pnl_val >= 0 else -20),
        ha='center',
        fontsize=9,
        color='#E1E4EA',
        arrowprops=dict(arrowstyle="->", color='#A0A5B5', lw=0.5)
    )

ax.set_title("The Contrarian Advantage: Trader Performance vs Sentiment Correlation", pad=15)
ax.set_xlabel("Net Buy vs Fear & Greed Index Correlation\n(Negative = Contrarian | Positive = Momentum)", labelpad=10)
ax.set_ylabel("Total Realized PnL ($ Thousands)", labelpad=10)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'contrarian_vs_momentum.png'), dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()

# ----------------------------------------------------
# 2. Activity by Sentiment (Daily Aggregates)
# ----------------------------------------------------
print("Generating activity_by_sentiment.png...")
daily_df = merged_df.groupby('date').agg({
    'Size USD': 'sum',
    'Trade ID': 'count',
    'Account': 'nunique',
    'classification': 'first'
}).rename(columns={
    'Size USD': 'daily_volume',
    'Trade ID': 'trade_count',
    'Account': 'active_traders'
})

# Calculate averages per sentiment classification
sent_activity = daily_df.groupby('classification').mean().reindex(sentiment_order)

fig, axes = plt.subplots(1, 3, figsize=(18, 6), facecolor='#111216')

# Plot 1: Daily Volume
sns.barplot(
    x=sent_activity.index, 
    y=sent_activity['daily_volume'] / 1e6, # In Millions
    ax=axes[0], 
    palette=sentiment_palette,
    hue=sent_activity.index,
    legend=False
)
axes[0].set_title("Average Daily Volume ($ Millions)", pad=10)
axes[0].set_ylabel("Volume ($M)")
axes[0].set_xlabel("")
axes[0].tick_params(axis='x', rotation=30)

# Plot 2: Daily Trade Count
sns.barplot(
    x=sent_activity.index, 
    y=sent_activity['trade_count'], 
    ax=axes[1], 
    palette=sentiment_palette,
    hue=sent_activity.index,
    legend=False
)
axes[1].set_title("Average Daily Trade Count", pad=10)
axes[1].set_ylabel("Number of Trades")
axes[1].set_xlabel("")
axes[1].tick_params(axis='x', rotation=30)

# Plot 3: Active Traders
sns.barplot(
    x=sent_activity.index, 
    y=sent_activity['active_traders'], 
    ax=axes[2], 
    palette=sentiment_palette,
    hue=sent_activity.index,
    legend=False
)
axes[2].set_title("Average Daily Active Traders", pad=10)
axes[2].set_ylabel("Unique Accounts Active")
axes[2].set_xlabel("")
axes[2].tick_params(axis='x', rotation=30)

plt.suptitle("Trading Activity Peaks During Market Fear & Volatility", y=0.98)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'activity_by_sentiment.png'), dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()

# ----------------------------------------------------
# 3. Asset Rotation by Sentiment
# ----------------------------------------------------
print("Generating asset_rotation.png...")
# Identify top coins
top_coins = ['HYPE', '@107', 'BTC', 'ETH', 'SOL']
merged_df['Coin_Group'] = np.where(merged_df['Coin'].isin(top_coins), merged_df['Coin'], 'Others')

# Group by sentiment and coin group
rotation_data = pd.crosstab(merged_df['classification'], merged_df['Coin_Group'], normalize='index')
rotation_data = rotation_data.reindex(sentiment_order)

# Reorder columns for stacked bar
coin_cols = ['HYPE', '@107', 'BTC', 'ETH', 'SOL', 'Others']
rotation_data = rotation_data[coin_cols]

fig, ax = plt.subplots(figsize=(10, 6), facecolor='#111216')
ax.set_facecolor('#1A1C23')

rotation_data.plot(
    kind='bar', 
    stacked=True, 
    ax=ax, 
    color=['#8E44AD', '#E67E22', '#F1C40F', '#3498DB', '#2ECC71', '#7F8C8D'],
    edgecolor='#1A1C23',
    width=0.6
)

ax.set_title("Asset Rotation: Speculative vs Core Assets by Sentiment", pad=15)
ax.set_ylabel("Proportion of Total Trades", labelpad=10)
ax.set_xlabel("Sentiment Classification", labelpad=10)
ax.legend(title="Asset / Token", bbox_to_anchor=(1.02, 1), loc='upper left')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'asset_rotation.png'), dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()

# ----------------------------------------------------
# 4. Win Rates by Sentiment
# ----------------------------------------------------
print("Generating win_rates_by_sentiment.png...")
realized_trades = merged_df[merged_df['Closed PnL'] != 0].copy()
realized_trades['is_win'] = realized_trades['Closed PnL'] > 0
win_rate_sent = realized_trades.groupby('classification')['is_win'].mean().reindex(sentiment_order) * 100

fig, ax = plt.subplots(figsize=(8, 5), facecolor='#111216')
ax.set_facecolor('#1A1C23')

sns.barplot(
    x=win_rate_sent.index, 
    y=win_rate_sent.values, 
    ax=ax, 
    palette=sentiment_palette,
    hue=win_rate_sent.index,
    legend=False
)

# Annotate bars
for i, v in enumerate(win_rate_sent.values):
    ax.text(i, v + 1, f"{v:.1f}%", ha='center', fontweight='bold', color='#E1E4EA')

ax.set_title("Realized Trade Win Rate by Sentiment Classification", pad=15)
ax.set_ylabel("Win Rate (%)", labelpad=10)
ax.set_xlabel("Sentiment Classification", labelpad=10)
ax.set_ylim(0, 100)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'win_rates_by_sentiment.png'), dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()

# ----------------------------------------------------
# 5. Taker Ratio by Sentiment
# ----------------------------------------------------
print("Generating taker_ratio_by_sentiment.png...")
taker_by_sent = merged_df.groupby('classification')['Crossed'].mean().reindex(sentiment_order) * 100

fig, ax = plt.subplots(figsize=(8, 5), facecolor='#111216')
ax.set_facecolor('#1A1C23')

sns.barplot(
    x=taker_by_sent.index, 
    y=taker_by_sent.values, 
    ax=ax, 
    palette=sentiment_palette,
    hue=taker_by_sent.index,
    legend=False
)

# Annotate bars
for i, v in enumerate(taker_by_sent.values):
    ax.text(i, v + 1, f"{v:.1f}%", ha='center', fontweight='bold', color='#E1E4EA')

ax.set_title("Taker Order (Market Order) Ratio by Sentiment", pad=15)
ax.set_ylabel("Market Order Ratio (%)", labelpad=10)
ax.set_xlabel("Sentiment Classification", labelpad=10)
ax.set_ylim(0, 100)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'taker_ratio_by_sentiment.png'), dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()

print("All plots generated successfully!")
