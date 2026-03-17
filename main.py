import matplotlib.pyplot as plt

# Данные
countries = [
"USA","Germany","France","Japan","South Korea","China","India","Brazil","Russia","Canada",
"Australia","UK","Italy","Spain","Mexico","Argentina","Turkey","Saudi Arabia","UAE","Egypt",
"South Africa","Nigeria","Indonesia","Thailand","Vietnam","Poland","Sweden","Norway","Finland",
"Denmark","Netherlands","Switzerland","Belgium","Czechia","Greece"
]

values = [
92.1,93.5,91.8,94.2,97.1,76.4,55.3,81.2,88.6,95.0,
96.1,94.8,89.7,92.3,72.5,85.6,83.4,98.0,99.0,71.2,
68.9,51.0,70.2,82.3,75.6,91.2,98.5,99.1,98.7,
99.0,97.5,96.8,94.1,90.5,87.3
]

# =========================
# 1. ГИСТОГРАММА
# =========================
plt.figure()
plt.hist(values, bins=8)

plt.xlabel("Internet users (% of population)")
plt.ylabel("Frequency")
plt.title("Histogram of Internet Usage (2025)")

plt.savefig("histogram.png")
plt.show()


# =========================
# 2. СТОЛБЧАТАЯ ДИАГРАММА
# =========================
plt.figure()

# горизонтальная — так лучше читается
plt.barh(countries, values)

plt.xlabel("Internet users (%)")
plt.ylabel("Countries")
plt.title("Internet Usage by Country (2025)")

plt.savefig("bar_chart.png")
plt.show()


# =========================
# 3. BOXPLOT (для 4-5)
# =========================
plt.figure()

plt.boxplot(values)

plt.ylabel("Internet users (%)")
plt.title("Boxplot of Internet Usage (2025)")

plt.savefig("boxplot.png")
plt.show()