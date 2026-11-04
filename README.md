# Digital AI Bot

Telegram sales bot for the **"Digital Product va AI 1.0"** online course: shows pricing, accepts payment receipts and gives access to a private group after admin approval.

> 🇺🇿 "Digital Product va AI 1.0" kursi uchun Telegram bot: tariflar, to'lov chekini qabul qilish va admin tasdiqlagach yopiq guruhga havola berish.

## Flow

1. `/start` → welcome message and main menu
2. **💰 Tariflar** → course pricing and payment details
3. User sends a payment receipt (photo or file)
4. Admin receives it with a **✅ Tasdiqlash** button
5. After approval the user gets the private group invite link

## Run

```bash
pip install -r requirements.txt
cp .env.example .env   # add your bot token and admin ID
python money.py
```

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Bot token from [@BotFather](https://t.me/BotFather) |
| `ADMIN_ID` | Telegram user ID that approves payments |

Built with Python and [aiogram 3](https://docs.aiogram.dev/).
