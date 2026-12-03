# 🤖 ربات قیمت ارزهای دیجیتال

یک ربات تلگرامی نوشتم با Python برای دریافت و نمایش قیمت ارزهای دیجیتال به تومان.

## ✨ امکانات

- 🟠 نمایش قیمت بیت‌کوین (Bitcoin)
- 💎 نمایش قیمت اتریوم (Ethereum)
- 💵 نمایش قیمت تتر (Tether)
- 📊 دریافت و نمایش آخرین قیمت‌ها

## 🛠 تکنولوژی‌ها

- Python
- python-telegram-bot
- Requests
- python-dotenv

## 🌐 منبع اطلاعات

برای دریافت اطلاعات و قیمت ارزهای دیجیتال، از API رایگان وب‌سایت [نرخ‌آرا](https://nerkhara.com/) استفاده کردم.

## 🚀 راه‌اندازی

ابتدا مخزن را دریافت کنید:

```bash
git clone https://github.com/noemadno/crypto-price-bot.git
cd crypto-price-bot
```

محیط مجازی ایجاد کنید:

```bash
python -m venv .venv
```

در ویندوز آن را فعال کنید:

```bash
.venv\Scripts\activate
```

کتابخانه‌های موردنیاز را نصب کنید:

```bash
pip install -r requirements.txt
```

یک فایل `.env` در مسیر اصلی پروژه ایجاد کرده و توکن ربات تلگرام را در آن قرار دهید:

```env
BOT_TOKEN=YOUR_BOT_TOKEN
```

ربات را اجرا کنید:

```bash
python bot.py
```

## 📌 دستورات

| دستور | توضیحات |
|---|---|
| `/prices` | نمایش قیمت ارزهای دیجیتال |