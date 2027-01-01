import os
import discord
import io
import requests
import base64
import sys
import traceback
from subprocess import call
from discord import app_commands
from discord.ext import commands
from openai import AsyncOpenAI
from PIL import Image
from constants import BOT_DEVS, OPENAI_URL, API_KEY, MODEL, PROMPT, TEMPERATURE

client = AsyncOpenAI(
    base_url=OPENAI_URL,
    api_key=API_KEY,
)

ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp", "image/gif", "image/avif"}
MAX_IMAGE_BYTES = 4 * 1024 * 1024

def shrink_image(img_bytes: bytes) -> tuple[bytes, str]:
    img = Image.open(io.BytesIO(img_bytes))
    img = img.convert("RGB")
    img.thumbnail((2048, 2048))
    out = io.BytesIO()
    img.save(out, format="JPEG", quality=85)
    return out.getvalue(), "image/jpeg"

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

        message_entry = None
        try:
            channel_id = message.channel.id
            user_id = message.author.id
            prompt_text = message.content.replace(f"<@{self.bot.user.id}>", "").strip()

            image_data_urls = []
            for attachment in message.attachments:
                if attachment.content_type not in ALLOWED_IMAGE_TYPES:
                    print(f"Skipping {attachment.filename}: unsupported type {attachment.content_type}")
                    continue
                try:
                    img_bytes = await attachment.read()
                    content_type = attachment.content_type
                    if len(img_bytes) > MAX_IMAGE_BYTES:
                        img_bytes, content_type = shrink_image(img_bytes)
                    b64_str = base64.b64encode(img_bytes).decode('utf-8')
                    image_data_urls.append(f"data:{content_type};base64,{b64_str}")
                except Exception as e:
                    print(f"Failed to process {attachment.filename}: {e}")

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

            log_cog = self.bot.get_cog("log")
            if log_cog:
                guild_name = message.guild.name if message.guild else "DM"
                channel_name = message.channel.name if hasattr(message.channel, 'name') else str(message.channel.id)
                user_info = f"{message.author.name} ({message.author.id})"

                # shorten the spam
                msg_content = prompt_text[:1000] if len(prompt_text) > 1000 else prompt_text

                # log the junk people send it
                await log_cog.send_msglog(
                    title="user message",
                    content=f"**input**\n{msg_content}",
                    guild_name=guild_name,
                    channel_name=channel_name,
                    user_info=user_info
                )

                # log whatever tf it sends
                reply_content = ai_response[:1000] if len(ai_response) > 1000 else ai_response
                await log_cog.send_msglog(
                    title="my reply",
                    content=f"**output:**\n{reply_content}",
                    guild_name=guild_name,
                    channel_name=channel_name
                )

        except Exception as e:
            if message_entry is not None and channel_id in self.conversation_history:
                self.conversation_history[channel_id] = [
                    entry for entry in self.conversation_history[channel_id]
                    if entry is not message_entry
                ]

            error_embed = discord.Embed(
                title="Uh oh, this is awkward",
                description="Welp, looks like something went wrong.",
                color=discord.Color.red()
            )
            await message.reply(embed=error_embed)

            # send to the log cog
            log_cog = self.bot.get_cog("log")
            if log_cog:
                await log_cog.send_log(
                    title="Uh oh",
                    description=f"Uh oh! Something happened in {message.channel.name} ({message.channel.id})\nUser: {message.author.name} ({message.author.id})",
                    error=e
                )
            else:
                print(f"i cant find the log cog, is it in cogs/log.py? {traceback.format_exc()}")
    @app_commands.command(name="trigger", description="oh god...")
    async def trigger(self, interaction: discord.Interaction):
        await interaction.response.defer()
        try:
            messages = []
            mesg_log = ""
            async for msg in interaction.channel.history(limit=15):
                if msg.author.bot or not msg.content: continue
                messages.append(f"{msg.author.display_name}: {msg.content}")
            messages.reverse()
            mesg_log = "\n".join(messages)
            if not mesg_log:
                await interaction.followup.send("uhm, theres like nothing here.")
                return
            messages_payload = [
                {"role": "system", "content": "please make a 1-2 sentence unhinged responce based on these messages. Only respond with 1, do not respond with more than one or options, make it extremely crazy."},
                {"role": "user", "content": mesg_log}
            ]
            log_cog = self.bot.get_cog("log")

            output = await self.get_chat_response(messages_payload)
            if log_cog:
                await log_cog.send_msglog(
                    title="Oop, I went crazy!",
                    content=f"**crazy message** \n{output}"
                )

            await interaction.followup.send(output[:2000])

        except Exception as e:
            print(f"Uh oh, this is awkward, something went wrong: {e}")
            await interaction.followup.send(f"Uh oh, this is awkward, something went wrong: {e}")
            await self.bot.close()
async def setup(bot):
    await bot.add_cog(AI(bot))
    # osu! is the best game ever! pls play it, osu is here, osu happy, unlike upppy, "upppy unavailable for now. upppy sad. upppy live on in our hearts." from the site, so play osu or else...