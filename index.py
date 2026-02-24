# Matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# TOPIC 1 BASIC
# x = np.array([2023, 2024, 2025, 2026])
# y = np.array([15, 25, 30, 20])

# plt.plot(x, y)
# plt.plot(y)

# plt.show()

# TOPIC 2 PLOT CUSTOMIZATION
# x = np.array([2023, 2024, 2025, 2026])
# y1 = np.array([15, 25, 30, 20])
# y2 = np.array([17, 23, 38, 5])
# y3 = np.array([13, 15, 20, 30])

# line_style = dict(marker=".", markersize=30, markerfacecolor="#1cd3fc", markeredgecolor="#1cd3fc", linestyle="solid", linewidth=4)# markersize = ms markerfacecolor = mfc, markeredgecolor = mec

# plt.plot(x, y, marker=".")
# plt.plot(x, y1, marker=".", markersize=30, markerfacecolor="#1cd3fc", markeredgecolor="#1cd3fc", linestyles="solid", linewidth=4, color="#1c5bfc") 
# plt.plot(x, y1, color="#1c5bfc", **line_style) 
# plt.plot(x, y2, color="#1cfc45", **line_style)
# plt.plot(x, y3, color="#fc1c1c", **line_style)

# plt.show()

# TOPIC 3 LABELS

# x = np.array([2023, 2024, 2025, 2026])
# y1 = np.array([15, 25, 30, 20])
# y2 = np.array([17, 23, 38, 5])
# y3 = np.array([13, 15, 20, 30])

# # plt.title("Class Size")
# plt.title("Class Size", fontsize=25, family="Arial", fontweight="bold", color="#2d4cfc")
# plt.xlabel("Year", fontsize=20, family="Arial", fontweight="bold", color="#2dbefc")
# plt.ylabel("Students", fontsize=20, family="Arial", fontweight="bold", color="#2dbefc")

# plt.tick_params(axis="both", colors="#2dbefc")

# plt.plot(x, y1)
# plt.plot(x, y2)
# plt.plot(x, y3)

# plt.xticks(x)

# plt.show()

# TOPIC 4 GRID LINES
# grid() = helps make plots easier to read by adding reference lines.

# x = [1, 2, 3, 4, 5]
# y = [5, 10, 15, 20, 25]

# # plt.grid()
# plt.grid(axis="y", linewidth=2, color="lightgray", linestyle="dashed")

# plt.plot(x, y)
# plt.show()

# TOPIC 5 BAR CHART
# Bar chart = compare categories of data by representing each category with a bar

# categories = np.array(["Grains", "Fruits", "Vegetables", "Protein", "Dairy", "Sweets"])
# values = np.array([4, 3, 2, 5, 3, 1])

# plt.title("Daily Consumption")
# plt.xlabel("Food")
# plt.ylabel("Quantity")

# plt.barh(categories, values, color="skyblue")
# plt.bar(categories, values, color="skyblue")

# plt.show()

# TOPIC 6 PIE CHART
# Pie chart is circular chart 

# categories = ["Freshman", "Sophomores", "Juniors", "Seniors"]
# values = np.array([300, 250, 275, 225])
# colors = ["red", "yellow", "blue", "green"]

# plt.pie(values, labels=categories, autopct="%1.1f%%", colors=colors, explode=[0, 0, 0, 0.1], shadow=True, startangle=90)

# plt.title("Bro Code College")

# plt.show()

# TOPIC 7 SCATTER GRAHP
# Shows the relationship between two variables helps to identify a correlation (+, -, None)

# x1 = np.array([0, 1, 1, 2, 3, 4, 5, 6, 7, 7, 8]) # Hours studied
# y1 = np.array([55, 60, 65, 62, 68, 70, 75, 78, 82, 85, 87]) # grades

# x2 = np.array([0, 1, 2, 2, 3,4, 5, 6, 7, 8, 8]) # Hours studied
# y2 = np.array([50, 58, 65, 70, 72, 78, 83, 88, 92, 95, 97]) # grades

# plt.scatter(x1, y1, color="skyblue", alpha=0.5, s=200, label="Class A")
# plt.scatter(x2, y2, color="red", alpha=0.5, s=200, label="Class B")

# plt.title("Test Scores")
# plt.xlabel("Hours Studied")
# plt.ylabel("Grade")
# plt.legend()

# plt.show()

# TOPIC 8 HISTOGRAM

# scores = np.random.normal(loc=80, scale=10, size=100)
# scores = np.clip(scores, 0, 100)

# plt.hist(scores, bins=10, color="lightgreen", edgecolor="black")
# plt.title("Exam Scores")
# plt.xlabel("Score")
# plt.ylabel("# of students")
# plt.show()

# TOPIC 9 SUBPLOT
# Figure = the entire Canvas
# Ax - A single plot (subplot)

# x = np.array([1, 2, 3, 4, 5])

# figure, axes = plt.subplots(2, 2)

# axes[0, 0].plot(x, x*2, color="red")
# axes[0, 0].set_title("x*2")

# axes[0, 1].plot(x, x**2, color="blue")
# axes[0, 1].set_title("x**2")

# axes[1, 0].plot(x, x**3, color="green")
# axes[1, 0].set_title("x**3")

# axes[1, 1].bar(x, x**4, color="purple")
# axes[1, 1].set_title("x**4")

# plt.tight_layout()
# plt.show()

# TOPIC 10 PANDAS + MATPLOTLIB
# df = pd.read_csv("data.csv")

# type_count = df["Type1"].value_counts(ascending=True)

# plt.barh(type_count.index, type_count.values, color="#03dffc", edgecolor="black")

# plt.title("# of Pokemon by Primary Type")
# plt.xlabel("Count")
# plt.ylabel("Type")
# plt.tight_layout()
# plt.show()