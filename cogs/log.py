import os
import discord
from discord import app_commands
from discord.ext import commands

from constants import DEV_GUILD
from constants import LOG_CHANNEL

class log(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


async def setup(bot):
    await bot.add_cog(log(bot))
