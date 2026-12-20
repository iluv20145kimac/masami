import os
import discord
from discord import app_commands
from discord.ext import commands

from constants import DEV_GUILD

@app_commands.guilds(discord.Object(id=DEV_GUILD))
class dev(commands.GroupCog):
    def __init(self, bot):
        self.bot = bot


    async def setup(bot):
        await bot.add_cog(dev(bot))