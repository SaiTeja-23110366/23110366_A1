import pandas as pd

CSV_FILE = "diff_results.csv"

def classify_file(path):
    if not isinstance(path, str):
        return "other"
    path_lower = path.lower()
    if "test" in path_lower:
        return "test"
    elif path_lower.endswith(".java"):
        return "source_code"
    elif "readme" in path_lower:
        return "readme"
    elif "license" in path_lower:
        return "license"
    else:
        return "other"

def main():
    df = pd.read_csv(CSV_FILE)

    # add file_type column
    df["file_type"] = df["new_path"].fillna(df["old_path"]).apply(classify_file)

    # filter mismatches
    mismatches = df[df["discrepancy"] == "Yes"]

    # show first 5 mismatches
    print("=== Sample mismatches ===")
    print(mismatches[["repo", "commit", "new_path", "old_path", "file_type"]].head())

    # save a small sample to CSV for the report
    mismatches.head(10).to_csv("sample_mismatches.csv", index=False)

    print("\nSaved first 10 mismatches to sample_mismatches.csv")

if __name__ == "__main__":
    main()

