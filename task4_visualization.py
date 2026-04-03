import pandas as pd
import os
import matplotlib.pyplot as plt

if not os.path.exists("outputs"):
    os.makedirs("outputs")
df=pd.read_csv("/Users/snehareddy/Desktop/my_first_project/data/trends_clean.csv")

#chart 1
top_ten_scores=df.sort_values("score",ascending=False).head(10)
shortened_titles=top_ten_scores["title"].str[:50]
plt.figure(figsize=(10, 6))
plt.barh(shortened_titles, top_ten_scores["score"])
plt.xlabel("title")
plt.ylabel("score")
plt.title("Top 10 posts by score")
plt.savefig("outputs/chart1_top_posts.png")
plt.tight_layout()
plt.show()

#chart 2
frequency_of_posts=df["subreddit"].value_counts()
plt.bar(frequency_of_posts.index,frequency_of_posts.values)
plt.xlabel("subreddits")
plt.title("Posts per Subreddit")
plt.savefig("outputs/chart2_top_posts.png")
plt.tight_layout()
plt.show()

# chart 3
plt.scatter(df["score"],df["num_comments"],c=df["is_popular"])
plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.colorbar(label="Is Popular")
plt.savefig("outputs/chart3_top_posts.png")
plt.show()



fig, axes = plt.subplots(1, 3, figsize=(18, 6), gridspec_kw={'width_ratios': [2, 1, 1]})

top_ten_scores=df.sort_values("score",ascending=False).head(10)
shortened_titles=top_ten_scores["title"].str[:50]
axes[0].barh(shortened_titles, top_ten_scores["score"])
axes[0].set_title("Top 10 Posts")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()

frequency_of_posts=df["subreddit"].value_counts(10)
axes[1].bar(frequency_of_posts.index, frequency_of_posts.values)
axes[1].set_title("Posts per Subreddit")
axes[1].tick_params(axis='x', rotation=45)


sc = axes[2].scatter(df["score"], df["num_comments"], c=df["is_popular"], alpha=0.6)
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")
fig.colorbar(sc, ax=axes[2])


fig.suptitle("TrendPulse Dashboard", fontsize=18)
plt.tight_layout(rect=[0, 0, 1, 0.95])  
plt.savefig("outputs/dashboard.png")
plt.show()
