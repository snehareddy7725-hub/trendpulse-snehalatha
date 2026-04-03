import requests,os,json
import pandas as pd
import time
from datetime import datetime
headers = {"User-Agent": "TrendPulse/1.0"}
subreddits=["technology", "worldnews", "sports", "science", "entertainment"]
all_posts=[]
for sub in subreddits:
    url=f"https://www.reddit.com/r/{sub}/hot.json?limit=25"
    try:
        response=requests.get(url,headers=headers)
        data=response.json()
        posts=data["data"]["children"]
        for post in posts:
            info=post["data"]
            post_info={
                "post_id":info["id"],
                "title":info["title"],
                "subreddit": sub,
                "score": info["score"],
                "num_comments": info["num_comments"],
                "author": info["author"],
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            all_posts.append(post_info)
    except Exception as e:
        print(f"extraction failed for {sub} as {e}")
    time.sleep(2)
if not os.path.exists("data"):
    os.makedirs("data")
file_name = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
with open(file_name, "w") as f:
    json.dump(all_posts, f, indent=4)

print(f"Collected {len(all_posts)} posts. Saved to {file_name}")
    