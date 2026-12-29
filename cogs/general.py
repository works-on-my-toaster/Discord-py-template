import platform

import discord
from discord import app_commands
from discord.ext import commands

from utils import embeds


class General(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(description="Display the bot latency.")
    async def ping(self, interaction: discord.Interaction):
        latency = round(self.bot.latency * 1000)
        await interaction.response.send_message(
            embed=embeds.info(f"Latency: **{latency} ms**", title="🏓 Pong!")
        )

    @app_commands.command(description="Display all available commands.")
    async def help(self, interaction: discord.Interaction):
        command_list = "\n".join(
            f"`/{command.name}` – {command.description}"
            for command in self.bot.tree.get_commands(
                type=discord.AppCommandType.chat_input
            )
        )
        await interaction.response.send_message(
            embed=embeds.info(command_list, title="📖 Commands"), ephemeral=True
        )

    @app_commands.command(description="Display information about the bot.")
    async def botinfo(self, interaction: discord.Interaction):
        embed = embeds.info(title=f"🤖 {self.bot.user.name}")
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        embed.add_field(name="Servers", value=len(self.bot.guilds))
        embed.add_field(name="Python", value=platform.python_version())
        embed.add_field(name="discord.py", value=discord.__version__)
        await interaction.response.send_message(embed=embed)

    @app_commands.command(description="Display information about this server.")
    @app_commands.guild_only()
    async def serverinfo(self, interaction: discord.Interaction):
        guild = interaction.guild
        embed = embeds.info(title=f"🏠 {guild.name}")
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        embed.add_field(name="Owner", value=f"<@{guild.owner_id}>")
        embed.add_field(name="Members", value=guild.member_count)
        embed.add_field(name="Channels", value=len(guild.channels))
        embed.add_field(name="Roles", value=len(guild.roles))
        embed.add_field(
            name="Created", value=discord.utils.format_dt(guild.created_at, "D")
        )
        embed.set_footer(text=f"ID: {guild.id}")
        await interaction.response.send_message(embed=embed)

    @app_commands.command(description="Display information about a user.")
    @app_commands.describe(member="The user to look up (default: you)")
    @app_commands.guild_only()
    async def userinfo(
        self,
        interaction: discord.Interaction,
        member: discord.Member | None = None,
    ):
        member = member or interaction.user
        embed = embeds.info(member.mention, title=f"👤 {member.display_name}")
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.add_field(name="Username", value=member.name)
        embed.add_field(name="Top role", value=member.top_role.mention)
        embed.add_field(
            name="Account created",
            value=discord.utils.format_dt(member.created_at, "D"),
        )
        if member.joined_at:
            embed.add_field(
                name="Joined server",
                value=discord.utils.format_dt(member.joined_at, "D"),
            )
        embed.set_footer(text=f"ID: {member.id}")
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot):
    await bot.add_cog(General(bot))
