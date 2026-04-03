import pandas as pd
import numpy as np

#loading csv file to dataframe
df=pd.read_csv("/Users/snehareddy/Desktop/my_first_project/data/trends_clean.csv")

#printing first 5 rows
print("\n First 5 rows are: ")
print(df.head())

#printing the shaoe of dataset
print("\nloaded data: ")
print(f"shape of the dataframe is {df.shape[0]} rows and {df.shape[1]} columns")

#printing average score and average number of comments
average_score=df["score"].mean()
print(f"Average score is {average_score:.2f}")
avg_num_comments=df["num_comments"].mean()
print(f"Average number of comments is {avg_num_comments:.2f}")

print("--- Numpy Stats ---")
import numpy as np
score_array=np.array(df["score"])
print(score_array)
mean_score=np.mean(score_array)
print(f"mean score is : {mean_score:.2f}")
medain_score=np.median(score_array)
print(f"medain score is {medain_score:.2f}")
std_score=np.std(score_array)
print(f"standard deviation of score is {std_score:.2f}")
highest_score=np.max(score_array)
print(f"Highest score is : {highest_score}")
lowest_score=np.min(score_array)
print(f"Lowest score is: {lowest_score}")

#subreddits with maximum post
subreddits=df["subreddit"]
unique_subreddits, counts = np.unique(subreddits, return_counts=True)
max_subreddits_index = np.argmax(counts)
print(f"Subreddit with most posts: \n{unique_subreddits[max_subreddits_index]},{counts[max_subreddits_index]}")

#post with maximum comments 
comments=df["num_comments"]
max_comments_post = np.argmax(comments)
print("\nPost with most comments:")
print("Title:", df.loc[max_comments_post, "title"])
print("Comments:", comments[max_comments_post])

#adding new_comuns
df["enagegment"]=df["num_comments"]/(df["score"]+1)
df["is_popular"]=df["score"]>df["score"].mean()
print(df.head())

#saving to csv file
df.to_csv("/Users/snehareddy/Desktop/my_first_project/data/trends_clean.csv")
print("Saved to data/trends_analysed.csv")