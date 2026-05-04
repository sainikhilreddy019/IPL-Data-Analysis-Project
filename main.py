import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

# Show sample data
print("Matches Data:")
print(matches.head())

print("\nDeliveries Data:")
print(deliveries.head())

# ==============================
# Top Batsmen Analysis (FIXED)
# ==============================

# Group by batter (correct column name)
top_batsmen = deliveries.groupby("batter")["batsman_runs"].sum()

# Sort and get top 10
top_batsmen = top_batsmen.sort_values(ascending=False).head(10)

# Print result
print("\nTop 10 Batsmen:")
print(top_batsmen)

# ==============================
# Graph
# ==============================

top_batsmen.plot(kind="bar")

plt.title("Top 10 Batsmen (Runs)")
plt.xlabel("Batsman")
plt.ylabel("Runs")

plt.xticks(rotation=45)   # rotate names for better view
plt.tight_layout()        # adjust spacing

plt.show()

# ==============================
# Best Teams Analysis
# ==============================

team_wins = matches["winner"].value_counts().head(10)

print("\nTop Teams (Wins):")
print(team_wins)

team_wins.plot(kind="bar")

plt.title("Top Teams by Wins")
plt.xlabel("Team")
plt.ylabel("Number of Wins")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

# ==============================
# Strike Rate Analysis
# ==============================

# Total runs by each player
runs = deliveries.groupby("batter")["batsman_runs"].sum()

# Total balls faced by each player
balls = deliveries.groupby("batter")["ball"].count()

# Strike Rate = (runs / balls) * 100
strike_rate = (runs / balls) * 100

# Top 10 strike rates
top_sr = strike_rate.sort_values(ascending=False).head(10)

print("\nTop 10 Strike Rates:")
print(top_sr)

# Graph
top_sr.plot(kind="bar")

plt.title("Top 10 Strike Rates")
plt.xlabel("Batsman")
plt.ylabel("Strike Rate")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()