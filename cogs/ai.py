import os
import discord
import io
import requests
from discord import app_commands
from discord.ext import commands
from openai import AsyncOpenAI
from constants import BOT_DEVS, OPENAI_URL, API_KEY, MODEL, PROMPT

client = AsyncOpenAI(
    base_url=OPENAI_URL,
    api_key=API_KEY,
)

class AI(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def get_chat_response(self, messages):
        full_messages = [{"role": "system", "content": PROMPT}] + messages
        
        response = await client.chat.completions.create(
        model=MODEL,
        messages=full_messages,
        )
        
        return response.choices[0].message.content
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author == self.bot.user:
            return
        if not self.bot.user.mentioned_in(message):
            return

        user_message = message.content.replace(f"<@{self.bot.user.id}>", "").strip()
        messages = [{"role": "user", "content": f"[{message.author}] {user_message}" }]
        async with message.channel.typing():
            ai_response = await self.get_chat_response(messages)

        await message.reply(ai_response)

async def setup(bot):
    await bot.add_cog(AI(bot))