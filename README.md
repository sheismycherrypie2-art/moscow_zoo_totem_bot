# Moscow Zoo Totem Bot

Telegram-бот-викторина «Какое у вас тотемное животное?» для учебного проекта Московского зоопарка.

## Что умеет бот

- запускается по `/start`;
- проводит пользователя по викторине;
- считает баллы по животным;
- показывает персональный результат с картинкой;
- рассказывает о программе опеки;
- даёт кнопку «Поделиться результатом»;
- даёт кнопку связи с сотрудником;
- может собрать отзыв;
- позволяет пройти викторину заново.

## Животные в викторине

- Ёж
- Лиса
- Филин
- Енот
- Капибара
- Манул

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Настройка

Скопируй пример env-файла:

```bash
cp .env.example .env
```

Заполни `.env`:

```env
BOT_TOKEN=токен
STAFF_CHAT_ID=
BOT_USERNAME=
```

`STAFF_CHAT_ID` можно не заполнять — тогда кнопка связи покажет демо-сообщение.

## Запуск

Из корня проекта:

```bash
python -m app.main
```

На Windows, если `python` не найден:

```powershell
py -m app.main
```

## Структура проекта

```text
moscow_zoo_totem_bot/
├── app/
│   ├── data/
│   │   ├── animals.py
│   │   └── quiz.py
│   ├── handlers/
│   │   ├── contact.py
│   │   ├── feedback.py
│   │   ├── menu.py
│   │   └── quiz.py
│   ├── keyboards/
│   │   └── common.py
│   ├── services/
│   │   └── quiz_service.py
│   ├── utils/
│   │   └── storage.py
│   ├── config.py
│   └── main.py
├── assets/
│   └── animals/
├── .env.example
├── requirements.txt
└── README.md
```

## Файл с вопросами
Файл:

```text
app/data/quiz.py
```

Каждый ответ добавляет баллы одному или нескольким животным.

Пример:

```python
{"text": "Сначала присматриваюсь, потом раскрываюсь", "scores": {"hedgehog": 3, "owl": 1}}
```

## Файл описания животных

Файл:

```text
app/data/animals.py
```

Там лежат название, эмодзи, картинка, описание результата и текст про опеку.
