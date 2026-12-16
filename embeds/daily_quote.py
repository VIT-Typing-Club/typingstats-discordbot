import discord

MAX_QUOTE_LENGTH = 3800


def create_daily_quote_embed(quote: dict) -> discord.Embed:
    text = (quote.get("text") or "No quote available.").strip()
    source = quote.get("sourceTitle") or "Unknown source"
    difficulty = float(quote.get("difficulty", 0) or 0)
    quote_id = quote.get("quoteId")

    if len(text) > MAX_QUOTE_LENGTH:
        text = text[: MAX_QUOTE_LENGTH - 3] + "..."

    quoted_text = "\n> ".join(text.splitlines())
    if len(quoted_text) > MAX_QUOTE_LENGTH:
        quoted_text = quoted_text[: MAX_QUOTE_LENGTH - 3]
        quoted_text = quoted_text.rsplit("\n", 1)[0] + "..."

    now = discord.utils.utcnow()
    words = len(quoted_text.replace("\n> ", "\n").split())

    embed = discord.Embed(
        title="Daily Challenge",
        description=f"<t:{int(now.timestamp())}:D>\n\n> {quoted_text}",
        color=discord.Color.from_rgb(240, 185, 11),
    )

    embed.add_field(name="Source", value=source[:1024], inline=True)
    embed.add_field(name="Difficulty", value=f"{difficulty:.2f}", inline=True)
    embed.add_field(name="Length", value=f"{words} words", inline=True)

    footer = "VIT Typing Club"

    if quote_id:
        embed.url = f"https://typegg.io/solo/{quote_id}"
        footer += f"  ·  Quote ID: {quote_id}"

    embed.set_footer(text=footer)

    return embed