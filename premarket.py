from tradingview_screener import Query, Column
import requests
import os

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

_, df = (
    Query()
    .select(
        "name",
        "close",
        "premarket_change",
        "premarket_volume",
        "market_cap_basic"
    )
    .where(
        Column("close") > 1,
        Column("market_cap_basic") > 500_000_000,
        Column("premarket_volume") > 200_000,
        Column("premarket_change") > 5
    )
    .order_by("premarket_change", ascending=False)
    .limit(20)
    .get_scanner_data()
)

message = "🚨 PREMARKET SCANNER 🚨\n\n"

if df.empty:
    message += "לא נמצאו מניות שעומדות בקריטריונים היום."
else:
    for _, row in df.iterrows():
        ticker = row["name"]
        price = round(row["close"], 2)
        change = round(row["premarket_change"], 2)
        volume = int(row["premarket_volume"])
        market_cap = round(row["market_cap_basic"] / 1_000_000_000, 2)

        message += (
            f"📈 {ticker}\n"
            f"💲 Price: ${price}\n"
            f"🚀 Premarket: {change}%\n"
            f"📊 Premarket Volume: {volume:,}\n"
            f"🏢 Market Cap: {market_cap}B\n\n"
        )

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

response = requests.post(url, data={
    "chat_id": CHAT_ID,
    "text": message
})

print(response.json())