import pandas as pd
import os
import numpy as np
import torch
import sacrebleu
from radon.visitors import ComplexityVisitor
from radon.metrics import mi_visit
from radon.raw import analyze
from transformers import RobertaTokenizer, RobertaModel
from sklearn.metrics.pairwise import cosine_similarity
from tqdm import tqdm


def analyze_baseline_stats(df):
    """Computes and prints baseline descriptive statistics for the dataset."""
    
    pass 

def analyze_code_with_radon(source_code):
    """Analyzes a string of source code using radon and returns MI, CC, and LOC."""
   
    pass

def calculate_structural_metrics(df):
    """Applies radon analysis to the dataframe and calculates metric changes."""
  
    pass

def get_codebert_embedding(code, tokenizer, model):
    """Generates a CodeBERT embedding for a given piece of code."""

    pass

def calculate_similarity_metrics(df):
    """Calculates Semantic (CodeBERT) and Token (BLEU) similarity."""

    pass

def classify_and_agree(df):
    """
    Classifies fixes as Major/Minor based on similarity scores and checks for agreement.
    """
    print("\n--- Step 4: Classifying Fixes and Checking Agreement ---")
    
   
    semantic_threshold = 0.80
    token_threshold = 0.75
    
    print(f"Using Semantic Similarity threshold: {semantic_threshold} (>= is Minor)")
    print(f"Using Token Similarity threshold: {token_threshold} (>= is Minor)")


    if 'Semantic_Similarity' not in df.columns or 'Token_Similarity_Corpus' not in df.columns:
        print("Error: Similarity columns not found. Please run the previous step.")
        return df


    df['Semantic_Class'] = np.where(df['Semantic_Similarity'] >= semantic_threshold, 'Minor', 'Major')
    df['Token_Class'] = np.where(df['Token_Similarity_Corpus'] >= token_threshold, 'Minor', 'Major')
    

    df['Classes_Agree'] = np.where(df['Semantic_Class'] == df['Token_Class'], 'YES', 'NO')
    
    print("\nSuccessfully added classification and agreement columns.")
    
    print("\n--- Final Agreement Results ---")
    agreement_counts = df['Classes_Agree'].value_counts()
    print(agreement_counts.to_string())
    
    if 'YES' in agreement_counts and 'NO' in agreement_counts:
        agreement_rate = agreement_counts['YES'] / (agreement_counts['YES'] + agreement_counts['NO'])
        print(f"\nOverall agreement rate: {agreement_rate:.2%}")

    print("--- Step 4 Complete ---")
    return df



if __name__ == "__main__":
    

    input_filename = "lab3_similarity_metrics.csv"
  
    output_filename = "lab3_final_report.csv"
    
    try:
        df = pd.read_csv(input_filename)
        print(f"Successfully loaded '{input_filename}'.")
        

        df_final = classify_and_agree(df)
        

        df_final.to_csv(output_filename, index=False)
        print(f"\n Lab 3 complete! Your final report is saved as '{output_filename}'")
        print("\nThis file contains all the original data plus all the metrics calculated in this lab.")

    except FileNotFoundError:
        print(f"\nError: The file '{input_filename}' was not found.")
        print("Please ensure you successfully ran the previous step and the file was created.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")



