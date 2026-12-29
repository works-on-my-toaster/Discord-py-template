from datetime import timedelta

import discord
from discord import app_commands
from discord.ext import commands

from utils import embeds

Reason = app_commands.Range[str, 1, 512]


def check_target(interaction: discord.Interaction, member: discord.Member):
    guild = interaction.guild
    moderator = interaction.user

    if member == moderator:
        raise app_commands.CheckFailure("You can't use this on yourself.")
    if member.id == guild.owner_id:
        raise app_commands.CheckFailure("You can't use this on the server owner.")
    if moderator.id != guild.owner_id and member.top_role >= moderator.top_role:
        raise app_commands.CheckFailure(
            "That member's top role is equal to or higher than yours."
        )
    if member.top_role >= guild.me.top_role:
        raise app_commands.CheckFailure(
            "That member's top role is equal to or higher than mine."
        )


class Moderation(commands.Cog):
    @app_commands.command(description="Ban a member from the server.")
    @app_commands.describe(member="The member to ban", reason="Reason for the ban")
    @app_commands.guild_only()
    @app_commands.default_permissions(ban_members=True)
    @app_commands.checks.has_permissions(ban_members=True)
    @app_commands.checks.bot_has_permissions(ban_members=True)
    async def ban(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: Reason = "No reason provided",
    ):
        check_target(interaction, member)
        await member.ban(reason=reason)
        await interaction.response.send_message(
            embed=embeds.success(f"Banned {member.mention}.\n**Reason:** {reason}")
        )

    @app_commands.command(description="Kick a member from the server.")
    @app_commands.describe(member="The member to kick", reason="Reason for the kick")
    @app_commands.guild_only()
    @app_commands.default_permissions(kick_members=True)
    @app_commands.checks.has_permissions(kick_members=True)
    @app_commands.checks.bot_has_permissions(kick_members=True)
    async def kick(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: Reason = "No reason provided",
    ):
        check_target(interaction, member)
        await member.kick(reason=reason)
        await interaction.response.send_message(
            embed=embeds.success(f"Kicked {member.mention}.\n**Reason:** {reason}")
        )

    @app_commands.command(description="Time out a member.")
    @app_commands.describe(
        member="The member to time out",
        minutes="Duration in minutes (max 40320 = 28 days)",
        reason="Reason for the timeout",
    )
    @app_commands.guild_only()
    @app_commands.default_permissions(moderate_members=True)
    @app_commands.checks.has_permissions(moderate_members=True)
    @app_commands.checks.bot_has_permissions(moderate_members=True)
    async def timeout(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        minutes: app_commands.Range[int, 1, 40320],
        reason: Reason = "No reason provided",
    ):
        check_target(interaction, member)
        await member.timeout(timedelta(minutes=minutes), reason=reason)
        await interaction.response.send_message(
            embed=embeds.success(
                f"Timed out {member.mention} for {minutes} minute(s).\n"
                f"**Reason:** {reason}"
            )
        )

    @app_commands.command(description="Remove a member's timeout.")
    @app_commands.describe(
        member="The member to remove the timeout from",
        reason="Reason for removing the timeout",
    )
    @app_commands.guild_only()
    @app_commands.default_permissions(moderate_members=True)
    @app_commands.checks.has_permissions(moderate_members=True)
    @app_commands.checks.bot_has_permissions(moderate_members=True)
    async def untimeout(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: Reason = "No reason provided",
    ):
        check_target(interaction, member)
        if not member.is_timed_out():
            await interaction.response.send_message(
                embed=embeds.warning(f"{member.mention} is not timed out."),
                ephemeral=True,
            )
            return
        await member.timeout(None, reason=reason)
        await interaction.response.send_message(
            embed=embeds.success(
                f"Removed the timeout from {member.mention}.\n**Reason:** {reason}"
            )
        )

    @app_commands.command(description="Delete recent messages in this channel.")
    @app_commands.describe(amount="Number of messages to delete (1-100)")
    @app_commands.guild_only()
    @app_commands.default_permissions(manage_messages=True)
    @app_commands.checks.has_permissions(manage_messages=True)
    @app_commands.checks.bot_has_permissions(
        manage_messages=True, read_message_history=True
    )
    async def purge(
        self,
        interaction: discord.Interaction,
        amount: app_commands.Range[int, 1, 100],
    ):
        await interaction.response.defer(ephemeral=True)
        deleted = await interaction.channel.purge(limit=amount)
        await interaction.followup.send(
            embed=embeds.success(f"Deleted {len(deleted)} message(s).")
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Moderation())
