from telegram import (
    Update,
    BotCommand,
    BotCommandScopeAllPrivateChats,
    BotCommandScopeAllGroupChats,
    BotCommandScopeAllChatAdministrators,
)
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from config import BOT_TOKEN
from crypto_api import get_crypto_prices


CRYPTO_COINS = ["btc", "eth", "usdt"]

CRYPTO_ICONS = {
    "btc": "🟠",
    "eth": "💎",
    "usdt": "💵",
}


async def set_commands(app):
    commands = [
        BotCommand("prices", "نمایش قیمت ارزهای دیجیتال")
    ]

    await app.bot.set_my_commands(
        commands,
        scope=BotCommandScopeAllPrivateChats(),
    )
    await app.bot.set_my_commands(
        commands,
        scope=BotCommandScopeAllGroupChats(),
    )
    await app.bot.set_my_commands(
        commands,
        scope=BotCommandScopeAllChatAdministrators(),
    )


async def show_prices(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prices = get_crypto_prices(CRYPTO_COINS)

    if not prices:
        await update.message.reply_text("خطا در دریافت قیمت‌ها!")
        return

    message = "قیمت ارزهای دیجیتال:\n\n"

    for coin_id, coin in prices.items():
        name = coin["name"]["fa"]
        icon = CRYPTO_ICONS.get(coin_id, "🪙")

        if coin_id == "usdt":
            toman_price = coin["price"]
        else:
            toman_price = coin["price_irt"]

        message += (
            f"{icon} {name}\n"
            f"💰 قیمت: {toman_price:,.0f} تومان\n\n"
        )

    await update.message.reply_text(message)


app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("prices", show_prices))

app.post_init = set_commands

print("Bot is running...")

app.run_polling()