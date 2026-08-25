# Titanic Dataset Cleaning

A data-cleaning project on the Titanic dataset, handling missing values with justified, data-driven decisions rather than default fixes.

## The Problem

Using `.info()` and `.isnull().sum()`, the raw dataset showed missing values in three columns:
- **Age**: 177 missing
- **Cabin**: 687 missing
- **Embarked**: 2 missing

## Cleaning Decisions

### Cabin — Dropped
Cabin had 687 missing values (77% of the dataset). Checking against Pclass showed cabin numbers were mostly recorded for Pclass 1 passengers (176 of 891), while Pclass 2 and 3 had very few. This means the missingness itself was mostly explained by passenger class, so the column was dropped rather than filled — filling it would add little independent information while risking distortion of the analysis.

### Age — Filled with mean, recast to int
Age had 177 missing values. These were filled using the column mean, since age is a continuous variable where the average is a reasonable estimate for missing entries.

Note: pandas stores Age as `float64`, not `int`, because `NaN` is itself a float value — any column containing missing values gets upcast to float regardless of whether the actual numbers are whole. After filling, the column was recast to `int` since no missing values remained to force the float type.

### Embarked — Filled with mode ('S')
Embarked had 2 missing values. Cross-checking against Pclass showed 'S' was the most common port of embarkation within every Pclass group (1, 2, and 3), not just overall — so the missing values were filled with 'S' with confidence that Pclass didn't change the answer.

## How to Run

\`\`\`bash
python practice.py
\`\`\`

## Files
- `Titanic-Dataset.csv` — original raw dataset
- `titanic_data_cleaning.py` — cleaning script
- `titanic_cleaned.csv` — cleaned output
