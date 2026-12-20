import os
import asyncio
import discord
from discord.ext import commands

from constants import TOKEN, BOT_DEVS, DEV_GUILD, LOG_CHANNEL

intents = discord.Intents.default()
intents.message_content = True

# I don't want it to reply to everyone or role pings
allowed_mentions = discord.AllowedMentions(everyone=False, roles=False)

class Bot(commands.Bot):
    async def prep(self):
        await self.tree.sync()
        await self.tree.sync(guild=discord.Object(id=DEV_GUILD)) # ik this from when i was working on arukoru
        print("Bot commands have been synced!")

bot = Bot(intents=intents, allowed_mentions=allowed_mentions, command_prefix=commands.when_mentioned)

# I will do something like arukoru here for cogs as it is the only time i have worked with cogs

cog_list = [
    "cogs.dev",
    "cogs.ai",
    "cogs.log"
]


async def load_extensions():
    for cog in cog_list:
        await bot.load_extension(cog)
        print(f"Cog {cog} loaded!")

@bot.event 
async def on_ready():
    print(f"Logged in as {bot.user}")






async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)

asyncio.run(main())