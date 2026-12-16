from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, MagicMock, patch

from tests.command_test_support import bot_module, command_callback, make_context


class DailyGraphCommandTests(IsolatedAsyncioTestCase):
    async def test_sends_user_graph(self):
        author = SimpleNamespace(id=42, display_name="Test User")
        database = object()
        context = make_context(author=author, bot=SimpleNamespace(db=database))
        scores = [{"score": 100}]
        embed = MagicMock()
        graph_file = object()

        with (
            patch.object(
                bot_module,
                "get_user_daily_scores",
                new=AsyncMock(return_value=scores),
            ) as get_scores,
            patch.object(
                bot_module,
                "create_daily_graph_embed",
                return_value=(embed, graph_file),
            ) as build_embed,
        ):
            await command_callback("daily_graph")(context)

        get_scores.assert_awaited_once_with(database, "42", days=None)
        build_embed.assert_called_once_with(author, scores)
        embed.set_footer.assert_called_once_with(
            text="VIT Typing Club • All Time"
        )
        context.send.assert_awaited_once_with(embed=embed, file=graph_file)
