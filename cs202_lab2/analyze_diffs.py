import csv
from pydriller import Repository
from transformers import pipeline, logging


REPO_PATH = './flask'
INPUT_CSV_FILE = 'bug_fixing_commits.csv'
OUTPUT_CSV_FILE = 'detailed_analysis.csv'


logging.set_verbosity_error()

print("🧠 Loading the LLM (mamiksik/CommitPredictorT5)... This may take a moment.")
try:
    commit_classifier = pipeline('text2text-generation', model='mamiksik/CommitPredictorT5')
    print(" LLM loaded successfully.")
except Exception as e:
    print(f"Error loading LLM: {e}")
    print("Please ensure you have an internet connection and have installed 'transformers[torch]'.")
    exit()


with open(INPUT_CSV_FILE, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    commit_hashes = [row['Hash'] for row in reader]

analysis_results = []
repo = Repository(REPO_PATH, only_commits=commit_hashes)
total_commits = len(commit_hashes)

print(f" Analyzing {total_commits} commits in detail...")


for i, commit in enumerate(repo.traverse_commits()):
    
    
    if (i + 1) % 25 == 0:
        print(f"   Processing commit {i + 1} of {total_commits}...")

    llm_input = f"commit message: {commit.msg}"
    
  
    llm_output = commit_classifier(llm_input, max_new_tokens=10, clean_up_tokenization_spaces=True)[0]['generated_text']

    for modified_file in commit.modified_files:
        if modified_file.filename.endswith('.py'):
            file_data = {
                "Hash": commit.hash,
                "Message": commit.msg,
                "Filename": modified_file.filename,
                "Source Code (before)": modified_file.source_code_before if modified_file.source_code_before else "",
                "Source Code (current)": modified_file.source_code if modified_file.source_code else "",
                "Diff": modified_file.diff,
                "LLM Inference (fix type)": llm_output,
                "Rectified Message": ""
            }
            analysis_results.append(file_data)

print(f" Processed {len(analysis_results)} modified Python files.")

with open(OUTPUT_CSV_FILE, 'w', newline='', encoding='utf-8') as f:
    fieldnames = [
        "Hash", "Message", "Filename", "Source Code (before)", 
        "Source Code (current)", "Diff", "LLM Inference (fix type)", "Rectified Message"
    ]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(analysis_results)

print(f"Detailed analysis saved to {OUTPUT_CSV_FILE}")
