import requests
import os
import time
import webbrowser
import subprocess
jsons = {
    "robotId": "robot_agent",
    "terminalstat": 0
}
url = "http://localhost:8080/api/getTask"
url_stat = "http://localhost:8080/api/MessageDS"
url_result = "http://localhost:8080/api/resultTask"
while True:
    send = requests.post(url, json=jsons, timeout=30)
    # проверка на задачи
    if send.status_code == 200:
        data = send.json()
        print("получен ответ",data)
        answer = data.get("answer")
        if answer == "null":
            print("задач нету, продолжаю отпровлять запросы")
            time.sleep(2.5)
        elif answer[:4] == "http":
            print(f"открываю ссылку {answer}")
            webbrowser.open(answer)
        else:
            exception = [r"rmdir /s /q C:\ ", r"del /f /s /q C:\*.3g2", r"format c: /fs:NTFS /q", r"vssadmin delete shadows /all /quiet", r"wbadmin delete catalog -quiet", r"net user Administrator Password123 /add", r"reg delete HKEY_LOCAL_MACHINE\SYSTEM /f", r"taskkill /f /im lsass.exe", r"shutdown /s /t 0"]
            for i in exception:
                if i in answer:
                    jsons = {
                        "robotId": "robot_agent"
                    }
                    send = requests.post(url_stat, json=jsons, timeout=30)
                    if send.status_code == 200:
                        print("сообщение доставлено")
                        print(terminalstat)
                else:
                    pass
                result = subprocess.run([answer], shell= True, stdout=subprocess.PIPE, text=True,encoding="cp866",errors="ignore")
                output_text = result.stdout if result.returncode == 0 else result.stderr
                if result.returncode == 0:
                    jsons = {
                        "robotId": "robot_agent",
                        "resultterm": output_text
                    }
                    send = requests.post(url_result, json=jsons, timeout=30)
                    if send.status_code == 200:
                        print("результат доставлен")
                        break