
import pandas as pd

file_path = 'c:/Users/nurym/Quizlet task/Тест-МЭМ-300-вопрос- 2.xlsx'

try:
    df = pd.read_excel(file_path, header=None)
    print("Shape:", df.shape)
    print("\nFirst 5 rows:")
    print(df.head(5))
    



    with open('inspection_result.txt', 'w', encoding='utf-8') as f:
        f.write(f"Shape: {df.shape}\n")
        f.write("Scanning first 20 rows for non-null content:\n")
        for i in range(20):
            row = df.iloc[i]
            f.write(f"\nRow {i}:\n")
            for col_idx, val in enumerate(row):
                if pd.notna(val):
                    f.write(f"  Col {col_idx}: {val}\n")




except Exception as e:
    print(f"Error reading excel: {e}")
