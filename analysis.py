"""
Compare 30 nuclear measurements between malignant and benign samples.
Dataset: Wisconsin Diagnostic Breast Cancer (via scikit-learn's bundled copy).
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
from scipy.stats import mannwhitneyu
from statsmodels.stats.multitest import multipletests
from sklearn.datasets import load_breast_cancer

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

data = load_breast_cancer(as_frame=True)
df = data.frame.copy()
# In scikit-learn's copy: target 0 = malignant, target 1 = benign.
df["diagnosis"] = df["target"].map({0: "malignant", 1: "benign"})
features = list(data.feature_names)

rows = []
for feature in features:
    malignant = df.loc[df["diagnosis"] == "malignant", feature].dropna()
    benign = df.loc[df["diagnosis"] == "benign", feature].dropna()
    u_stat, p_value = mannwhitneyu(malignant, benign, alternative="two-sided")
    # Positive value means malignant observations tend to have larger ranks.
    rank_biserial = 2 * u_stat / (len(malignant) * len(benign)) - 1
    rows.append({
        "feature": feature,
        "n_malignant": len(malignant),
        "n_benign": len(benign),
        "median_malignant": malignant.median(),
        "median_benign": benign.median(),
        "U_statistic": u_stat,
        "p_value": p_value,
        "rank_biserial_correlation": rank_biserial,
    })

results = pd.DataFrame(rows)
results["p_adjusted_BH"] = multipletests(results["p_value"], method="fdr_bh")[1]
results["significant_FDR_0.05"] = results["p_adjusted_BH"] < 0.05
results = results.sort_values("p_adjusted_BH")
results.to_csv(OUT / "feature_comparison_results.csv", index=False)
df.to_csv(OUT / "dataset_with_diagnosis.csv", index=False)

print("Sample counts:")
print(df["diagnosis"].value_counts().to_string())
print(f"\nFeatures tested: {len(features)}")
print("Significant after Benjamini-Hochberg FDR correction:",
      int(results["significant_FDR_0.05"].sum()))
print("\nTop 10 results:")
print(results[["feature", "median_malignant", "median_benign",
               "p_value", "p_adjusted_BH"]].head(10).to_string(index=False))
print(f"\nFull results saved to: {OUT / 'feature_comparison_results.csv'}")
