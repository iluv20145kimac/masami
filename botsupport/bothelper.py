import discord
from discord import app_commands
from dataclasses import dataclass

from constants import BOT_DEVS

@dataclass
class NotDev(app_commands.CheckFailure):
    message: str

def bot_dev_check():
    async def predicate(interaction: discord.Interaction) -> bool:
        if interaction.user.id in BOT_DEVS:
            return True
        raise NotDev("You are not a bot dev and cannot use this command, if you are hosting this ensure your ID is in BOT_DEVS!")
    return app_commands.check(predicate)
