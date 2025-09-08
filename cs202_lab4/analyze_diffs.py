import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "diff_results.csv"

def classify_file(path):
    if not path:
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


    df["file_type"] = df["new_path"].fillna(df["old_path"]).apply(classify_file)


    mismatches = df[df["discrepancy"] == "Yes"]

    print("=== Overall mismatch counts by repo ===")
    print(mismatches.groupby("repo").size())
    print()

    print("=== Mismatch counts by file type ===")
    print(mismatches["file_type"].value_counts())
    print()

    counts = mismatches["file_type"].value_counts()
    counts.plot(kind="bar", figsize=(8,5), title="Diff Algorithm Mismatches by File Type")
    plt.xlabel("File Type")
    plt.ylabel("Mismatch Count")
    plt.tight_layout()
    plt.savefig("mismatches_by_filetype.png")
    plt.show()

if __name__ == "__main__":
    main()

