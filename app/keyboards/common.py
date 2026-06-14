from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Начать викторину 🐾", callback_data="quiz:start")],
            [InlineKeyboardButton(text="Что такое опека?", callback_data="info:guardianship")],
        ]
    )


def question_keyboard(question_index: int, answers: list[dict]) -> InlineKeyboardMarkup:
    keyboard = []
    for answer_index, answer in enumerate(answers):
        keyboard.append(
            [InlineKeyboardButton(text=answer["text"], callback_data=f"quiz:answer:{question_index}:{answer_index}")]
        )
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def result_keyboard(bot_username: str | None = None) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text="Узнать про опеку 🧡", callback_data="info:guardianship")],
        [InlineKeyboardButton(text="Связаться с сотрудником", callback_data="contact:staff")],
        [InlineKeyboardButton(text="Оставить отзыв", callback_data="feedback:start")],
        [InlineKeyboardButton(text="Пройти ещё раз", callback_data="quiz:start")],
    ]
    if bot_username:
        rows.insert(
            1,
            [InlineKeyboardButton(text="Поделиться результатом", url=f"https://t.me/share/url?url=https://t.me/{bot_username}&text=Я прошёл викторину Московского зоопарка и узнал своё тотемное животное!")],
        )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def back_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="К викторине", callback_data="quiz:start")],
            [InlineKeyboardButton(text="В начало", callback_data="menu:start")],
        ]
    )
