import discord
from discord.ext import commands
import aiohttp
import os
from dotenv import load_dotenv
import wikipedia
wikipedia.set_lang("ru")
# загрузка .env для безопасности проекта
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
db_pass = os.getenv("ulrzrok2")
urlqueue = db_pass
intents = discord.Intents.default()
intents.message_content = True
# бот будет запускатся если перед словом будет '!'
# также отключены команды помошники для нормальной роботы !help
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)
timeout = 10
jsons = {
    "robotId": "robot_ds",
    "command": "scrin"
}
jsons_getscrin = {
    "robotId": "robot_ds"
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
    await ctx.send("команда отправлена роботу")
    try:
        async with bot.session.get(urlqueue, params=jsons, timeout=aiohttp.ClientTimeout(total=10)) as response:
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
        await ctx.send("доступные команды: \n!start - для начального сообщения \n!help - список всех команд\n!scrin - делает скрин экрана и отсылает его \n!wiki [то что хотите найти] - чтение статей на вики (ru)")
# библиотека wikipedia может работать некоректно
# и может вызывать ошибки
@bot.command(name="wiki")
async def wiki(ctx,*, words: str):
    await ctx.send(f"производится поиск: {words}")
    try:
        summary = wikipedia.summary(words, sentences=3)
        await ctx.send(f"вот что нашел: \n{summary}")
    except wikipedia.exceptions.PageError:
        await  ctx.send("статья не найдена")
    except wikipedia.exceptions.DisambiguationError as e:
        await ctx.send("напишите статью более подробно, было найдено больше 1 статьи")
bot.run(TOKEN)