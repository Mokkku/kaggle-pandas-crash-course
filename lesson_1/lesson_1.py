import pandas as pd

pd.DataFrame({"yes": [50, 21], "no": [131, 2]})
pd.DataFrame({'Bob': ['I liked it.', 'It was awful.'], 'Sue': ['Pretty good.', 'Bland.']}, index=["product A", "product B"])
pd.Series([1,2,3,4,5], index=["one", "two", "three", "four", "five"], name= "title")

wine_reviews = pd.read_csv("input/winemag-data-130k-v2.csv", index_col=0)

print(wine_reviews.head())