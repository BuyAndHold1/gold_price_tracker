import requests
import customtkinter as ctk
from datetime import datetime, timezone, timedelta

API_KEY = "OCNI2GEZJCGKEHT5"
TIMEZONE_OFFSET = 3  
UPDATE_INTERVAL = 20 * 60 * 1000 



ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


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

        
        utc_dt = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        local_dt = utc_dt + timedelta(hours=TIMEZONE_OFFSET)

        price_label.configure(text=f"Цена золота OZ(USD): {price}")
        time_label.configure(text=f"Время обновления: {local_dt.strftime('%Y-%m-%d %H:%M:%S')}")
    except Exception as e:
        price_label.configure(text="Ошибка получения цены")
        time_label.configure(text=str(e))

    
    root.after(UPDATE_INTERVAL, get_gold_price)


root = ctk.CTk()
root.title("Gold Tracker")
root.geometry("700x200")


title_label = ctk.CTkLabel(root, text="XAU / USD", font=("Roboto", 14, "bold"))
title_label.pack(pady=(20, 0))


price_label = ctk.CTkLabel(root, text="Загрузка...", font=("Roboto", 32, "bold"))
price_label.pack(pady=10)


time_label = ctk.CTkLabel(root, text="", font=("Roboto", 11), text_color="gray")
time_label.pack(pady=5)


update_button = ctk.CTkButton(root, text="Обновить сейчас", height=30, command=get_gold_price)
update_button.pack(pady=15)


get_gold_price()
root.mainloop()
root.mainloop()
