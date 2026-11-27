import json
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv('GEMINI_API_KEY')
)

print('Добро пожаловать в игру «Угадай животное»!')

while True:
    start = input('Напишите START, чтобы начать игру: ').strip().upper()
    if start == 'START':
        prompt = """
Придумай одно случайное животное и три запрещённых слова, которые нельзя использовать при его объяснении.
Запрещённые слова не должны быть однокоренными с названием животного и не должны слишком явно выдавать его.

Верни ответ строго в формате JSON без лишнего текста:
{
  "animal": "название животного",
  "forbidden_words": ["слово1", "слово2", "слово3"]
}
"""
        try:
            response = client.models.generate_content(
                model='gemini-3.5-flash',
                contents=prompt,
                config={
                    'response_mime_type': 'application/json',
                },
            )

            data = json.loads(response.text)
            animal = data.get('animal', 'Не удалось определить')
            forbidden_words = data.get('forbidden_words', [])

            print('\nЖивотное:', animal)
            print('Запрещённые слова:', ', '.join(forbidden_words))
        except Exception as e:
            print('Ошибка:', e)

        break
    else:
        print('Пожалуйста, напишите START для запуска игры.')
