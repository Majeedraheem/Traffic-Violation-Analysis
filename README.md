# Traffic Violation Analysis | Enforcement Records in Python

I built a Python audit of **9,880 traffic enforcement records** to understand the outcome mix and check whether the sample could support comparisons over time. I summarized citations and warnings, checked the date coverage, and reconciled two accident flags. **Citations made up 68.0% of records, and 2016 contributed 60.7% of the sample.**

[Source sample](Cleaned_Traffic_Violations_DF_10000.csv) · [Verification code](analysis/verify.py) · [Original presentation](T-V%20Final.pptx)

## What I built

The original project explored recorded outcomes, driver attributes, time patterns, and classification using pandas, visualization libraries, and scikit-learn. The commented verification script rebuilds all four charts directly from the checked-in CSV.

## What I found

### Citations were the most common recorded outcome

Of **9,880 rows**, **6,716 were citations (68.0%)**, **2,919 were warnings (29.5%)**, and **245 were ESERO records (2.5%)**. The unit is a CSV row. The file has no stop identifier for counting unique stops.

![Recorded violations by outcome](Images/verified-outcomes.svg)

### The sample is concentrated in 2016

Stop dates span **January 1, 2012 through December 3, 2016**. The sample contains **5,998 records from 2016**. The earlier years have 860 to 1,020 records each. This imbalance limits comparisons across years and seasons.

![Recorded rows by year of stop](Images/verified-years.svg)

### Citation shares differed across recorded gender groups

Citations represented **70.0% of rows labeled M (4,938 of 7,054)** and **62.9% of rows labeled F (1,778 of 2,826)**. The denominator is all records within each group. Differences in stop context and other factors would need to be examined to interpret this gap.

![Citation percentage within each recorded gender group](Images/verified-citation-rates.svg)

### The two accident flags gave different counts

The `Accident` field had **zero “Yes” rows**, while `Contributed To Accident` had **393 “Yes” rows**. “Contributed” in the chart refers to the second field. Check the source definitions and coding before drawing conclusions about crashes.

![Positive counts for the Accident and Contributed To Accident fields](Images/verified-accident-flags.svg)

## How I verified it

The script counts outcome labels, parses the recorded stop date, and reconciles both totals to the source row count. It computes citation shares using each group’s own row count and tallies each accident field independently.

Run from the repository root with Python 3:

```bash
python analysis/verify.py
```

The legacy scripts have reproducibility issues. Two reference unavailable input filenames, the tree experiment has an unterminated string, and the recorded-log experiment scales before splitting. The results above come from the descriptive audit. Classifier performance remains unverified.

## What action it supports

Use the outcome mix to frame questions about enforcement workload. For planning by time or location, first obtain complete date coverage and the relevant exposure or activity denominators. Assessing differences in enforcement outcomes across demographic groups requires a defined comparison population and relevant stop context.

## Original materials

[Report](Traffic%20Violation%20Report.docx) · [Presentation](T-V%20Final.pptx) · [Background](Images/Background.jpg) · [Outcome pie chart](Images/PieChart_santiationVswarning.png) · [Gender distribution](Images/femaleVSmale.png) · [Gender and outcome chart](Images/question_2.jpg) · [Race chart](Images/whatRace.jpg) · [Additional graphic](Picture1.png)

The original materials document the exploratory work. Use the verified findings above when interpreting the sample.
