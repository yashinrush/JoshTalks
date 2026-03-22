import pandas as pd
import sys

files = {
    "Unique Words": r"c:\Users\ASUS\Desktop\joshtalks\Unique Words Data.xlsx",
    "Question 4": r"c:\Users\ASUS\Desktop\joshtalks\Question 4.xlsx",
    "FT Result": r"c:\Users\ASUS\Desktop\joshtalks\FT Result.xlsx",
    "FT Data": r"c:\Users\ASUS\Desktop\joshtalks\FT Data.xlsx"
}

with open(r"c:\Users\ASUS\Desktop\joshtalks\excel_info.txt", "w", encoding="utf-8") as f:
    for name, path in files.items():
        f.write(f"--- {name} ---\n")
        try:
            df = pd.read_excel(path)
            f.write(f"Shape: {df.shape}\n")
            f.write(f"Columns: {df.columns.tolist()}\n")
            f.write(df.head(2).to_string() + "\n")
        except Exception as e:
            f.write(f"Error reading {name}: {e}\n")
        f.write("\n")
