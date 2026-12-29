import discord


def success(description: str, title: str = "✅ Success") -> discord.Embed:
    return discord.Embed(
        title=title, description=description, color=discord.Color.green()
    )


def error(description: str, title: str = "❌ Error") -> discord.Embed:
    return discord.Embed(
        title=title, description=description, color=discord.Color.red()
    )


def info(
    description: str | None = None, title: str = "ℹ️ Information"
) -> discord.Embed:
    return discord.Embed(
        title=title, description=description, color=discord.Color.blurple()
    )


def warning(description: str, title: str = "⚠️ Warning") -> discord.Embed:
    return discord.Embed(
        title=title, description=description, color=discord.Color.orange()
    )
