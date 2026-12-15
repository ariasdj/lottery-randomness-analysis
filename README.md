# lottery-randomness-analysis
**ENGR 315: Computational Methods in Engineering | Fall 2026**  
**Team:** 404 Luck Not Found Team (Dylan Hartman, Evan Foresman, Diego Arias)


## 1. Objective and Motivation

Many people use "strategies" to play the lottery like picking "hot" numbers that appear frequently or numbers that feel "due" because they haven't been drawn lately. In this project, we use Python to analyze historical drawing data from the **Powerball** and **Mega Millions** games in New York State. Our goal is to determine whether these strategies actually work or if the drawings are truly random and winners just rely on pure luck.

### Dataset Overview
* **Sources:** New York State Gaming Commission via Data.gov ([Powerball dataset](https://catalog.data.gov/dataset/lottery-powerball-winning-numbers-beginning-2010), [Mega Millions dataset](https://catalog.data.gov/dataset/lottery-mega-millions-winning-numbers-beginning-2002)).
* **Filtered Date Ranges & Sample Sizes:** 
  * **Powerball (1–69):** Drawings since October 7, 2015.
  * **Mega Millions (1–70):** Drawings since October 31, 2017.
* **Key Columns Used:** `Draw Date` and `Winning Numbers` (specifically the first five white balls).


## 2. Selected Questions & Expected Answers

We are investigating three primary questions:

### Question 1: Are there real "hot" or "cold" numbers?
* **Description:** We count how many times each white ball has been drawn and compare it to expected uniform probabilities using a chi-square test.
* **Expected Answer:** The chi-square test will show that variations are due to random chance, confirming no numbers are truly "hot" or "cold."

### Question 2: Is there a significant difference in the average sum of winning numbers between Powerball and Mega Millions?
* **Description:** We sum the five white balls for every drawing and compare the distributions using a two-sample t-test.
* **Expected Answer:** Both games will show a bell-curve distribution centered around their expected means.

### Question 4: Do appearance gaps follow a geometric distribution, proving numbers are never "due"?
* **Description:** We calculate the number of drawings between consecutive appearances for every ball and fit those gaps to a geometric distribution.
* **Expected Answer:** The gaps will closely follow the geometric curve, showing that past drawings have no bearing on future outcomes and no number is ever "due."


## 3. Implementation Details & Methods

### Python Tools & Packages
* **"pandas" & "numpy"**: Data loading, filtering, vector math, binning, and gap calculations.
* **`scipy.stats`**: Statistical testing ("chisquare", "t-test_ind") and distribution fitting ("geom").   
* **`matplotlib`**: Generating clearly labeled plots, histograms, and frequency graphs.

### Question-by-Method Plan

| Question | Analysis Method | Key Metrics | Planned Visualizations |
| :--- | :--- | :--- | :--- |
| **Q1: Frequency** | Chi-Square Goodness-of-Fit Test | Observed vs. expected counts | Bar chart of ball frequencies with a horizontal expected line |
| **Q2: Sums** | Two-Sample t-test | Mean sum, standard deviation, t-statistic, p-value | Overlaid histograms of the sum distributions |
| **Q4: Gaps** | Geometric Distribution Fit | Consecutive gap lengths, mean gap, goodness-of-fit p-value | Histogram of gaps with fitted geometric PMF curve |


## 4. Results

### Question 1: Hot and cold numbers (`Q1.py`)
| Game | Drawings | Expected count per number | χ² | df | p-value |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Powerball | 1,423 | 103.1 | 78.87 | 68 | 0.173 |
| Mega Millions | 937 | 66.9 | 61.69 | 69 | 0.722 |

Most drawn Powerball number was 21 (128 times) and least drawn was 13 (78 times). Most drawn Mega Millions number was 10 (87 times) and least drawn were 45, 51, 65, and 67 (53 times each). Both p-values are above 0.05, so we fail to reject H0.

![Powerball frequency](Powerball%20frequency%20bar%20chart.png)
![Mega Millions frequency](Mega%20Millions%20frequency%20bar%20chart.png)

### Question 2: Average sums (`Q2.py`)
| Game | Mean sum | Expected sum |
| :--- | :--- | :--- |
| Powerball | 176.7 | 175.0 |
| Mega Millions | 174.4 | 177.5 |

2-sample t-test: t = 1.27, p = 0.204. Since p > 0.05, we fail to reject H0.

![Sum histograms](Sum%20histograms.png)

### Question 4: Gaps between appearances (`Q4.py`)
| Game | Mean gap | Expected gap | Fitted p | χ² | p-value |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Powerball | 13.69 | 13.8 | 0.0731 | 9.86 | 0.275 |
| Mega Millions | 13.83 | 14.0 | 0.0723 | 10.82 | 0.212 |

The gaps fit a geometric distribution in both games, so we fail to reject H0.

![Powerball gaps](Powerball%20gaps.png)
![Mega Millions gaps](Mega%20Millions%20gaps.png)

## 5. Conclusions
	
All three questions gave the results we expected in our proposal, the drawings behave like they are random.

* **Question 1:** No numbers are actually "hot" or "cold." Some numbers were drawn more than others, but the chi-square test shows the spread is normal for random drawings (p = 0.173 and 0.722).
* **Question 2:** There is no real difference in the average sum between the two games (p = 0.204). Having 70 numbers instead of 69 does not change how the drawings behave.
* **Question 4:** The gaps between appearances follow a geometric distribution (p = 0.275 and 0.212). Each drawing is independent, so a number that hasn't come up in a while is not "due."

**Limitation:** After filtering, Mega Millions only has 937 drawings compared to 1,423 for Powerball. Using more drawings in the future would make the results stronger.

## 6. Individual Reflections

### Dylan Hartman

Overall, the process went well, and I was surprised that even though some numbers like 21 were drawn way more than others, the chi-square test showed it was still just random chance, which taught me that something can look like a pattern without actually being one. All three of our questions showed the drawings are random like we expected, and if I did it again I would start coding earlier. Over the semester I have gotten much more comfortable using Python for things like t-tests, chi-square tests, and fitting distributions. My feedback is that the earlier assignments like RSI prepared us well, but a little more GitHub practice earlier in the semester would have helped.

### Evan Foresman
The process of the course and the project was very smooth. We learned how to manipulate and move the data so we could use it for analysis with python code, which was useful in our final project. After listening to all of the presentation I am surprised on what all groups were able to accomplish using python, and that shows me all the different ways python can be used in the real world to analyze data sets. I learned that no matter which game is played, Mega Millions or Power Ball, that there is no strategy that performs the best because the drawn numbers are random, and we proved this with chi-squared tests and a t-test. I felt throughout the semester I was always learning a new use for python, I can see how python can be a tool to help engineers in a variety of different fields organize data, run computations, or just report what the data is saying. I like how the course and projects were distributed throughout the year, and I found it helpful that each project was focused on analyzing a different data set with different applications. My only suggestion would be to make one of the earlier projects also a group project so the students can get more experience with GitHub specifically committing and pulling changes to the code.

### Diego Arias
I really liked the entire course and especially how this project brought everything together in a way that felt more open-ended and less quantifiable than traditional engineering work like building a bridge, while letting me apply diverse computational methods to a topic that genuinely interests me. Going through the process felt daunting at first, surprised me with how much judgment real data and sharp questions demand, and showed me I should start data exploration earlier and practice methods repeatedly so they become second nature rather than isolated exercises. Seeing my growth since the start of the assignment and semester makes me feel more confident in my skills and slightly more disciplined in my work habits, though I still need consistent repetition to build true fluency. Overall, the lectures, labs, and assignments built a strong foundation, and adding earlier guided practice that combines multiple methods on one dataset would make the jump into the project even smoother.

## 7. Action Items

- [X] Phase-0: Form team, select dataset, and submit proposal
- [X] Phase-1: Define methods, metrics, tools, and create GitHub repository
- [X] Download data files and build `data_prep.py` script
- [X] Implement and run Q1 analysis (frequency & chi-square test)
- [X] Implement and run Q2 analysis (sum distributions & t-test)
- [X] Implement and run Q4 analysis (gap tracking & geometric fit)
- [X] Draft final results, conclusions, and individual reflections (Phase-3)
- [X] Record video demo and compile final presentation PDF (Phase-3)


## 8. References

** [1] New York State Gaming Commission, “Lottery Mega Millions winning numbers: Beginning 2002,” Data.gov. [Dataset]. Available: https://catalog.data.gov/dataset/lottery-mega-millions-winning-numbers-beginning-2002. Accessed: Oct. 21, 2026.

** [2] New York State Gaming Commission, “Lottery Powerball winning numbers: Beginning 2010,” Data.gov. [Dataset]. Available: https://catalog.data.gov/dataset/lottery-powerball-winning-numbers-beginning-2010. Accessed: Oct. 21, 2026.
