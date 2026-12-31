import pandas as pd

reviews = pd.read_csv("input/winemag-data-130k-v2.csv")

# print(reviews.country)
# reviews.iloc[-5:]

# reviews.loc[0, "country"]
# reviews.loc[:, ["taster_name", "taster_twitter_handle", "points"]]

# print(reviews.loc[(reviews.price.notnull()) & (reviews.country.isin(["Italy", "Spain"])) & (reviews.points >= 90)])
reviews["index_backwards"] = range(len(reviews), 0, -1)
print(reviews)