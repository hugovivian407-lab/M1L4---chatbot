
import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

ydl_options = {
    "format": "bestaudio/best",
    "quiet": True,
    "noplaylist": True
}

ffmpeg_options = {
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
    "options": "-vn"
}


@bot.event
async def on_ready():
    print("Bot conectado com sucesso!")
    print(bot.user)


@bot.command()
async def entrar(ctx):
    if ctx.author.voice:
        canal = ctx.author.voice.channel
        await canal.connect()
        await ctx.send("🎵 Entrei no canal de voz!")
    else:
        await ctx.send("Entre em um canal de voz primeiro!")


@bot.command()
async def sair(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("👋 Saí do canal!")
    else:
        await ctx.send("Não estou em um canal de voz!")


@bot.command()
async def tocar(ctx, *, pesquisa):
    if not ctx.author.voice:
        await ctx.send("Entre em um canal de voz primeiro!")
        return

    if not ctx.voice_client:
        await ctx.author.voice.channel.connect()

    voz = ctx.voice_client

    if voz.is_playing():
        voz.stop()

    await ctx.send("🔎 Procurando música...")

    try:
        loop = asyncio.get_running_loop()

        def buscar():
            with yt_dlp.YoutubeDL(ydl_options) as ydl:
                info = ydl.extract_info(
                    "ytsearch1:" + pesquisa,
                    download=False
                )
                return info["entries"][0]

        info = await loop.run_in_executor(None, buscar)

        url = info["url"]
        titulo = info["title"]

        fonte = discord.FFmpegPCMAudio(
            url,
            **ffmpeg_options
        )

        voz.play(fonte)

        await ctx.send("🎶 Tocando agora: **" + titulo + "**")

    except Exception as erro:
        await ctx.send("Erro ao tocar música: " + str(erro))


@bot.command()
async def pausar(ctx):
    voz = ctx.voice_client

    if voz and voz.is_playing():
        voz.pause()
        await ctx.send("⏸️ Música pausada!")
    else:
        await ctx.send("Não tem música tocando!")


@bot.command()
async def continuar(ctx):
    voz = ctx.voice_client

    if voz and voz.is_paused():
        voz.resume()
        await ctx.send("▶️ Música continuando!")
    else:
        await ctx.send("Não existe música pausada!")


@bot.command()
async def parar(ctx):
    voz = ctx.voice_client

    if voz:
        voz.stop()
        await ctx.send("⏹️ Música parada!")
    else:
        await ctx.send("Não estou conectado!")


@bot.command()
async def pular(ctx):
    voz = ctx.voice_client

    if voz and voz.is_playing():
        voz.stop()
        await ctx.send("⏭️ Música pulada!")
    else:
        await ctx.send("Não tem música tocando!")


@bot.command()
async def comandos(ctx):
    mensagem = """
🎵 **BOT DE MÚSICA**

!entrar - Entrar no canal de voz
!sair - Sair do canal
!tocar [nome] - Tocar música
!pausar - Pausar música
!continuar - Continuar música
!parar - Parar música
!pular - Pular música
!comandos - Mostrar comandos
"""
    await ctx.send(mensagem)


bot.run("seu token aqui")
