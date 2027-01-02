import os
import discord
from typing import Literal
from discord import app_commands
from discord.ext import commands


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

    @app_commands.command(name="request", description="Report a bug, or submit a feature request!")
    async def bug(self, interaction: discord.Interaction, issue: app_commands.Range[str, 1, 1900], type: Literal["Bug", "Feature"]):
        log_cog = self.bot.get_cog("log")
        try:
            if log_cog:
                userid = interaction.user.name

                await log_cog.send_bug(
                    title="Bug report/Feature request",
                    issue=f"{issue}",
                    userid=userid,
                    type=f"{type}"
                )
            await interaction.response.send_message("Bug report has been sent!", ephemeral=True)
        except Exception as e:
            print(f"Uh oh: {e}")

    @app_commands.command(name="fixbug", description="fix any bug :)")
    async def fixbug(self, interaction: discord.Interaction):
        await interaction.response.send_message("🐛🐛🦟🪳🐞⚙️🛠️🪛")

    @app_commands.command(name="osu", description="osu!")
    async def su(self, interaction: discord.Interaction):
        await interaction.response.send_message("osu or else...")

    @app_commands.command(name="aay", description="say but no spell!")
    async def ay(self, interaction: discord.Interaction):
        await interaction.response.send_message("bro cant spell 💔")

    @app_commands.command(name="samtendo", description="for sam :3")
    async def heheheh(self, interaction: discord.Interaction):
        await interaction.response.send_message("Pretendo > Samtendo, Protarium > Samtendo")

    @app_commands.command(name="todd")
    async def todd(self, interaction: discord.Interaction):
        await interaction.response.send_message("vibe")

    @app_commands.command(name="token", description="sends the discord token")
    async def token(self, interaction: discord.Interaction):
        await interaction.response.send_message("My token is: ||no im not telling you go away we are smarter than that||")

    @app_commands.command(name="fotonic")
    async def fotonic(self, interaction: discord.Interaction):
        await interaction.response.send_message("femboy")



async def setup(bot):
    await bot.add_cog(misc(bot))