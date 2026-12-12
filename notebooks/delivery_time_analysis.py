
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

FILE_PATH = "data/raw/historical/historical_deliveries.csv"

df = pd.read_csv(FILE_PATH)

# ==========================================
# CHART 1: DELIVERY TIME DISTRIBUTION
# ==========================================

plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="Time_taken (min)",
    bins=30,
    kde=True
)

plt.title("FoodFlow - Delivery Time Distribution")
plt.xlabel("Delivery Time (Minutes)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("reports/delivery_time_distribution.png")
plt.show()


# ==========================================
# CHART 2: TRAFFIC VS DELIVERY TIME
# ==========================================

plt.figure(figsize=(10, 5))

sns.boxplot(
    data=df,
    x="Road_traffic_density",
    y="Time_taken (min)"
)

plt.title("Delivery Time vs Traffic Density")
plt.xlabel("Road Traffic Density")
plt.ylabel("Delivery Time (Minutes)")

plt.tight_layout()
plt.savefig("reports/traffic_vs_delivery_time.png")
plt.show()


# ==========================================
# BASIC DELIVERY TIME STATISTICS
# ==========================================

print("\nDELIVERY TIME STATISTICS")

print(
    df["Time_taken (min)"].describe()
)

print("\nAVERAGE DELIVERY TIME BY TRAFFIC")

print(
    df.groupby("Road_traffic_density")[
        "Time_taken (min)"
    ].mean().sort_values()
)

print("\nANALYSIS COMPLETED!")
