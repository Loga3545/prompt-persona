# Prompt Persona

Веб-приложение для генерации system prompt под любую персону.
Введи роль, задачу и тон — получи готовый system prompt и протестируй его сразу в интерфейсе.

## Что умеет

- Генерирует детальный system prompt по трём параметрам: роль, задача, тон
- Позволяет сразу протестировать персону — написать сообщение и получить ответ
- Поддерживает 5 тонов общения: профессиональный, дружелюбный, краткий, формальный, неформальный

## Стек

- Python 3.12
- Streamlit — веб-интерфейс
- Groq API (llama-3.3-70b-versatile)

## Запуск

```bash
git clone https://github.com/ТВОЙ_НИКНЕЙМ/prompt-persona
cd prompt-persona
pip install -r requirements.txt
```

Добавь свой Groq API ключ в `config.py`:
```python
API_KEY = "gsk_..."
```

Запусти приложение:
```bash
streamlit run app.py
```

## Структура

```
prompt-persona/
├── app.py              # Streamlit интерфейс
├── config.py           # Groq клиент + generate_persona()
├── requirements.txt    # groq, streamlit
├── .gitignore          # config.py не попадает на GitHub
└── README.md

```

## Как это работает

1. Пользователь вводит роль, задачу и тон общения
2. Meta-промпт просит модель написать детальный system prompt
3. Сгенерированный system prompt используется для тестового диалога
4. Пользователь видит как персона отвечает на реальные вопросы

## Техники промптинга

- **Meta-prompting** — модель генерирует промпт для другой задачи
- **Persona-driven prompting** — детальная личность с характером и ограничениями
- **System prompt** — контролирует поведение модели на уровне разработчика

## Автор

Артём - обучаюсь на промпт-инженера с нуля.
Часть серии пет-проектов: [prompt-diary](https://github.com/ТВОЙ_НИКНЕЙМ/prompt-diary)
