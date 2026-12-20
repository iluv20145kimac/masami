import os
import discord
from discord import app_commands
from discord.ext import commands
from subprocess import call

from constants import DEV_GUILD
from botsupport.bothelper import bot_dev_check
@app_commands.guilds(discord.Object(id=DEV_GUILD))
class dev(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @app_commands.command(name="pull", description="Pull changes from git")
    @bot_dev_check()
    async def pull_command(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        message = await interaction.followup.send(content="Pulling changes...")
        call(['git', 'pull'])
        await message.edit(content="I've pulled any changes and will restart.")
        await self.bot.close()

async def setup(bot):
    await bot.add_cog(dev(bot))