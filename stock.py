import requests
import tkinter as tk
from datetime import datetime, timezone, timedelta

API_KEY = "OCNI2GEZJCGKEHT5"
TIMEZONE_OFFSET = 3  # твой часовой пояс UTC+3
UPDATE_INTERVAL = 20 * 60 * 1000  # 20 минут в миллисекундах для Tkinter

# Функция получения цены
def get_gold_price():
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "GOLD_SILVER_SPOT",
        "symbol": "XAU",
        "to_symbol": "USD",
        "apikey": API_KEY
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        price = data["price"]
        timestamp = data["timestamp"]

        # переводим в локальное время
        utc_dt = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        local_dt = utc_dt + timedelta(hours=TIMEZONE_OFFSET)

        # обновляем текст на окне
        price_label.config(text=f"Цена золота (USD): {price}")
        time_label.config(text=f"Время обновления: {local_dt.strftime('%Y-%m-%d %H:%M:%S')}")
    except Exception as e:
        price_label.config(text="Ошибка получения цены")
        time_label.config(text=str(e))

    # планируем следующее обновление
    root.after(UPDATE_INTERVAL, get_gold_price)

# Создаем окно
root = tk.Tk()
root.title("Цена золота (XAU/USD)")
root.geometry("350x150")

# Метки для отображения цены и времени
price_label = tk.Label(root, text="Загрузка...", font=("Arial", 16))
price_label.pack(pady=20)

time_label = tk.Label(root, text="", font=("Arial", 10))
time_label.pack()

# Запускаем первую проверку
get_gold_price()

# Запускаем GUI
root.mainloop()