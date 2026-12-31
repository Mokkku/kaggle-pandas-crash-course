import pandas as pd

reviews = pd.read_csv("input/winemag-data-130k-v2.csv")

# reviews.groupby("points").points.count()

# reviews.groupby("winery").apply(lambda df: df.title.iloc[0])

# reviews.groupby(["country", "province"]).apply(lambda df: df.loc[df.points.idxmax()])

# reviews.groupby(['country']).price.agg([len, min, max])

countries_reviewed = reviews.groupby(['country', 'province']).description.agg([len])
# print(countries_reviewed.reset_index())

countries_reviewed = countries_reviewed.reset_index()
# print(countries_reviewed.sort_values(by="len", ascending=False))

print(countries_reviewed.sort_values(by=['country', 'len']))