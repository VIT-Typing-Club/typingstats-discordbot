from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, patch

from tests.command_test_support import bot_module, command_callback, make_context


class SyncCommandTests(IsolatedAsyncioTestCase):
    async def test_sends_sync_result_embed(self):
        context = make_context(author=SimpleNamespace(id=42))
        result = {"synced": 1}
        embed = object()

        with (
            patch.object(
                bot_module,
                "sync_typegg_scores",
                new=AsyncMock(return_value=result),
            ) as sync_scores,
            patch.object(
                bot_module, "create_typegg_sync_embed", return_value=embed
            ) as build_embed,
        ):
            await command_callback("sync")(context)

        sync_scores.assert_awaited_once_with("42")
        build_embed.assert_called_once_with(result)
        context.send.assert_awaited_once_with(embed=embed)
