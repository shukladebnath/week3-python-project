import pandas as pd

data = pd.read_csv("iris.data", header=None)

print("Total records:", len(data))
print("Total different flowers:", data[4].nunique())
print("Flower names:", data[4].unique())