# Breast Cancer Cell-Nucleus Feature Analysis

## Project question
Do measurements of cell nuclei differ between benign and malignant breast tumour samples in the Wisconsin Diagnostic Breast Cancer dataset?

## Dataset
This project uses the Wisconsin Diagnostic Breast Cancer dataset distributed with scikit-learn. The original dataset is hosted by the UCI Machine Learning Repository:
https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic

The dataset contains 569 samples and 30 numerical features. There are 212 malignant and 357 benign samples. Features are calculated from digitised fine-needle aspirate (FNA) images and describe cell-nucleus properties. The scikit-learn target encoding is 0 = malignant and 1 = benign.

Original dataset citation:
Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). Breast Cancer Wisconsin (Diagnostic) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B.

## Methods
1. Load the dataset using `sklearn.datasets.load_breast_cancer`.
2. Separate samples into malignant and benign groups.
3. For each of the 30 features, compare the two groups using a two-sided Mann–Whitney U test.
4. Apply Benjamini–Hochberg false-discovery-rate (FDR) correction to the 30 p-values.
5. Treat adjusted p-values below 0.05 as statistically significant.
6. Report group medians and rank-biserial correlation as a direction/effect-size summary.

## Results
In this run, 27 of the 30 features remained significant after Benjamini–Hochberg correction. For example, median worst perimeter was 138.00 in the malignant group and 86.92 in the benign group. Median worst radius was 20.59 versus 13.35, respectively. See `results/feature_comparison_results.csv` for all 30 comparisons.

These are group-level associations in this dataset. They do not show that a feature causes cancer, and they should not be used as a stand-alone diagnostic tool.

## How to run
Use Python 3.10 or newer.

```bash
python -m pip install -r requirements.txt
python analysis.py
```

The script writes:
- `results/feature_comparison_results.csv`
- `results/dataset_with_diagnosis.csv`

## Limitations and possible confounders
- The data are from fine-needle aspirate images and may not represent every breast-cancer population or imaging/laboratory setting.
- This is an observational dataset; association is not causation.
- Features may be correlated with one another (for example, radius, perimeter and area), so 30 tests are not 30 independent biological discoveries.
- The dataset has unequal group sizes (212 malignant and 357 benign).
- The available table does not provide all clinical, demographic, treatment or technical variables needed to investigate possible confounding.
- The dataset is a historical, selected diagnostic collection, not a random sample of everyone.
- The analysis compares feature distributions; it does not evaluate prospective clinical performance or establish a safe diagnostic threshold.

## Suggested repository structure
```text
breast-cancer-capstone/
├── README.md
├── analysis.py
├── requirements.txt
├── results/
│   ├── feature_comparison_results.csv
│   └── dataset_with_diagnosis.csv
└── figures/
    └── median_feature_comparison.png
```

## Reproducibility note
The analysis uses the dataset copy bundled with scikit-learn. This makes the script convenient to run, but it still cites the original UCI dataset as its source. The installed scikit-learn version and package dependencies are listed in `requirements.txt`.
