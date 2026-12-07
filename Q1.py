# Question 1: Are there real "hot" or "cold" numbers? #

# python packages used
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

#load the CSV data sets

# Mega Millions file has an extra comma at the end of each row so load it with loadtxt 
mega_raw = np.loadtxt("MegaMillions.csv", delimiter=",", skiprows=1, dtype=str) 
mega_millions_df = pd.DataFrame({"Draw Date": mega_raw[:, 0], "Winning Numbers": mega_raw[:, 1]}) 
powerball_df = pd.read_csv("PowerBall.csv") 

# Only use drawings after the number ranges changed (Mega Millions to 1-70 on 10/31/2017, Powerball to 1-69 on 10/7/2015) 
# Older drawings used smaller ranges, so the newer numbers would look "cold" just because they could not be drawn yet 
mega_keep = [] 
for date in mega_millions_df["Draw Date"]: 
    month, day, year = date.split("/") 
    mega_keep.append(int(year) * 10000 + int(month) * 100 + int(day) >= 20171031) # After 10/31/2017 
mega_millions_df = mega_millions_df[mega_keep] 

powerball_keep = [] 
for date in powerball_df["Draw Date"]: 
    month, day, year = date.split("/") 
    powerball_keep.append(int(year) * 10000 + int(month) * 100 + int(day) >= 20151007) # After 10/7/2015 
powerball_df = powerball_df[powerball_keep] 

#MEGA MILLIONS DATASET
#==========================================
#draw dates
mega_data = mega_millions_df["Draw Date"].tolist()

#store 5 white balls
mega_white_balls = [[int(number) for number in str(draw).split()[:5]]
                    for draw in mega_millions_df["Winning Numbers"]]

#store remaining columns
mega_other_data = mega_millions_df.drop(columns=["Draw Date", "Winning Numbers"]).copy()

#POWERBALL DATASET
#==========================================
#draw dates
powerball_data = powerball_df["Draw Date"].tolist()

#store 5 white balls
powerball_white_balls = [[int(number) for number in str(draw).split()[:5]]
                        for draw in powerball_df["Winning Numbers"]]

#store red balls
powerball_red_balls = [int(str(draw).split()[5])
                        for draw in powerball_df["Winning Numbers"]]

#double play winning numbers
powerball_double_play = [
    [int(number)for number in str(draw).split()]
    if pd.notna(draw) 
    else []
                         for draw in powerball_df["double_play_winning_numbers"]]

#store remaining columns
powerball_other_data = [int(str(draw).split()[5]) 
                        for draw in powerball_df["Winning Numbers"]]


#print("\nMEGA MILLIONS DATASET")
#print(mega_millions_df.head())

#print("\nPOWERBALL DATASET")
#print(powerball_df.head())

#print("\nMEGA MILLIONS WHITE BALLS")
#print(mega_white_balls[:5])

#print("\nPOWERBALL WHITE BALLS")
#print(powerball_white_balls[:5])

#print("\nMEGA MILLIONS OTHER DATA")
#print(mega_other_data.head())

#print("\nPOWERBALL RED BALLS")
#print(powerball_red_balls[:5])

#print("\nPOWERBALL OTHER DATA")
#print(powerball_other_data[:5])

#siginificance level
alpha = 0.05

def frequency_analysis(white_balls, max_ball, game_name):

    print("\n" + "=" * 55)
    print(f"{game_name.upper()} FREQUENCY ANALYSIS")
    print("=" * 55)

    #combine all white ball drwawings into one list
    all_numbers = [
        number
        for drawing in white_balls
        for number in drawing
]

#convert into numpy array
    all_numbers = np.array(all_numbers)

# Count appearances of each number 
    observed = np.bincount(
        all_numbers,
        minlength=max_ball + 1
    )[1:max_ball + 1]

# Calculate total appearances
    total_appearances = observed.sum()

#calculate expected frequency
    expected_frequency = total_appearances / max_ball

#expected frequency array
    expected = np.full(max_ball, expected_frequency)

#chi squared goodness of fit test
    chi_statistic, p_value = stats.chisquare(
        f_obs=observed,
        f_exp=expected
)

#frequency results
    frequency_results = pd.DataFrame({
        "White Ball": range(1, max_ball + 1),
        "Observed Frequency": observed, 
        "Expected Frequency": expected
})
    print("\nTop 10 Most Frequent Drawn Numbers")
    top_10 = frequency_results.nlargest(
    10, "Observed Frequency"
)
    print(top_10.to_string(index=False))
    # Top 10 least frequent numbers
    print("\nTop 10 Least Frequent Drawn Numbers")

    bottom_10 = frequency_results.nsmallest(
        10, "Observed Frequency"
    )

    print(bottom_10.to_string(index=False))

    # Print chi squared results 
    print("Chi2 stat:", chi_statistic) 
    print("p-value:", p_value) 
    if p_value < alpha: 
        print("Reject H0: there are hot and cold numbers") 
    else: 
        print("Fail to reject H0: no hot or cold numbers") 

#frequency bar chart
    plt.figure(figsize=(14, 6))
    plt.bar(
    frequency_results["White Ball"],
    frequency_results["Observed Frequency"],
    label="Observed Frequency"
)

    plt.axhline(
    y=expected_frequency,
    color="red",
    linestyle="--",
    linewidth=2,
    label="Expected Frequency"
)
    plt.title(f"{game_name}: White Ball Frequency Distribution")
    plt.xlabel("White Ball Number")
    plt.ylabel("Number of Appearances")

    plt.xticks(range(1, max_ball + 1), fontsize=7)
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()

# Return results for potential future analysis
    return frequency_results, chi_statistic, p_value

#analysis for both games
mega_frequency_results, mega_chi, mega_p = frequency_analysis(
    mega_white_balls, 70, "Mega Millions"
)

powerball_frequency_results, powerball_chi, powerball_p = frequency_analysis(
    powerball_white_balls, 69, "Powerball"
)
