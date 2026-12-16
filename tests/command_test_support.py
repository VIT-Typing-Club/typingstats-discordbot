import os
from types import SimpleNamespace
from unittest.mock import AsyncMock

os.environ.setdefault("DISCORD_TOKEN", "test-token")
os.environ.setdefault("DISCORD_CHANNEL_ID", "1")

from src import bot as bot_module


def command_callback(name):
    return bot_module.bot.get_command(name).callback


def make_context(**attributes):
    return SimpleNamespace(send=AsyncMock(), **attributes)
