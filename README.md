# Rubino PRO starter

Persian RTL starter: responsive web dashboard, Telegram admin bot, SQLite/PostgreSQL-ready data layer, and a scheduled draft queue.

## Run
1. Install Docker Desktop.
2. Copy `.env.example` to `.env`; set strong `ADMIN_TOKEN` and `APP_SECRET`.
3. Add `TELEGRAM_BOT_TOKEN` and your numeric Telegram ID to `TELEGRAM_ADMIN_IDS`.
4. Run `docker compose up --build`.
5. Open http://localhost:8000 and sign in with `ADMIN_TOKEN`.

## Integration safety
Live Rubino publishing, comments, follower actions and analytics are intentionally not activated. Publicly available third-party client documentation describes methods for Rubino but does not establish an official supported API. Before enabling live operations, verify an authorized integration and its terms. Never send account passwords, OTP codes or session tokens to the bot.
