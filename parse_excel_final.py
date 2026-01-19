
import pandas as pd
import json
import numpy as np

# File paths
INPUT_FILE = r'c:\Users\nurym\Quizlet task\Тест-МЭМ-300-вопрос- 2.xlsx'
OUTPUT_FILE = r'c:\Users\nurym\Quizlet task\questions-embedded.js'

def is_valid_text(value):
    if pd.isna(value):
        return False
    s = str(value).strip()
    return len(s) > 0

def parse_excel():
    print(f"Reading {INPUT_FILE}...")
    # Read without header initially to handle the structure manually if needed, 
    # but based on inspection, row 0 (index 0) is header-like but actual data starts later?
    # Actually, inspection showed Row 1 (index 1) had the first question "Укажите...".
    # And Row 0 had headers like "№ вопр.", "Вопрос", etc.
    # So header=0 is probably fine, but let's read as plain data to be safe with indices.
    
    df = pd.read_excel(INPUT_FILE, header=None)
    
    questions = []
    current_question = None
    
    # Iterate through rows starting from index 1 (skipping potential header row 0)
    # Inspection showed Row 1 is the first data row.
    
    failed_rows = 0
    
    for i in range(1, len(df)):
        row = df.iloc[i]
        
        # Column mapping based on inspection:
        # Col 1: Question text
        # Col 3: Answer text
        # Col 4: Is Correct? ("Да" / "Нет")
        
        col1_val = row[1] if 1 < len(row) else None
        col3_val = row[3] if 3 < len(row) else None
        col4_val = row[4] if 4 < len(row) else None
        
        question_text = str(col1_val).strip() if is_valid_text(col1_val) else None
        answer_text = str(col3_val).strip() if is_valid_text(col3_val) else None
        
        # Determine correctness
        is_correct = False
        if is_valid_text(col4_val):
            val_lower = str(col4_val).strip().lower()
            if val_lower == 'да' or val_lower == 'yes':
                is_correct = True
        
        # Case 1: New Question Row
        if question_text:
            # Save previous question if it exists
            if current_question:
                questions.append(current_question)
            
            # Start new question
            current_question = {
                "id": len(questions) + 1,
                "question": question_text,
                "answers": []
            }
            
            # IMPORTANT: The first answer is on the SAME row as the question.
            if answer_text:
                current_question["answers"].append({
                    "id": 1,
                    "text": answer_text,
                    "isCorrect": is_correct
                })
        
        # Case 2: Continuation (Answer Row)
        elif current_question and answer_text:
            # It's an answer for the current question
            current_question["answers"].append({
                "id": len(current_question["answers"]) + 1,
                "text": answer_text,
                "isCorrect": is_correct
            })
            
    # Append the last question
    if current_question:
        questions.append(current_question)
        
    print(f"Found {len(questions)} questions.")
    
    # Quick Validation
    if len(questions) > 0:
        print("First question sample:")
        print(json.dumps(questions[0], ensure_ascii=False, indent=2))
        
        # Check answer count for first few
        for idx, q in enumerate(questions[:5]):
            print(f"Q{idx+1}: {len(q['answers'])} answers")
            
    return questions

def save_to_js(questions):
    json_str = json.dumps(questions, ensure_ascii=False, indent=2)
    js_content = f"const QUESTIONS_DATA = {json_str};\n"
    
    # We will just print the first 1000 chars to verify before writing fully in the next step
    # or we can write to a temp file first.
    # The task asks to overwrite valid file, but let's be careful.
    # I'll write to the actual file as requested by the plan.
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(js_content)
    print(f"Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    try:
        data = parse_excel()
        save_to_js(data)
    except Exception as e:
        print(f"Error: {e}")
