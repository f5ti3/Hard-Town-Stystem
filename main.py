import discord
from discord.ext import commands
import yt_dlp
import asyncio

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

SONG = "ytsearch1:اسم الأغنية"

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.strip() == "ش":
        if not message.author.voice:
            await message.reply("لازم تدخل روم صوتي أولاً")
            return

        voice = discord.utils.get(
            bot.voice_clients,
            guild=message.guild
        )

        if voice is None:
            voice = await message.author.voice.channel.connect()
        elif not voice.is_connected():
            voice = await message.author.voice.channel.connect()
        elif voice.channel != message.author.voice.channel:
            await voice.move_to(message.author.voice.channel)

        if voice.is_playing():
            return

        ydl_opts = {
            "format": "bestaudio/best",
            "quiet": True,
            "noplaylist": True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = await asyncio.to_thread(
                ydl.extract_info, SONG, False
            )

        source = discord.FFmpegPCMAudio(
            info["url"],
            before_options="-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
            options="-vn"
        )

        voice.play(source)
        await message.reply("تم تشغيل الأغنية")

    elif message.content.strip() == "س":
        voice = discord.utils.get(
            bot.voice_clients,
            guild=message.guild
        )

        if voice and voice.is_playing():
            voice.stop()
            await message.reply("تم إيقاف الأغنية")

    await bot.process_commands(message)

bot.run("MTU3Nzg2MTAxMjgxMDM3NTE3MA.G02P48.plKK786lzpHAbTqAlLRq60hCGi3i0HWjb4JaD8")
