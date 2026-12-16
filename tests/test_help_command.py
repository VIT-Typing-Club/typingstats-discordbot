from unittest import IsolatedAsyncioTestCase
from unittest.mock import patch

from tests.command_test_support import bot_module, command_callback, make_context


class HelpCommandTests(IsolatedAsyncioTestCase):
    async def test_sends_help_embed(self):
        context = make_context()
        embed = object()

        with patch.object(bot_module, "create_help_embed", return_value=embed):
            await command_callback("h")(context)

        context.send.assert_awaited_once_with(embed=embed)
