import csv
from pydriller import Repository


REPO_PATH = './flask' 


BUG_FIX_KEYWORDS = ['fix', 'bug', 'repair', 'resolve', 'patch', 'issue']


OUTPUT_CSV_FILE = 'bug_fixing_commits.csv'


bug_fixing_commits = []

print(f" Analyzing repository at {REPO_PATH}...")


for commit in Repository(REPO_PATH).traverse_commits():

    msg_lower = commit.msg.lower()
    if any(keyword in msg_lower for keyword in BUG_FIX_KEYWORDS):
        

        commit_data = {
            "Hash": commit.hash,
            "Message": commit.msg,
            "Hashes of parents": ', '.join(commit.parents),
            "Is a merge commit?": commit.merge,
            "List of modified files": ', '.join([file.filename for file in commit.modified_files])
        }
        bug_fixing_commits.append(commit_data)

print(f" Found {len(bug_fixing_commits)} potential bug-fixing commits.")


with open(OUTPUT_CSV_FILE, 'w', newline='', encoding='utf-8') as f:

    fieldnames = ["Hash", "Message", "Hashes of parents", "Is a merge commit?", "List of modified files"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(bug_fixing_commits)
print(f" Data saved to {OUTPUT_CSV_FILE}")
