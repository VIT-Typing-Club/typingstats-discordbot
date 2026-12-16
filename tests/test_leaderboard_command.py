from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, patch

from tests.command_test_support import bot_module, command_callback, make_context


class LeaderboardCommandTests(IsolatedAsyncioTestCase):
    async def test_sends_leaderboard_embed(self):
        context = make_context()
        data = {"leaderboard": [{"user": "player-1", "score": 100}]}
        embed = object()

        with (
            patch.object(
                bot_module, "get_daily_data", new=AsyncMock(return_value=data)
            ),
            patch.object(
                bot_module, "create_daily_leaderboard_embed", return_value=embed
            ) as build_embed,
        ):
            await command_callback("leaderboard")(context)

        build_embed.assert_called_once_with(data)
        context.send.assert_awaited_once_with(embed=embed)
