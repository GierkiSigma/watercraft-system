import os
import discord

from views.buttons import RecruitmentButtons


async def send_recruitment(bot, data):

    channel = bot.get_channel(int(os.getenv("LOG_CHANNEL_ID")))

    if channel is None:
        print("Nie znaleziono kanału logów!")
        return

    embed = discord.Embed(
        title="📋 Nowa rekrutacja",
        color=discord.Color.blue()
    )

    embed.add_field(
        name="👤 Nick Discord",
        value=data["discord"],
        inline=False
    )

    embed.add_field(
        name="🎮 Nick Minecraft",
        value=data["minecraft"],
        inline=False
    )

    embed.add_field(
        name="⭐ Ranga",
        value=data["rank"],
        inline=False
    )

    # WAŻNE - ukryte ID użytkownika
    embed.set_footer(
        text=f"USER_ID:{data['discord_id']}"
    )

    await channel.send(
        content=f"<@&{os.getenv('ADMIN_ROLE_ID')}>",
        embed=embed,
        view=RecruitmentButtons()
    )