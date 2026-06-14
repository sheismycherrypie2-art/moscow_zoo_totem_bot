from pathlib import Path

from aiogram import Bot, Router
from aiogram.types import CallbackQuery, FSInputFile

from app.config import Settings
from app.data.animals import ANIMALS
from app.data.quiz import QUESTIONS
from app.keyboards.common import question_keyboard, result_keyboard
from app.services.quiz_service import add_answer_scores, empty_scores, get_winner, progress_text
from app.utils.storage import get_state, reset_state

router = Router()


def build_question_text(question_index: int) -> str:
    question = QUESTIONS[question_index]
    return f"{progress_text(question_index)}\n\n{question['text']}"


async def send_question(callback: CallbackQuery, question_index: int) -> None:
    question = QUESTIONS[question_index]
    await callback.message.answer(
        build_question_text(question_index),
        reply_markup=question_keyboard(question_index, question["answers"]),
    )


@router.callback_query(lambda c: c.data == "quiz:start")
async def cb_quiz_start(callback: CallbackQuery) -> None:
    user_id = callback.from_user.id
    reset_state(user_id)
    state = get_state(user_id)
    state["scores"] = empty_scores()
    state["answers"] = []
    await callback.message.answer("Отлично, начинаем! Отвечай как чувствуешь, тут нет неправильных ответов 🐾")
    await send_question(callback, 0)
    await callback.answer()


@router.callback_query(lambda c: c.data and c.data.startswith("quiz:answer:"))
async def cb_quiz_answer(callback: CallbackQuery, bot: Bot, settings: Settings) -> None:
    user_id = callback.from_user.id
    _, _, raw_question_index, raw_answer_index = callback.data.split(":")
    question_index = int(raw_question_index)
    answer_index = int(raw_answer_index)

    state = get_state(user_id)
    if "scores" not in state:
        state["scores"] = empty_scores()
        state["answers"] = []

    answer_text = QUESTIONS[question_index]["answers"][answer_index]["text"]
    state["answers"].append(answer_text)
    state["scores"] = add_answer_scores(state["scores"], question_index, answer_index)

    next_question_index = question_index + 1
    if next_question_index < len(QUESTIONS):
        await send_question(callback, next_question_index)
    else:
        winner_id = get_winner(state["scores"])
        animal = ANIMALS[winner_id]
        state["result"] = winner_id

        result_text = (
            f"{animal['emoji']} Твоё тотемное животное — {animal['name']}!\n\n"
            f"{animal['description']}\n\n"
            f"🧡 {animal['guardian_text']}"
        )

        image_path = Path(animal["image"])
        if image_path.exists():
            await bot.send_photo(
                chat_id=callback.message.chat.id,
                photo=FSInputFile(image_path),
                caption=result_text,
                reply_markup=result_keyboard(settings.bot_username),
            )
        else:
            await callback.message.answer(result_text, reply_markup=result_keyboard(settings.bot_username))

    await callback.answer()
