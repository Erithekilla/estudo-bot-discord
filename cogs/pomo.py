import discord
from discord.ext import commands
from discord import app_commands
import asyncio

ffmpeg_options = {"options": "-vn"}
alarme = "./alarme/alarme.mp3"

pomo_list = {}

class Pomo(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    @commands.hybrid_command(name="pomodoro", describe="vai um pomo aew?", aliases=["p"])
    @app_commands.describe(tempo="digite o tempo que deseja: ")
    async def pomodoro(self, ctx, *, tempo: int):
        utilizando = False
        userid = ctx.author.id

        if pomo_list.get(userid) == True:
            await ctx.send("Espere o tempo passar")
        else:
            pomo_list[userid] = True
            await ctx.send(f"Começando timer de {tempo}")
            await asyncio.sleep(tempo)
            pomo_list[userid] = False
            await ctx.send(f"{ctx.author.mention} Seu timer acabou!")

    @commands.hybrid_command(name="pomocall", describe="quer tomar um susto?", aliases=['pc'])
    @app_commands.describe(tempo="digite o tempo que deseja: ")
    async def pomocall(self, ctx, *, tempo: int):
        if not ctx.author.voice:
            await ctx.send(f"Entre em um canal de voz.", delete_after=10)
            return
        
        if not ctx.voice_client:
            channel = ctx.author.voice.channel
            await channel.connect()
            await ctx.send(f"Conectando!", delete_after=10)

        await asyncio.sleep(tempo)

        tocar = discord.FFmpegPCMAudio(alarme, **ffmpeg_options)
        ctx.voice_client.play(tocar)

async def setup(bot):
    await bot.add_cog(Pomo(bot))

