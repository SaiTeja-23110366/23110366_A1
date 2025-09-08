import csv


INPUT_CSV_FILE = 'detailed_analysis.csv'
OUTPUT_CSV_FILE = 'final_report.csv'


rectified_rows = []

print(f" Reading from {INPUT_CSV_FILE} to rectify messages...")

with open(INPUT_CSV_FILE, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    

    for row in reader:

        llm_fix_type = row['LLM Inference (fix type)']
        filename = row['Filename']

        rectified_message = f"Fix ({llm_fix_type}): Corrected issue in file '{filename}'."

        row['Rectified Message'] = rectified_message
        rectified_rows.append(row)

print(f" Rectified {len(rectified_rows)} entries.")


with open(OUTPUT_CSV_FILE, 'w', newline='', encoding='utf-8') as f:

    fieldnames = rectified_rows[0].keys() if rectified_rows else []
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rectified_rows)

print(f" Final report with rectified messages saved to {OUTPUT_CSV_FILE}")
