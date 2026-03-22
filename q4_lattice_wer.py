import pandas as pd
import re

# We will implement a basic Levenshtein distance for Standard WER
def compute_wer(reference, hypothesis):
    # Splits strings into words
    r = reference.split()
    h = hypothesis.split()
    
    # Costs
    # d[i][j] = min(
    #     d[i-1][j] + 1 (deletion),
    #     d[i][j-1] + 1 (insertion),
    #     d[i-1][j-1] + (0 if matched else 1) (substitution)
    # )
    d = [[0] * (len(h) + 1) for _ in range(len(r) + 1)]
    
    for i in range(len(r) + 1): d[i][0] = i
    for j in range(len(h) + 1): d[0][j] = j
        
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            if r[i-1] == h[j-1]:
                cost = 0
            else:
                cost = 1
            d[i][j] = min(d[i-1][j] + 1,      # Deletion
                          d[i][j-1] + 1,      # Insertion
                          d[i-1][j-1] + cost) # Substitution
            
    return d[len(r)][len(h)] / len(r) if len(r) > 0 else 0

# --- Lattice Evaluation Approach (Simplified for this Script) ---
# To avoid penalizing a model when the reference is wrong, we trust model agreement.
# If >= 3 models agree on a word sequence that differs from the reference,
# we add it as an acceptable "Reference Variant" for the lattice.
# In a true lattice, this happens per bin. Here we do it per 
# segment using dynamic acceptable hypothesis generation.

def compute_lattice_wer(reference, models_outputs, hypothesis, threshold=3):
    r = reference.split()
    h = hypothesis.split()
    
    # Get bag of words frequencies across all models
    freq = {}
    for out in models_outputs:
        for w in str(out).split():
            freq[w] = freq.get(w, 0) + 1
            
    # Valid alternatives are words that appear in at least 'threshold' models OR are in reference
    valid_words = set(r)
    for w, count in freq.items():
        if count >= threshold:
            valid_words.add(w)
            
    # Modified Levenshtein
    d = [[0] * (len(h) + 1) for _ in range(len(r) + 1)]
    for i in range(len(r) + 1): d[i][0] = i
    for j in range(len(h) + 1): d[0][j] = j
        
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            if r[i-1] == h[j-1]:
                cost = 0
            elif h[j-1] in valid_words:
                # Lattice Trust! The word is valid in the consensus network
                cost = 0 
            else:
                cost = 1
                
            d[i][j] = min(d[i-1][j] + 1,      
                          d[i][j-1] + 1,      
                          d[i-1][j-1] + cost) 
            
    return d[len(r)][len(h)] / len(r) if len(r) > 0 else 0

# Process Q4
input_path = r"c:\Users\ASUS\Desktop\joshtalks\Question 4.xlsx"
df = pd.read_excel(input_path)

model_cols = ['Model H', 'Model i', 'Model k', 'Model l', 'Model m', 'Model n']
existing_models = [c for c in model_cols if c in df.columns]

results = {m: {'Standard WER': [], 'Lattice WER': []} for m in existing_models}

for idx, row in df.iterrows():
    ref = str(row['Human']).strip()
    
    # Get all outputs to build lattice alternatives
    outputs = [str(row[m]) for m in existing_models if not pd.isna(row[m])]
    
    for m in existing_models:
        hyp = str(row[m]).strip()
        if pd.isna(row[m]): continue
        
        # Standard WER
        std = compute_wer(ref, hyp)
        # Lattice WER
        lat = compute_lattice_wer(ref, outputs, hyp)
        
        results[m]['Standard WER'].append(std)
        results[m]['Lattice WER'].append(lat)

print("--- Q4 WER Evaluation Results ---")
for m in existing_models:
    avg_std = sum(results[m]['Standard WER']) / len(results[m]['Standard WER'])
    avg_lat = sum(results[m]['Lattice WER']) / len(results[m]['Lattice WER'])
    reduction = avg_std - avg_lat
    print(f"{m}:")
    print(f"  Standard WER: {avg_std*100:.2f}%")
    print(f"  Lattice WER:  {avg_lat*100:.2f}%")
    print(f"  Reduction:    {reduction*100:.2f}%\n")
