"""
STEP 3: Data Visualization
------------------------------
Task 3 requirements:
1. Raw data ko charts/graphs/dashboards me convert karna
2. Matplotlib/Seaborn use karna
3. Clear, insightful visuals design karna
4. Data story batana

Run: python 3_visualization.py
(Isi folder mein 'social_media_posts_cleaned.csv' honi chahiye pehle se)
Charts bhi isi folder mein ban jayenge.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams["figure.dpi"] = 120

# Relative path
df = pd.read_csv("social_media_posts_cleaned.csv")
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.to_period("M").astype(str)

# ---- Chart 1: Number of posts per topic ----
plt.figure(figsize=(8, 5))
order = df["topic"].value_counts().index
sns.countplot(data=df, y="topic", order=order, hue="topic", palette="viridis", legend=False)
plt.title("Number of Posts per Topic", fontsize=14, fontweight="bold")
plt.xlabel("Number of Posts")
plt.ylabel("Topic")
plt.tight_layout()
plt.savefig("chart1_posts_per_topic.png")
plt.close()

# ---- Chart 2: Average engagement per topic ----
engagement_by_topic = df.groupby("topic")["total_engagement"].mean().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
sns.barplot(x=engagement_by_topic.values, y=engagement_by_topic.index,
            hue=engagement_by_topic.index, palette="mako", legend=False)
plt.title("Average Engagement per Topic (Likes + Retweets + Replies)", fontsize=13, fontweight="bold")
plt.xlabel("Average Total Engagement")
plt.ylabel("Topic")
plt.tight_layout()
plt.savefig("chart2_engagement_per_topic.png")
plt.close()

# ---- Chart 3: Monthly posting trend ----
monthly_posts = df.groupby("month").size()
plt.figure(figsize=(8, 5))
plt.plot(monthly_posts.index, monthly_posts.values, marker="o", linewidth=2, color="#3b6fb6")
plt.title("Posting Trend Over Time (Monthly)", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Number of Posts")
plt.tight_layout()
plt.savefig("chart3_monthly_trend.png")
plt.close()

# ---- Chart 4: Distribution of Likes ----
plt.figure(figsize=(8, 5))
sns.histplot(df["likes"], bins=30, kde=True, color="#e07b39")
plt.title("Distribution of Likes per Post", fontsize=14, fontweight="bold")
plt.xlabel("Likes")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("chart4_likes_distribution.png")
plt.close()

# ---- Chart 5: Correlation heatmap ----
plt.figure(figsize=(6, 5))
corr = df[["likes", "retweets", "replies"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation Between Engagement Metrics", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("chart5_correlation_heatmap.png")
plt.close()

print("All 5 charts generated successfully in this folder:")
print("1. chart1_posts_per_topic.png")
print("2. chart2_engagement_per_topic.png")
print("3. chart3_monthly_trend.png")
print("4. chart4_likes_distribution.png")
print("5. chart5_correlation_heatmap.png")
