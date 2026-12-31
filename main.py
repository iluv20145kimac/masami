import os
import asyncio
import discord
from discord.ext import commands

from constants import TOKEN, BOT_DEVS, DEV_GUILD, LOG_CHANNEL, VERSION

intents = discord.Intents.default()
intents.message_content = True

allowed_mentions = discord.AllowedMentions(everyone=False, roles=False)

class Bot(commands.Bot):
    async def prep(self):
        try:
            await self.tree.sync()
            print("Bot commands have been synced!")
        except Exception as e:
            print(f"Error in prep: {e}")
            import traceback
            traceback.print_exc()

bot = Bot(intents=intents, allowed_mentions=allowed_mentions, command_prefix=commands.when_mentioned, activity=discord.Game(name=f"Running version {VERSION}"))

# I will do something like arukoru here for cogs as it is the only time i have worked with cogs

cog_list = [
    "cogs.dev",
    "cogs.ai",
    "cogs.log",
    "cogs.misc"
]


async def load_extensions():
    for cog in cog_list:
        await bot.load_extension(cog)
        print(f"Cog {cog} loaded!")

@bot.event 
async def on_ready():
    await bot.prep()
    print(f"Logged in as {bot.user}")






async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)

asyncio.run(main())
# osu! is the best game ever! pls play it, osu is here, osu happy, unlike upppy, "upppy unavailable for now. upppy sad. upppy live on in our hearts." from the site, so play osu or else...