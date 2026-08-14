import pandas as pd

# Column names
columns = [
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width",
    "flower"
]

# Open the dataset
data = pd.read_csv("iris.data", names=columns)

# 1. Total number of records
print("Total records:", len(data))

# 2. Total number of different flowers
print("Total different flowers:", data["flower"].nunique())

# 3. Names of flowers
print("Flower names:")
print(data["flower"].unique())