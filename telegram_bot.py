import os
import random
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("rubino_fun_bot")

# متن‌های نمونه و قابل توسعه؛ برای تولید متن هوشمند می‌توان بعداً مدل زبانی مجاز افزود.
TOPICS = [
    ("زندگی روزمره", ["وقتی می‌گی فقط پنج دقیقه گوشی دستم می‌گیرم", "وقتی مهمون میاد و خونه هنوز در وضعیت آزمایشیه", "وقتی alarm رو خاموش می‌کنی و با اعتمادبه‌نفس می‌گی بیدارم"]),
    ("خانوادگی", ["مامان می‌گه چیزی نمی‌خوام، ولی سفره رو برای یک لشکر می‌چینه", "بابا کنترل تلویزیون رو گم می‌کنه و همه اعضای خانواده وارد عملیات می‌شن", "وقتی می‌گی سیرم و مادربزرگ می‌گه این که چیزی نشد"]),
    ("رفاقتی", ["دوستی که می‌گه پنج دقیقه دیگه می‌رسم و هنوز توی خونه‌ست", "وقتی دوستت می‌گه رازدارم و دو دقیقه بعد همه می‌دونن", "قرار می‌ذارین ورزش کنین و آخرش فقط درباره ورزش حرف می‌زنین"]),
    ("عاشقانه", ["وقتی می‌گه هرچی تو بگی و بعد هرچی می‌گی قبول نمی‌کنه", "وقتی پیام رو می‌بینی و برای جواب دادن جلسه اضطراری تشکیل می‌دی", "وقتی می‌گه من اصلاً حسود نیستم ولی همه جزئیات رو می‌دونه"]),
    ("اجتماعی", ["وقتی قیمت‌ها رو می‌بینی و ماشین‌حساب هم استعفا می‌ده", "وقتی اینترنت کند می‌شه و همه اعضای خونه کارشناس شبکه می‌شن", "وقتی می‌خوای صرفه‌جویی کنی و تخفیف می‌بینی"]),
]
CAPTIONS = [
    "فقط من این‌طوری‌ام یا شما هم همینین؟ 😂",
    "لطفاً اعتراف کنید چند نفر همین تجربه رو داشتن! 🤣",
    "زندگی خودش یه کمدیه؛ ما فقط بازیگریم! 😅",
    "این پست رو برای اون رفیقت بفرست که دقیقاً همین‌طوریه! 👀",
]
TAGS = "#طنز #خنده #کلیپ_خنده_دار #روبینو #سرگرمی #میم"

def make_post():
    category, ideas = random.choice(TOPICS)
    idea = random.choice(ideas)
    return f"😂 موضوع: {category}\n\n{idea}\n\n{random.choice(CAPTIONS)}\n\n{TAGS}"

def make_script():
    category, ideas = random.choice(TOPICS)
    idea = random.choice(ideas)
    return (
        f"🎬 سناریوی کلیپ کوتاه | {category}\n"
        f"موضوع: {idea}\n\n"
        "⏱ مدت پیشنهادی: ۱۵ تا ۲۵ ثانیه | قاب عمودی ۹:۱۶\n\n"
        "🎭 صحنه ۱ (۰ تا ۵ ثانیه): شخصیت با اعتمادبه‌نفس می‌گوید: «این بار همه‌چی طبق برنامه‌ست!»\n"
        "🎭 صحنه ۲ (۵ تا ۱۵ ثانیه): یک اتفاق غیرمنتظره دقیقاً خلاف برنامه رخ می‌دهد. مکث و نگاه مستقیم به دوربین.\n"
        "🎭 صحنه ۳ (۱۵ تا ۲۵ ثانیه): شخصیت خیلی جدی می‌گوید: «خب… برنامه از اول همین بود!» و تصویر با افکت خنده تمام می‌شود.\n\n"
        "📝 متن روی تصویر: «وقتی فکر می‌کنی اوضاع دست خودته 😂»\n"
        "🎵 صدا: افکت طنز کوتاه و مجاز یا صدای ضبط‌شده خودتان.\n"
        "📌 کپشن: " + random.choice(CAPTIONS) + "\n" + TAGS
    )

def menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("😂 ساخت پست خنده‌دار", callback_data="post")],
        [InlineKeyboardButton("🎬 ساخت سناریوی کلیپ", callback_data="clip")],
        [InlineKeyboardButton("ℹ️ راهنما", callback_data="help")],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! من دستیار محتوای طنز روبینو هستم 😄\n"
        "از دکمه‌های زیر برای ساخت پست و سناریوی کلیپ استفاده کن.",
        reply_markup=menu()
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "دستورها:\n/start نمایش منو\n/post ساخت پست طنز\n/clip ساخت سناریوی کلیپ\n"
        "\nتوجه: فعلاً سناریو و متن تولید می‌کنم؛ فایل ویدیویی MP4 و انتشار خودکار در روبینو در این نسخه فعال نیست."
    )

async def post_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(make_post(), reply_markup=menu())

async def clip_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(make_script(), reply_markup=menu())

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "post":
        await q.message.reply_text(make_post(), reply_markup=menu())
    elif q.data == "clip":
        await q.message.reply_text(make_script(), reply_markup=menu())
    else:
        await q.message.reply_text(
            "برای پست از «ساخت پست خنده‌دار» و برای ایده و دیالوگ کلیپ از «ساخت سناریوی کلیپ» استفاده کن.\n"
            "فعلاً ویدیوی MP4 نمی‌سازم و در روبینو چیزی منتشر نمی‌کنم.",
            reply_markup=menu()
        )

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("متغیر TELEGRAM_BOT_TOKEN تنظیم نشده است.")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("post", post_cmd))
    app.add_handler(CommandHandler("clip", clip_cmd))
    app.add_handler(CallbackQueryHandler(buttons))
    log.info("Bot is starting")
    app.run_polling()

if __name__ == "__main__":
    main()
