# ========================================
# MATPLOTLIB PRACTICE ROADMAP
# ========================================

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# ========================================
# CHAPTER 1 — BASIC LINE PLOTS
# ========================================

x = np.array([2023, 2024, 2025, 2026])
y = np.array([15, 25, 30, 20])

plt.plot(x, y)

plt.title("Basic Line Plot")

plt.show()



# ========================================
# CHAPTER 2 — PLOT CUSTOMIZATION
# ========================================

x = np.array([2023, 2024, 2025, 2026])

y1 = np.array([15, 25, 30, 20])
y2 = np.array([17, 23, 38, 5])
y3 = np.array([13, 15, 20, 30])


line_style = dict(
    marker=".",
    markersize=20,
    linestyle="solid",
    linewidth=3
)

plt.plot(x, y1, color="#1c5bfc", **line_style)
plt.plot(x, y2, color="#1cfc45", **line_style)
plt.plot(x, y3, color="#fc1c1c", **line_style)

plt.title("Customized Lines")

plt.show()



# ========================================
# CHAPTER 3 — LABELS AND TITLES
# ========================================

x = np.array([2023, 2024, 2025, 2026])

y1 = np.array([15, 25, 30, 20])
y2 = np.array([17, 23, 38, 5])
y3 = np.array([13, 15, 20, 30])

plt.title("Class Size", fontsize=20)

plt.xlabel("Year")
plt.ylabel("Students")

plt.plot(x, y1)
plt.plot(x, y2)
plt.plot(x, y3)

plt.xticks(x)

plt.show()



# ========================================
# CHAPTER 4 — GRID LINES
# ========================================

x = [1,2,3,4,5]
y = [5,10,15,20,25]

plt.grid(axis="y")

plt.plot(x,y)

plt.title("Grid Example")

plt.show()



# ========================================
# CHAPTER 5 — BAR CHARTS
# ========================================

categories = np.array([
    "Grains",
    "Fruits",
    "Vegetables",
    "Protein",
    "Dairy",
    "Sweets"
])

values = np.array([4,3,2,5,3,1])


plt.bar(categories, values)

plt.title("Daily Consumption")
plt.xlabel("Food")
plt.ylabel("Quantity")

plt.show()



# Horizontal Bars

plt.barh(categories, values)

plt.title("Daily Consumption (Horizontal)")

plt.show()



# ========================================
# CHAPTER 6 — PIE CHART
# ========================================

categories = [
    "Freshman",
    "Sophomores",
    "Juniors",
    "Seniors"
]

values = np.array([300,250,275,225])

plt.pie(
    values,
    labels=categories,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("College Distribution")

plt.show()



# ========================================
# CHAPTER 7 — SCATTER PLOT
# ========================================

x1 = np.array([0,1,1,2,3,4,5,6,7,7,8])
y1 = np.array([55,60,65,62,68,70,75,78,82,85,87])

x2 = np.array([0,1,2,2,3,4,5,6,7,8,8])
y2 = np.array([50,58,65,70,72,78,83,88,92,95,97])

plt.scatter(x1,y1,label="Class A")

plt.scatter(x2,y2,label="Class B")

plt.title("Test Scores")

plt.xlabel("Hours Studied")
plt.ylabel("Grade")

plt.legend()

plt.show()



# ========================================
# CHAPTER 8 — HISTOGRAM
# ========================================

scores = np.random.normal(
    loc=80,
    scale=10,
    size=100
)

scores = np.clip(scores,0,100)

plt.hist(scores,bins=10)

plt.title("Exam Scores")

plt.xlabel("Score")
plt.ylabel("Students")

plt.show()



# ========================================
# CHAPTER 9 — SUBPLOTS
# ========================================

x = np.array([1,2,3,4,5])

fig, axes = plt.subplots(2,2)

axes[0,0].plot(x,x*2)
axes[0,0].set_title("x*2")

axes[0,1].plot(x,x**2)
axes[0,1].set_title("x^2")

axes[1,0].plot(x,x**3)
axes[1,0].set_title("x^3")

axes[1,1].bar(x,x**4)
axes[1,1].set_title("x^4")

plt.tight_layout()

plt.show()



# ========================================
# CHAPTER 10 — PANDAS + MATPLOTLIB
# ========================================

df = pd.read_csv("data.csv")

type_count = df["Type1"].value_counts()

plt.barh(
    type_count.index,
    type_count.values
)

plt.title("Pokemon by Type")

plt.xlabel("Count")

plt.show()