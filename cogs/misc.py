import os
import discord
from discord import app_commands
from discord.ext import commands
from subprocess import call

from constants import BOT_DEVS

class misc(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="info", description="Show bot info")
    async def info(self, interaction: discord.Interaction):
        dpy_version = discord.__version__
        kernel = f"{os.uname().sysname} {os.uname().release}"

        await interaction.response.send_message(
            f"I am running discord.py {dpy_version}\nI am running on {kernel}\nI was made by <@1098183218798284891>",
            ephemeral=True
        )
    
    @app_commands.guild_only()
    @app_commands.default_permissions(moderate_members=True)
    @app_commands.command(name="speak")
    async def yap(self, interaction: discord.Interaction, message: app_commands.Range[str, 1, 1500]):
        channel = interaction.channel
        await channel.send(f"{message}\n [SYSTEM: fyi, this was sent by {interaction.user.mention}]")
        await interaction.response.send_message("ive sent the thing", ephemeral=True)

async def setup(bot):
    await bot.add_cog(misc(bot))