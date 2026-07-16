from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    current_hour = datetime.now().hour

    if current_hour >= 11 and current_hour < 22:
        shop_status = "Відкрито"
    else:
        shop_status = "Закрито"

    return render_template("index.html", hour=current_hour, status=shop_status)
@app.route("/menu")
def menu():
    current_day = datetime.now().strftime("%A")

    items = {
        "Капучино": 80,
        "Лате": 85,
        "Еспресо": 60,
        "Чізкейк": 120,
        "Панкейки": 95
    }

    return render_template("menu.html", day=current_day, menu_items=items)
if __name__ == "__main__":
    app.run(debug=True)