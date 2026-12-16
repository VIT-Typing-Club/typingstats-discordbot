from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, patch

from tests.command_test_support import bot_module, command_callback, make_context


class TopCommandTests(IsolatedAsyncioTestCase):
    async def test_sends_top_players_embed(self):
        database = object()
        context = make_context(bot=SimpleNamespace(db=database))
        players = [{"user": "player-1", "score": 100}]
        embed = object()

        with (
            patch.object(
                bot_module,
                "get_top_players",
                new=AsyncMock(return_value=players),
            ) as get_players,
            patch.object(bot_module, "create_top_embed", return_value=embed),
        ):
            await command_callback("top")(context, 5)

        get_players.assert_awaited_once_with(database, 5)
        context.send.assert_awaited_once_with(embed=embed)
