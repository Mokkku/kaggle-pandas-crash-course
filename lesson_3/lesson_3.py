import pandas as pd


reviews = pd.read_csv("input/winemag-data-130k-v2.csv")

# reviews.points.describe()
# reviews.taster_name.describe()

# reviews.taster_name.value_counts()

review_point_mean = reviews.points.mean()
# reviews.points = reviews.points.map(lambda p: p - review_point_mean)

# def remean_points(row):
#     row.points = row.points - review_point_mean
#     return row

# reviews.apply(remean_points, axis = "columns")

# reviews.points = reviews.points - review_point_mean
# print(reviews.points)

print(reviews.country + "-" + reviews.region_1)
