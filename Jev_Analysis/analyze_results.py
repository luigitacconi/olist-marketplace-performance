import pandas as pd
from pathlib import Path

FOLDER= Path(__file__).parent


def main():
    df = pd.read_csv(FOLDER / "jev_results.csv")
    valid = df[df["complaint_reason"].notna()]
    print(f"Classified: {len(valid)} / {len(df)} | Errors: {df["error"].notna().sum()}")
    print(f"Total cost: ${df['cost_usd'].sum():.5f} | Mean confidence: {valid['confidence'].mean():.3f}")
    summary = pd.DataFrame({
        "count": valid["complaint_reason"].value_counts(),
        "share_%": (valid["complaint_reason"].value_counts(normalize=True) * 100).round(1),
        "mean_confidence": valid.groupby("complaint_reason")["confidence"].mean().round(3),
    })
    print("\nOverall complaint reasons:")
    print(summary.to_string())
    counts = pd.crosstab(valid["before_delivery"], valid["complaint_reason"])
    shares = (pd.crosstab(valid["before_delivery"], valid["complaint_reason"], normalize="index") * 100).round(1)
    print("\nBy review timing (counts):")
    print(counts.to_string())
    print("\nBy review timing (%):")
    print(shares.to_string())
if __name__ == "__main__":
    main()