import os
import discord

ADMIN_ROLE_ID = int(os.getenv("ADMIN_ROLE_ID"))


class RecruitmentButtons(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="✅ Akceptuj",
        style=discord.ButtonStyle.success
    )
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):

        if ADMIN_ROLE_ID not in [role.id for role in interaction.user.roles]:
            await interaction.response.send_message(
                "❌ Nie masz uprawnień.",
                ephemeral=True
            )
            return

        for item in self.children:
            item.disabled = True

        embed = interaction.message.embeds[0]
        embed.color = discord.Color.green()

        embed.add_field(
            name="📌 Status",
            value=f"✅ Zaakceptowane przez {interaction.user.mention}",
            inline=False
        )

        await interaction.message.edit(
            embed=embed,
            view=self
        )

        await interaction.response.send_message(
            "✅ Rekrutacja została zaakceptowana.",
            ephemeral=True
        )

    @discord.ui.button(
        label="❌ Odrzuć",
        style=discord.ButtonStyle.danger
    )
    async def reject(self, interaction: discord.Interaction, button: discord.ui.Button):

        if ADMIN_ROLE_ID not in [role.id for role in interaction.user.roles]:
            await interaction.response.send_message(
                "❌ Nie masz uprawnień.",
                ephemeral=True
            )
            return

        for item in self.children:
            item.disabled = True

        embed = interaction.message.embeds[0]
        embed.color = discord.Color.red()

        embed.add_field(
            name="📌 Status",
            value=f"❌ Odrzucone przez {interaction.user.mention}",
            inline=False
        )

        await interaction.message.edit(
            embed=embed,
            view=self
        )

        await interaction.response.send_message(
            "❌ Rekrutacja została odrzucona.",
            ephemeral=True
        )