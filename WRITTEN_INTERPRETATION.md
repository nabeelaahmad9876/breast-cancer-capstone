# Written Interpretation: Breast Cancer Cell-Nucleus Feature Analysis

## 1. Aim
The aim was to investigate whether measurements describing cell nuclei differ between benign and malignant breast tumour samples.

## 2. Biological question
Do measurements of cell nuclei, including radius, texture, perimeter, area and concavity-related features, differ between benign and malignant breast tumour samples?

## 3. Dataset description
The Wisconsin Diagnostic Breast Cancer dataset contains 569 samples: 212 malignant and 357 benign. It contains 30 numerical features computed from digitised fine-needle aspirate images. The features describe properties of cell nuclei. The data are distributed in scikit-learn and originate from the UCI Machine Learning Repository.

## 4. Statistical methods
A two-sided Mann–Whitney U test was performed separately for each of the 30 features to compare malignant and benign groups. This non-parametric test compares the ranks/distributions of two independent groups and does not require normally distributed measurements. Since 30 tests were performed, Benjamini–Hochberg false-discovery-rate correction was applied. Features with adjusted p-values below 0.05 were treated as statistically significant. Group medians and rank-biserial correlations were also reported.

## 5. Results
There were 27 significant features out of 30 after Benjamini–Hochberg correction. Several features showed clear differences between groups. For example:
- Worst perimeter: median 138.00 in malignant samples and 86.92 in benign samples.
- Worst radius: median 20.59 in malignant samples and 13.35 in benign samples.
- Worst area: median 1303.00 in malignant samples and 547.40 in benign samples.
- Mean radius: median 17.325 in malignant samples and 12.20 in benign samples.
- Mean area: median 932.00 in malignant samples and 458.40 in benign samples.

The results indicate that, in this dataset, many measured nuclear features tend to have higher values in malignant samples. The complete set of p-values and adjusted p-values is supplied in the results CSV file.

## 6. Interpretation
The analysis supports an association between diagnosis group and several measured nuclear characteristics. Features such as radius, perimeter and area show substantial differences in their group medians. However, a small adjusted p-value does not measure clinical usefulness and does not prove causation. The findings describe this dataset only.

## 7. Limitations and confounders
1. **Sampling:** The samples may not represent all patients, populations or clinical settings.
2. **Historical data:** The dataset is an older collection, so measurement methods and clinical practice may differ from current settings.
3. **Correlated variables:** Radius, perimeter and area are biologically and mathematically related. Their results should not be treated as fully independent discoveries.
4. **Missing covariates:** Age, other clinical factors, laboratory conditions and image-acquisition details are not all available for adjustment.
5. **Unequal group sizes:** There are more benign than malignant samples.
6. **No causal conclusion:** The analysis cannot show that a measured feature causes malignancy.
7. **No clinical validation:** This project does not create or validate a diagnostic test.

## 8. Conclusion
In the Wisconsin Diagnostic Breast Cancer dataset, 27 of 30 nuclear features differed statistically between benign and malignant samples after Benjamini–Hochberg correction at an FDR threshold of 0.05. The largest median differences among the examples examined were seen for worst perimeter, worst radius and worst area. These findings are consistent with the idea that nuclear morphology contains information associated with diagnosis, but they should be interpreted cautiously because of sampling, feature correlation and missing clinical context.

## 9. References
Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). Breast Cancer Wisconsin (Diagnostic) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B.

Scikit-learn developers. `load_breast_cancer` dataset documentation: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html
