import os
import csv
import subprocess
from tqdm import tqdm
from pydriller import Repository


REPOS = {
    "retrofit": os.path.expanduser("~/cs202_lab4/repos/retrofit"),
    "okhttp": os.path.expanduser("~/cs202_lab4/repos/okhttp"),
    "guava": os.path.expanduser("~/cs202_lab4/repos/guava"),
}

OUTPUT_CSV = "diff_results.csv"

MAX_COMMITS_PER_REPO = 100 

def run_git_diff(repo_path, parent, commit, file_path, algorithm):
    """Run git diff with the chosen algorithm, ignoring whitespace & blank lines."""
    cmd = [
        "git", "-C", repo_path, "diff",
        f"--diff-algorithm={algorithm}",
        "-w", "-B",
        parent, commit, "--", file_path
    ]
    result = subprocess.run(cmd, capture_output=True)
    return result.stdout.decode("utf-8", errors="replace").strip()

def main():
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = [
            "repo", "commit", "parent", "old_path", "new_path",
            "commit_msg", "diff_myers", "diff_histogram", "discrepancy"
        ]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for repo_name, repo_path in REPOS.items():
            print(f"Processing repo: {repo_name}")
            count = 0
            for commit in tqdm(Repository(repo_path).traverse_commits()):
                if len(commit.parents) == 0:
                    continue  # skip root commit
                parent = commit.parents[0]

                for mod in commit.modified_files:
                    old_path = mod.old_path or ""
                    new_path = mod.new_path or ""
                    file_path = new_path if new_path else old_path
                    if not file_path:
                        continue

                    diff_myers = run_git_diff(repo_path, parent, commit.hash, file_path, "myers")
                    diff_hist = run_git_diff(repo_path, parent, commit.hash, file_path, "histogram")

                    discrepancy = "Yes" if diff_myers != diff_hist else "No"

                    writer.writerow({
                        "repo": repo_name,
                        "commit": commit.hash,
                        "parent": parent,
                        "old_path": old_path,
                        "new_path": new_path,
                        "commit_msg": commit.msg.replace("\n", " ")[:200],
                        "diff_myers": diff_myers,
                        "diff_histogram": diff_hist,
                        "discrepancy": discrepancy
                    })

                count += 1
                if MAX_COMMITS_PER_REPO and count >= MAX_COMMITS_PER_REPO:
                    break

    print(f"\n Done! Results saved to {OUTPUT_CSV}")

if __name__ == "__main__":
    main()

