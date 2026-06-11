управление пк с помощью дискорд бота

связь происходит: клиент -> дискорд сервера -> zrok -> ваш сервер -> робот агент, и обратно (исключение !scrin)

ТРЕБОВАНИЕ

1) python +3.10
pip install discord.py aiohttp python-dotenv wikipedia Pillow

2\) java +17, spring boot

3\) zrok +2.0.2 (про меньше чем 2.0.2 не знаю пробуйте на свой страх и риск) 

4\) git (желательно)

Быстрый старт

1\) копируйте репозиторий

git clone https://github.com/vivix993/Control-your-computer-via-a-Discord-bot

2\) Настройте файл ".env" в папке с python-агентом

в ".env" внесите:

&#x09;ulrzrok2=ссылка zrok

&#x09;url\_discord=ваш webhooks

&#x09;DISCORD\_TOKEN=дискорд токен

3) Запустите туннель "zrok"

подробнее https://zrok.io

4) Запустите spring boot сервер

