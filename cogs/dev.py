import os
import discord
import subprocess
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

    @app_commands.command(name="update", description="check for and install any updates")
    @bot_dev_check()
    async def update_bot(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        try:
            result = subprocess.run(['git', 'pull'], capture_output=True, text=True, timeout=30)
            if result.returncode == 0:
                if "Already up to date" in result.stdout:
                    await interaction.followup.send("The bot is running the latest commit that it could find!", ephemeral=True)
                else:
                    await interaction.followup.send(f"i did the think without breaking https://posifurg.dev/assets/fotonicimages/your_did_it.png \n```\n{result.stdout}\n```", ephemeral=True)
                    await self.bot.close()
            else:
                await interaction.followup.send(f"Uh oh, this is awkward! https://posifurg.dev/assets/fotonicimages/techsupport.png \n```\n{result.stderr}\n```", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"Uh oh, this is awkward, something went wrong: {e} \n https://posifurg.dev/assets/fotonicimages/techsupport.png", ephemeral=True)

async def setup(bot):
    await bot.add_cog(dev(bot))
    # osu! is the best game ever! pls play it, osu is here, osu happy, unlike upppy, "upppy unavailable for now. upppy sad. upppy live on in our hearts." from the site, so play osu or else...