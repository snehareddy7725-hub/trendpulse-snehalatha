import json,pandas as pd
#loading json file into pandas
df=pd.read_json("/Users/snehareddy/Desktop/my_first_project/data/trends_20260401.json")
df.info()

#printing the number of rows
print(f"Number of rows loaded: {df.shape[0]}")

#removing duplicates which has same post_id
print(df["post_id"].unique().sum())
df=df.drop_duplicates(subset="post_id")

#drop rows where post_id, title, or score is missing
#no rows are missing  any clomun but if there incase then
df=df.dropna(subset=["post_id", "title","score"])

#converting the datatype to int64
df[["score","num_comments"]]=df[["score","num_comments"]].astype("int64")

#removing rows where score is lessthan. 5
df=df[df["score"]>5]

#removing extra space from title
df["title"] = df["title"].str.strip()

#saving csv file
df.to_csv("data/trends_clean.csv",index=False)
print("file saved!")
print(df.shape)


