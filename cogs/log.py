import os
import discord
from discord import app_commands
from discord.ext import commands
import traceback
from constants import DEV_GUILD, LOG_CHANNEL, MESSAGE_LOG, BUG_CHANNEL

class log(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
    async def send_log(self, title: str, description: str, error: Exception = None):
        try:
            log_channel = self.bot.get_channel(LOG_CHANNEL)
            if not log_channel:
                log_channel = await self.bot.fetch_channel(LOG_CHANNEL)
            
            embed = discord.Embed(
                title=title,
                description=description,
                color=discord.Color.red() if error else discord.Color.blue()
            )
            
            if error:
                error_traceback = traceback.format_exc()
                embed.add_field(name="Error:", value=f"```{error_traceback[:1000]}```", inline=False)
            
            await log_channel.send(embed=embed)
        except Exception as e:
            print(f"ts so broken it cant send an error {e}")

    async def send_msglog(self, title: str, content: str, guild_name: str = None, channel_name: str = None, user_info: str = None):
        try:
            msglog_channel = self.bot.get_channel(MESSAGE_LOG)
            if not msglog_channel:
                msglog_channel = await self.bot.fetch_channel(MESSAGE_LOG)
            
            msgembed = discord.Embed(
                title=title,
                description=content,
                color=discord.Color.green()
            )
            
            if guild_name:
                msgembed.add_field(name="Server", value=guild_name, inline=True)
            if channel_name:
                msgembed.add_field(name="Channel", value=channel_name, inline=True)
            if user_info:
                msgembed.add_field(name="User", value=user_info, inline=True)
            
            await msglog_channel.send(embed=msgembed)
        except Exception as e:
            print(f"Failed to send a message log! {e}")

    async def send_bug(self, title: str, issue: str, userid: str = None, type: str = None):
        try:
            bug_channel = self.bot.get_channel(BUG_CHANNEL)
            if not bug_channel:
                bug_channel = await self.bot.fetch_channel(BUG_CHANNEL)
            
            bugreport = discord.Embed(
                title=title,
                description=issue,
                color=discord.Color.teal()
            )
            
            if userid:
                bugreport.add_field(name="User", value=userid, inline=True)

            if type:
                bugreport.add_field(name="Type", value=type, inline=True)
            
            await bug_channel.send(embed=bugreport)
        except Exception as e:
            print(f"bug report failed {e}")

async def setup(bot):
    await bot.add_cog(log(bot))

    # osu! is the best game ever! pls play it, osu is here, osu happy, unlike upppy, "upppy unavailable for now. upppy sad. upppy live on in our hearts." from the site, so play osu or else...