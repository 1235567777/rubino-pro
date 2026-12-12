import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from .config import BOT_TOKEN, ADMIN_IDS

async def main():
    if not BOT_TOKEN:
        print("Telegram bot disabled: TELEGRAM_BOT_TOKEN is empty.")
        return
    bot = Bot(BOT_TOKEN)
    dp = Dispatcher()
    keyboard = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="وضعیت پنل"), KeyboardButton(text="راهنمای اتصال")]], resize_keyboard=True)

    def allowed(m):
        return m.from_user and m.from_user.id in ADMIN_IDS

    @dp.message(CommandStart())
    async def start(m: Message):
        if not allowed(m):
            await m.answer("دسترسی ندارید.")
            return
        await m.answer("به Rubino PRO خوش آمدید.", reply_markup=keyboard)

    @dp.message()
    async def menu(m: Message):
        if not allowed(m):
            await m.answer("دسترسی ندارید.")
        elif m.text == "وضعیت پنل":
            await m.answer("ربات فعال است؛ اتصال زنده روبینو هنوز پیکربندی نشده.")
        else:
            await m.answer("برای اتصال فقط از API رسمی یا ارائه‌دهنده مجاز استفاده می‌کنیم. رمز، کد یک‌بارمصرف یا سشن را ارسال نکنید.")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
