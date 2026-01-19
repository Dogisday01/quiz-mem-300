import json

# Читаем вопросы
with open('questions-embedded.js', 'r', encoding='utf-8') as f:
    content = f.read()
    # Извлекаем JSON часть
    json_start = content.find('[')
    json_data = content[json_start:]
    questions = json.loads(json_data.rstrip(';'))

print(f"Total questions: {len(questions)}\n")

# Проверяем количество ответов в каждом вопросе
for i, q in enumerate(questions[:10], 1):
    print(f"Question {i}: {len(q['answers'])} answers")
    for j, a in enumerate(q['answers'], 1):
        print(f"  {j}. {a['text'][:50]}... (Correct: {a['isCorrect']})")
    print()

# Проверяем вопросы с менее чем 4 ответами
less_than_4 = [(i+1, len(q['answers'])) for i, q in enumerate(questions) if len(q['answers']) < 4]
if less_than_4:
    print(f"\nQuestions with less than 4 answers: {len(less_than_4)}")
    print(less_than_4[:20])

