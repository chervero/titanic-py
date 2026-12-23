#load the packages

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#load the data
df = pd.read_csv('titanic.csv')

#print the number of rows
print(len(df))

#print the mean age
print(df["Age"].mean())

#create a histogram of age
df["Age"].plot.hist()
plt.title("Age of passengers")
plt.xlabel("Age")
plt.savefig("age_hist.png", dpi=300)