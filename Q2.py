# Question 2: Is there a significant difference in the average sum of winning numbers between Powerball and Mega Millions? #

# python packages used #
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# load the CSV data sets #
# Mega Millions file has an extra comma at the end of each row so load it with loadtxt #
mega_raw = np.loadtxt("MegaMillions.csv", delimiter=",", skiprows=1, dtype=str)
mega_millions_df = pd.DataFrame({"Draw Date": mega_raw[:, 0], "Winning Numbers": mega_raw[:, 1]})
powerball_df = pd.read_csv("PowerBall.csv")

# Only use drawings after the number ranges changed (Mega Millions to 1-70 on 10/31/2017, Powerball to 1-69 on 10/7/2015) #
# Older drawings used smaller ranges, which would change what the sums should be #
mega_keep = []
for date in mega_millions_df["Draw Date"]:
    month, day, year = date.split("/")
    mega_keep.append(int(year) * 10000 + int(month) * 100 + int(day) >= 20171031) # After 10/31/2017 #
mega_millions_df = mega_millions_df[mega_keep]

powerball_keep = []
for date in powerball_df["Draw Date"]:
    month, day, year = date.split("/")
    powerball_keep.append(int(year) * 10000 + int(month) * 100 + int(day) >= 20151007) # After 10/7/2015 #
powerball_df = powerball_df[powerball_keep]

# store 5 white balls (same as Q1) #
mega_white_balls = [[int(number) for number in str(draw).split()[:5]]
                    for draw in mega_millions_df["Winning Numbers"]]

powerball_white_balls = [[int(number) for number in str(draw).split()[:5]]
                         for draw in powerball_df["Winning Numbers"]]


# Question 2 Sum analysis #
# significance level #
alpha = 0.05

# add up the 5 white balls in each drawing #
mega_sums = np.array([sum(drawing) for drawing in mega_white_balls])
powerball_sums = np.array([sum(drawing) for drawing in powerball_white_balls])

# expected average sum if random, 5 balls times the middle number (1 + max) / 2 #
mega_expected = 5 * (1 + 70) / 2 # 177.5 #
powerball_expected = 5 * (1 + 69) / 2 # 175.0 #

print("\n" + "=" * 55)
print("SUM OF WHITE BALLS ANALYSIS")
print("=" * 55)
print("Mega Millions mean:", np.mean(mega_sums), " expected:", mega_expected)
print("Powerball mean:", np.mean(powerball_sums), " expected:", powerball_expected)

# 2-sample t-test since the two games are separate drawings #
# H0: the average sums of the two games are equal #
# H1: the average sums of the two games are not equal #
t_stat, p_value = stats.ttest_ind(powerball_sums, mega_sums)
print("t-value:", t_stat)
print("p-value:", p_value)

# Reject H0 if p-value is less than alpha #
if p_value < alpha:
    print("Reject H0: the average sums are different")
else:
    print("Fail to reject H0: no difference in the average sums")

# sum histogram for both games #
bins = np.arange(0, 351, 10) # same bins for both games, 10 wide #
plt.figure(figsize=(14, 6))
plt.hist(powerball_sums, bins=bins, density=True, alpha=0.5, label="Powerball") # density=True since the games have a different number of drawings #
plt.hist(mega_sums, bins=bins, density=True, alpha=0.5, label="Mega Millions")
plt.axvline(x=np.mean(powerball_sums), color="blue", linestyle="--", linewidth=2, label="Powerball Mean")
plt.axvline(x=np.mean(mega_sums), color="red", linestyle="--", linewidth=2, label="Mega Millions Mean")
plt.title("Powerball vs Mega Millions: Sum of White Balls Distribution")
plt.xlabel("Sum of the 5 White Balls")
plt.ylabel("Probability Density")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()