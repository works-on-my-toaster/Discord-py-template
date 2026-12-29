import asyncio
import logging
import math
import platform
import sys
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands
from pyfiglet import figlet_format
from rich.console import Console
from rich.logging import RichHandler
from rich.panel import Panel
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn
from rich.table import Table
from rich.text import Text

import config
from utils import embeds

BLURPLE = "#5865F2"

console = Console()
log = logging.getLogger("discord.bot")


class Bot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.members = True
        super().__init__(
            command_prefix=commands.when_mentioned,
            intents=intents,
            help_command=None,
        )
        self.cog_status = {}
        self.dashboard_shown = False
        self.tree.error(self.on_app_command_error)

    async def setup_hook(self):
        await self.load_cogs()
        with console.status("Syncing slash commands..."):
            await self.sync_commands()

    async def load_cogs(self):
        files = sorted((Path(__file__).parent / "cogs").glob("*.py"))
        names = [file.stem for file in files if file.stem != "__init__"]

        with Progress(
            SpinnerColumn(),
            TextColumn("{task.description}"),
            BarColumn(complete_style=BLURPLE),
            TextColumn("{task.completed}/{task.total}"),
            console=console,
            transient=True,
        ) as progress:
            task = progress.add_task("Loading cogs...", total=len(names))
            for name in names:
                progress.update(task, description=f"Loading {name}...")
                try:
                    await self.load_extension(f"cogs.{name}")
                    self.cog_status[name] = True
                except commands.ExtensionError:
                    self.cog_status[name] = False
                    log.exception("Failed to load cog: %s", name)
                await asyncio.sleep(0.2)
                progress.advance(task)

    async def sync_commands(self):
        guild = discord.Object(config.GUILD_ID) if config.GUILD_ID else None
        if guild:
            self.tree.copy_global_to(guild=guild)
        synced = await self.tree.sync(guild=guild)
        log.info("Synced %d slash commands", len(synced))

    async def on_ready(self):
        if not self.dashboard_shown:
            self.dashboard_shown = True
            self.show_dashboard()

    def show_dashboard(self):
        cogs = Table(title="Cogs", border_style=BLURPLE)
        cogs.add_column("Cog")
        cogs.add_column("Status")
        for name, loaded in self.cog_status.items():
            status = "[green]✔ Loaded[/]" if loaded else "[red]✘ Failed[/]"
            cogs.add_row(name, status)

        latency = "n/a"
        if math.isfinite(self.latency):
            latency = f"{round(self.latency * 1000)} ms"

        status = Table.grid(padding=(0, 2))
        status.add_row("Username", Text(str(self.user)))
        status.add_row("Bot ID", str(self.user.id))
        status.add_row("Servers", str(len(self.guilds)))
        status.add_row("Latency", latency)
        status.add_row("Python", platform.python_version())
        status.add_row("discord.py", discord.__version__)

        console.print(cogs)
        console.print(
            Panel(
                status,
                title="[bold green]● Online[/]",
                border_style=BLURPLE,
                expand=False,
            )
        )

    async def on_app_command_error(
        self,
        interaction: discord.Interaction,
        error: app_commands.AppCommandError,
    ):
        original = getattr(error, "original", error)
        if isinstance(error, app_commands.CheckFailure):
            message = str(error)
        elif isinstance(original, discord.Forbidden):
            message = "I don't have permission to do that."
        else:
            log.error("Command failed", exc_info=error)
            message = "Something went wrong. Please try again later."

        embed = embeds.error(message)
        if interaction.response.is_done():
            await interaction.followup.send(embed=embed, ephemeral=True)
        else:
            await interaction.response.send_message(embed=embed, ephemeral=True)


def setup_console():
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(
        level=logging.INFO,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(console=console, show_path=False)],
    )
    logging.getLogger("discord").setLevel(logging.WARNING)
    logging.getLogger("discord.client").setLevel(logging.ERROR)
    log.setLevel(logging.INFO)
    console.print(Text(figlet_format("DISCORD BOT", font="slant"), style=BLURPLE))


def main():
    setup_console()

    if not config.DISCORD_TOKEN:
        sys.exit("DISCORD_TOKEN is missing. Add it to your .env file.")

    try:
        Bot().run(config.DISCORD_TOKEN, log_handler=None)
    except discord.LoginFailure:
        sys.exit("Invalid DISCORD_TOKEN. Check your .env file.")
    except discord.PrivilegedIntentsRequired:
        sys.exit("Enable the Server Members Intent in the Developer Portal.")
    except discord.Forbidden:
        sys.exit("Could not sync commands. Check GUILD_ID and invite the bot.")


if __name__ == "__main__":
    main()
