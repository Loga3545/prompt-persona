from groq import Groq

# 1. Получи бесплатный ключ на https://console.groq.com
# 2. Переименуй этот файл в config.py
# 3. Вставь свой ключ ниже

API_KEY = "gsk_..."
client = Groq(api_key=API_KEY)

def generate_persona(role, task, tone):
    prompt = f"""Ты эксперт по prompt engineering.
Создай детальный system prompt для персоны со следующими параметрами:

Роль: {role}
Задача: {task}
Тон общения: {tone}

System prompt должен содержать:
- Имя и роль персоны
- Опыт и экспертиза
- Стиль общения
- Ценности и подход к работе
- Ограничения — что персона не делает

Верни только текст system prompt, без пояснений."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content