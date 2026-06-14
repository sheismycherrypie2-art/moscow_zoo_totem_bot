from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import CallbackQuery, Message

from app.keyboards.common import start_keyboard, back_keyboard

router = Router()

WELCOME_TEXT = (
    "Привет! Это бот-викторина Московского зоопарка 🐾\n\n"
    "Я помогу узнать твоё тотемное животное. Вопросы короткие. "
    "В конце покажу результат и расскажу, как можно поддержать животных через программу опеки.\n\n"
)

GUARDIANSHIP_TEXT = (
    "🧡 Программа опеки\n\n"
    "Опека - это способ помочь зоопарку заботиться о выбранном животном: "
    "поддерживать кормление, содержание, ветеринарный уход и комфортную среду.\n\n"
    "Это возможность помочь любимому животному или даже реализовать детскую "
    "мечту подружиться с настоящим диким зверем. Почётный статус опекуна "
    "позволяет круглый год навещать подопечного, быть в курсе событий его "
    "жизни и самочувствия.\n\n"
    "Участником программы может стать любой неравнодушный: и ребёнок, "
    "и большая корпорация. Поддержка опекунов помогает зоопарку улучшать "
    "условия для животных и повышать уровень их благополучия."
)


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(WELCOME_TEXT, reply_markup=start_keyboard())


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "Нажми «Начать викторину», отвечай на вопросы, а после результата можешь узнать про опеку, "
        "поделиться итогом, написать сотруднику или оставить отзыв.",
        reply_markup=start_keyboard(),
    )


@router.callback_query(lambda c: c.data == "menu:start")
async def cb_menu_start(callback: CallbackQuery) -> None:
    await callback.message.answer(WELCOME_TEXT, reply_markup=start_keyboard())
    await callback.answer()


@router.callback_query(lambda c: c.data == "info:guardianship")
async def cb_guardianship(callback: CallbackQuery) -> None:
    await callback.message.answer(GUARDIANSHIP_TEXT, reply_markup=back_keyboard())
    await callback.answer()
