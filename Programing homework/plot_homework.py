import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv(r"C:\Users\Microsoft\Desktop\programing homework.csv")

# Assuming columns are x and y
x = data.iloc[:, 0]
y = data.iloc[:, 1]

plt.plot(x, y, marker='o')

plt.title("Homework Data Plot")
plt.xlabel("X")
plt.ylabel("Y")

plt.grid(True)
plt.show()
