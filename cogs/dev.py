import os
import discord
from discord import app_commands
from discord.ext import commands
from subprocess import call

from constants import DEV_GUILD, BOT_DEVS
from botsupport.bothelper import bot_dev_check

class dev(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
# nothign ehre yet
async def setup(bot):
    await bot.add_cog(dev(bot))