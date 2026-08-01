import os
from threading import Thread

import discord
from discord.ext import commands
from dotenv import load_dotenv

import web
from web import app
from views.buttons import RecruitmentButtons

# ==========================
# Wczytanie .env
# ==========================

load_dotenv()

TOKEN = os.getenv("TOKEN")

# ==========================
# Intents
# ==========================

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# ==========================
# Bot
# ==========================

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)

# Przekazanie bota do web.py
web.bot = bot

# ==========================
# Event - gotowość
# ==========================

@bot.event
async def on_ready():
    print(f"✅ Zalogowano jako {bot.user}")

    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="Panel WaterCraft GG"
        )
    )

# ==========================
# Slash Commands
# ==========================

@bot.tree.command(
    name="ping",
    description="Sprawdza czy bot działa"
)
async def ping(interaction: discord.Interaction):

    await interaction.response.send_message(
        "🏓 Pong!",
        ephemeral=True
    )

# ==========================
# Setup Hook
# ==========================

@bot.event
async def setup_hook():

    bot.add_view(RecruitmentButtons())

    await bot.tree.sync()

# ==========================
# Flask
# ==========================

def run_web():

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port
    )

Thread(
    target=run_web,
    daemon=True
).start()

# ==========================
# Start
# ==========================

bot.run(TOKEN)