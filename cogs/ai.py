import os
import discord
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


        async def setup(bot):
            await bot.add_cog(AI(bot))