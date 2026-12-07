# Question 4: Do appearance gaps follow a geometric distribution, proving numbers are never "due"? #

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
# Older drawings used smaller ranges, so the newer numbers would have fake long gaps before they existed #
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


# Question 4 Gap analysis #
# significance level #
alpha = 0.05

def gap_analysis(white_balls, max_ball, game_name):

    print("\n" + "=" * 55)
    print(f"{game_name.upper()} GAP ANALYSIS")
    print("=" * 55)

    # find the gaps between appearances for every number #
    gaps = [] # list to hold every gap #
    for number in range(1, max_ball + 1):
        draws = [] # drawing positions where this number showed up #
        for i in range(len(white_balls)):
            if number in white_balls[i]:
                draws.append(i)
        gaps.extend(np.diff(draws)) # number of drawings between each appearance #
    gaps = np.array(gaps)

    # fit a geometric distribution, p = 1 / mean gap #
    p_fit = 1 / np.mean(gaps)
    print("Mean gap:", np.mean(gaps), " expected:", max_ball / 5) # 5 balls drawn out of max_ball so the average gap should be max_ball / 5 #
    print("Fitted p:", p_fit, " expected:", 5 / max_ball)

    # chi squared goodness of fit test #
    # H0: the gaps follow a geometric distribution (no number is ever "due") #
    # H1: the gaps do not follow a geometric distribution #
    bin_edges = [1, 3, 5, 7, 10, 13, 17, 22, 30, 40, np.inf] # inf on the end so every gap lands in a bin #
    observed, _ = np.histogram(gaps, bins=bin_edges) # number of gaps that fall in each bin #
    expected = np.diff(stats.geom.cdf(np.array(bin_edges) - 1, p_fit)) * len(gaps) # probability of each bin times the number of gaps #
    chi_statistic, p_value = stats.chisquare(observed, expected, ddof=1) # ddof=1 since p was estimated from the data #
    print("Chi2 stat:", chi_statistic)
    print("p-value:", p_value)

    # Reject H0 if p-value is less than alpha #
    if p_value < alpha:
        print("Reject H0: the gaps do not follow a geometric distribution")
    else:
        print("Fail to reject H0: the gaps follow a geometric distribution, no number is ever due")

    # gap histogram with the fitted geometric curve #
    k = np.arange(1, 81) # gap lengths to plot the curve at #
    plt.figure(figsize=(14, 6))
    plt.hist(gaps, bins=np.arange(0.5, 81.5, 1), density=True, alpha=0.6, label="Observed Gaps") # one bar per gap length #
    plt.plot(k, stats.geom.pmf(k, p_fit), color="red", linestyle="--", linewidth=2, label="Fitted Geometric Distribution")
    plt.title(f"{game_name}: Gaps Between Appearances Distribution")
    plt.xlabel("Gap Length (number of drawings)")
    plt.ylabel("Probability")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()

    return gaps, chi_statistic, p_value

# analysis for both games #
mega_gaps, mega_chi, mega_p = gap_analysis(mega_white_balls, 70, "Mega Millions")

powerball_gaps, powerball_chi, powerball_p = gap_analysis(powerball_white_balls, 69, "Powerball")