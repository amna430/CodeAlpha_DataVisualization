# CodeAlpha_DataVisualization

**Internship:** CodeAlpha Data Analytics Internship
**Task:** Task 3 — Data Visualization

## 📌 Project Overview
This project transforms a cleaned social media (Twitter-style) dataset into
clear, insightful visualizations using Matplotlib and Seaborn — covering topic
distribution, engagement trends, posting trends over time, and correlations
between engagement metrics.

## 📂 Files in This Repo
- `3_visualization.py` — Main visualization script
- `social_media_posts_cleaned.csv` — Input dataset
- `chart1_posts_per_topic.png` — Posts per topic
- `chart2_engagement_per_topic.png` — Average engagement per topic
- `chart3_monthly_trend.png` — Monthly posting trend
- `chart4_likes_distribution.png` — Distribution of likes
- `chart5_correlation_heatmap.png` — Correlation heatmap
- `README.md` — This file

## 📊 Charts Included
1. **Posts per Topic** — bar chart showing post volume across 8 topics
2. **Average Engagement per Topic** — which topics drive more likes/retweets/replies
3. **Monthly Posting Trend** — line chart of posting activity over time
4. **Likes Distribution** — histogram showing how likes are spread across posts
5. **Correlation Heatmap** — relationship between likes, retweets, and replies

## 🛠️ Tools Used
Python, Pandas, Matplotlib, Seaborn

## ▶️ How to Run (in VS Code / Terminal)
1. Open this folder in VS Code
2. Open a terminal (Terminal → New Terminal)
3. Install required libraries:
```bash
pip install pandas matplotlib seaborn
```
4. Run the script:
```bash
python 3_visualization.py
```

## 📈 Key Insights
- Education and Health posts generate the highest average engagement.
- Likes distribution is right-skewed — most posts get modest likes, a few go viral.
- Likes, retweets, and replies are positively correlated with each other.

## 🎓 Internship
Completed as part of the **CodeAlpha Data Analytics Internship** (Task 3).
