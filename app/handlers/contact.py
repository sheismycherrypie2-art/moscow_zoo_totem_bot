from aiogram import Bot, Router
from aiogram.types import CallbackQuery

from app.config import Settings
from app.data.animals import ANIMALS
from app.utils.storage import get_state

router = Router()


@router.callback_query(lambda c: c.data == "contact:staff")
async def cb_contact_staff(callback: CallbackQuery, bot: Bot, settings: Settings) -> None:
    state = get_state(callback.from_user.id)
    result_id = state.get("result")

    if not result_id:
        await callback.message.answer("Сначала пройди викторину, чтобы я мог передать сотруднику твой результат 🐾")
        await callback.answer()
        return

    animal = ANIMALS[result_id]
    username = callback.from_user.username
    user_link = f"@{username}" if username else f"id {callback.from_user.id}"
    text_for_staff = (
        "Новая заявка по программе опеки\n\n"
        f"Пользователь: {user_link}\n"
        f"Результат викторины: {animal['emoji']} {animal['name']} — {animal['short']}\n\n"
        "Ответы пользователя:\n"
        + "\n".join(f"• {answer}" for answer in state.get("answers", []))
    )

    if settings.staff_chat_id:
        await bot.send_message(settings.staff_chat_id, text_for_staff)
        await callback.message.answer(
            "Я передал результат сотруднику зоопарка. Он сможет продолжить разговор уже с пониманием, "
            "какое животное тебе выпало 🧡"
        )
    else:
        await callback.message.answer(
            "В демо-режиме STAFF_CHAT_ID не заполнен, поэтому заявка не отправлена.\n\n"
            "Чтобы включить отправку сотруднику, добавь в .env строку:\n"
            "STAFF_CHAT_ID"
        )

    await callback.answer()
