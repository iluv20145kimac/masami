import os
import discord
from discord import app_commands
from discord.ext import commands
from subprocess import call
import sys

from constants import DEV_GUILD, BOT_DEVS
from botsupport.bothelper import bot_dev_check
class dev(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="restart", description="restarts for when theres some stupid error")
    @bot_dev_check()
    async def gvfbhfhferuhi(self, interaction: discord.Interaction):
        await interaction.response.send_message("doing the ultimate trick of turning it off and on again :fire:")
        await self.bot.close()


async def setup(bot):
    await bot.add_cog(dev(bot))