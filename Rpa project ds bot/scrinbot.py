import requests
from PIL import ImageGrab
from io import BytesIO
import os
from dotenv import load_dotenv
import time
# загрузка .env для безопасности проекта
load_dotenv()
db_pass = os.getenv("url_discord")
url_ds = db_pass
url = "http://localhost:8080/api/getTask"
jsons2 = {
    "robotId": "robot_scrin"
}
while True:
    send = requests.post(url, json=jsons2, timeout=30)
    # проверка на задачи
    if send.status_code == 200:
        data = send.json()
        print("получен ответ",data)
        answer = data.get("answer")
        if answer == "null":
            print("задач нету, продолжаю отпровлять запросы")
            time.sleep(2.5)
        elif answer == "scrin":
            skrin = ImageGrab.grab()
            buffered = BytesIO()
            skrin.save(buffered, format="JPEG", quality=90)
            buffered.seek(0)
            print("Отправка файла в Discord")
            files = {
                "file": ("screenshot.jpg", buffered, "image/jpeg")
            }
            # отправка *.jpeg с 90% качества
            webhook_res = requests.post(url_ds, files=files, timeout=60)
            if webhook_res.status_code in [200, 204]:
                print("скрин отправлен")
            else:
                print(f"Ошибка верух: {webhook_res.status_code}, {webhook_res.text}")
