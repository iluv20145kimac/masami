import os
import discord
import io
import requests
import base64
from discord import app_commands
from discord.ext import commands
from openai import AsyncOpenAI
from constants import BOT_DEVS, OPENAI_URL, API_KEY, MODEL, PROMPT, TEMPERATURE

client = AsyncOpenAI(
    base_url=OPENAI_URL,
    api_key=API_KEY,
)

class AI(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.conversation_history = {}

    async def get_chat_response(self, messages_payload):
        response = await client.chat.completions.create(
            model=MODEL,
            messages=messages_payload,
            temperature=TEMPERATURE
        )
        return response.choices[0].message.content

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author == self.bot.user:
            return
        if not self.bot.user.mentioned_in(message):
            return

        channel_id = message.channel.id
        user_id = message.author.id
        
        prompt_text = message.content.replace(f"<@{self.bot.user.id}>", "").strip()

        image_data_urls = []
        for attachment in message.attachments:
            if attachment.content_type and attachment.content_type.startswith('image/'):
                try:
                    img_bytes = await attachment.read()
                    b64_str = base64.b64encode(img_bytes).decode('utf-8')
                    image_data_urls.append(f"data:{attachment.content_type};base64,{b64_str}")
                except Exception as e:
                    print(f"Failed to process image: {e}")

        if channel_id not in self.conversation_history:
            self.conversation_history[channel_id] = []

        formatted_user_text = f"[{user_id}] {prompt_text}"
        if image_data_urls:
            content_payload = [{"type": "text", "text": formatted_user_text}]
            for url in image_data_urls:
                content_payload.append({"type": "image_url", "image_url": {"url": url}})
            message_entry = {"role": "user", "content": content_payload}
        else:
            message_entry = {"role": "user", "content": formatted_user_text}

        self.conversation_history[channel_id].append(message_entry)
        if len(self.conversation_history[channel_id]) > 10:
            self.conversation_history[channel_id] = self.conversation_history[channel_id][-10:]

        messages_payload = [{"role": "system", "content": PROMPT}]
        sanitized_history = []
        last_role = None
        for entry in self.conversation_history[channel_id]:
            current_role = entry["role"]
            current_content = entry["content"]
            if current_role == last_role:
                prev_content = sanitized_history[-1]["content"]
                if isinstance(prev_content, str):
                    prev_list = [{"type": "text", "text": prev_content}]
                else:
                    prev_list = list(prev_content)
                if isinstance(current_content, str):
                    curr_list = [{"type": "text", "text": current_content}]
                else:
                    curr_list = list(current_content)
                sanitized_history[-1]["content"] = prev_list + curr_list
            else:
                sanitized_history.append(dict(entry))
                last_role = current_role

        while sanitized_history and sanitized_history[0]["role"] != "user":
            sanitized_history.pop(0)

        messages_payload.extend(sanitized_history)

        async with message.channel.typing():
            ai_response = await self.get_chat_response(messages_payload)

        self.conversation_history[channel_id].append({"role": "assistant", "content": ai_response})
        if len(self.conversation_history[channel_id]) > 10:
            self.conversation_history[channel_id] = self.conversation_history[channel_id][-10:]

        await message.reply(ai_response)

async def setup(bot):
    await bot.add_cog(AI(bot))