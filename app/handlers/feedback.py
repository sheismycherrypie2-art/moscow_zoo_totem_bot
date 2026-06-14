from aiogram import Router
from aiogram.types import CallbackQuery, Message

from app.keyboards.common import start_keyboard
from app.utils.storage import get_state

router = Router()


@router.callback_query(lambda c: c.data == "feedback:start")
async def cb_feedback_start(callback: CallbackQuery) -> None:
    state = get_state(callback.from_user.id)
    state["waiting_feedback"] = True
    await callback.message.answer(
        "Напиши одним сообщением, что понравилось или что улучшить в викторине. "
        "Я сохраню отзыв в памяти текущего запуска бота."
    )
    await callback.answer()


@router.message()
async def collect_feedback(message: Message) -> None:
    state = get_state(message.from_user.id)
    if not state.get("waiting_feedback"):
        return

    state["waiting_feedback"] = False
    state.setdefault("feedback", []).append(message.text)
    await message.answer("Спасибо за отзыв! Это поможет сделать викторину лучше 🧡", reply_markup=start_keyboard())
