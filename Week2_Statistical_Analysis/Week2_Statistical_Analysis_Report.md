# Week 2: Statistical Analysis & Trend Identification

## Objective
Apply descriptive and inferential statistical techniques to the Week 1 HR dataset to identify patterns, distributions, trends, and relationships that may inform HR analysis.

## Dataset
The analysis uses the repository's Week 1 `HR_Cleaned_Dataset.csv`. The notebook reads the dataset directly, so its tables and statistical test results are generated from the same source file that is already tracked in this repository.

## Methodology
1. Load the cleaned dataset and parse joining dates and numeric variables.
2. Calculate descriptive statistics (count, mean, median, mode, standard deviation, quartiles, minimum and maximum).
3. Summarize salary, performance, attendance, and experience by department.
4. Examine employment-status composition and annual hiring counts.
5. Visualize salary distribution, variable spread, experience versus salary, department headcount, and hiring trend.
6. Calculate Pearson correlation between years of experience and annual salary.
7. Compare attendance for Active and Resigned employees using Welch's independent-samples t-test at a 5% significance level.

## Interpretation
The notebook prints the calculated values and p-values when executed. A p-value below 0.05 indicates evidence against the relevant null hypothesis under the test assumptions; it does not establish causation. Correlation describes association, not cause and effect.

## Limitations
The dataset is observational and intended for learning. Results may be affected by confounding variables, sample composition, and data-generation choices. They should not be generalized to a real employer or used for hiring, promotion, compensation, or termination decisions.

## Conclusion
This task demonstrates a reproducible workflow for HR descriptive statistics, trend visualization, correlation, and basic hypothesis testing. Exported CSV summaries are saved to the notebook's `outputs/` directory when the notebook is run.
