import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()
intents = discord.Intents.all()
bot = commands.Bot("p!",intents=intents)
intents.message_content = True
TOKEN = os.getenv('DISCORD_TOKEN')

@bot.event
async def on_ready():
    print(f"Iniciando {bot.user} | ID: {bot.user.id}")

    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            try:
                await bot.load_extension(f'cogs.{filename[:-3]}')
                print(f"Cog carregada: {filename}")
            except Exception as e:
                print(e)

    try:
        synced = await bot.tree.sync()
        print(f"Slash Commands: {len(synced)} Sincronizados!")
    except Exception as e:
        print(e)

    try:
        myAct = discord.Activity(name="test", type=discord.ActivityType.custom, state="Olá!")
        await bot.change_presence(status=discord.Status.idle, activity=myAct)
        print("Presença alterada.")
    except Exception as e:
        print(e)
    print(f"{bot.user} iniciado!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    if message.content == bot.user.mention:
        await message.channel.send(f"Ainda em construção! Espero poder te servir em breve :D")
    
    await bot.process_commands(message)

if __name__ == '__main__':
    bot.run(TOKEN)
