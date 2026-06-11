import discord
from discord.ext import commands
import aiohttp
import asyncio
import os
from dotenv import load_dotenv
# загрузка .env для безопасности проекта
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
urlqueue = "http://localhost:8080/api/postTask"
intents = discord.Intents.default()
intents.message_content = True
# бот будет запускатся если перед словом будет '!'
# также отключены команды помошники для нормальной роботы !help
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)
timeout = 10
openurl = None
command = None
jsons = {
    "robotId": "robot_ds",
    "command": command
}
@bot.event
async def on_ready():
    if not hasattr(bot, 'session') or bot.session is None:
        bot.session = aiohttp.ClientSession()
    print(f"Бот {bot.user} запущен и готов к работе")
@bot.command(name="start")
async def start(ctx):
    await ctx.send("привет с помощью этого бота ты сможешь автоматизировать свою рутину на пк с телефона")
@bot.command(name="scrin")
async def scrin(ctx):
    print("Отправляю запрос на скрин в очередь")
    print(urlqueue)
    command = "scrin"
    jsons = {
        "robotId": "robot_ds",
        "command": command
    }
    await ctx.send("команда отправлена роботу")
    try:
        async with bot.session.post(urlqueue, json=jsons, timeout=aiohttp.ClientTimeout(total=10)) as response:
            if response.status == 200:
                print("задача добавлена в очередь")
            else:
                print(f"ошибка: {response.status}")
                await ctx.send(f"ошибка: {response.status}")
    except Exception as e:
        print(f"Не удалось связаться с сервером: {e}")
        await ctx.send("Не удалось связаться с сервером очередей.")
@bot.command(name="help")
async def help(ctx):
        await ctx.send("доступные команды: \n!start - для начального сообщения \n!help - список всех команд\n!scrin - делает скрин экрана и отсылает его \n!terminal [команда или ссылка] - делает команду в терминале или открытие ссылок")
@bot.command(name="terminal")
async def terminal(ctx, *, words: str):
    await ctx.send("задача отправлена в очередь")
    print("задача отправлена в очередь")
    word = words[:4]
    if len(words) < 4:
        if word == "http":
            command = "open:", words
        else:
            command = words
    else:
        command = words
    jsons = {
        "robotId": "robot_ds",
        "command": command
    }
    try:
        async with bot.session.post(urlqueue, json=jsons, timeout=aiohttp.ClientTimeout(total=10)) as response:
            if response.status == 200:
                print("задача добавлена в очередь")
                await asyncio.sleep(2.5)
                async with bot.session.post("http://localhost:8080/api/MessageDS", json=jsons, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        for i in data:
                            if "1" in data[i]:
                                await ctx.send("в вашей команде есть запрещенные символы")
                            else:
                                async with bot.session.post("http://localhost:8080/api/resultTask", json={"robotId": "robot_ds"}, timeout=aiohttp.ClientTimeout(total=10)) as response:
                                    if response.status == 200:
                                        data = await response.json()
                                        a = 0
                                        while a <= 5:
                                            if data != "{'answer': null}":
                                                await ctx.send("команда выполнена результат: \n")
                                                await ctx.send(data)
                                                break
                                            else:
                                                pass
                                            a += 1
                                    else:
                                        await ctx.send("не удалась получить ответ")
                                        print("не удалась получить ответ")
            else:
                print(f"ошибка: {response.status}")
                await ctx.send(f"ошибка: {response.status}")
    except Exception as e:
        print(f"Не удалось связаться с сервером: {e}")
        await ctx.send("Не удалось связаться с сервером очередей.")
bot.run(TOKEN)