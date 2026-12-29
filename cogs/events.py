import logging

import discord
from discord.ext import commands

from utils import embeds

log = logging.getLogger("discord.bot")


async def send_to_system_channel(guild: discord.Guild, embed: discord.Embed):
    channel = guild.system_channel
    if channel and channel.permissions_for(guild.me).is_superset(
        discord.Permissions(view_channel=True, send_messages=True, embed_links=True)
    ):
        await channel.send(embed=embed)


class Events(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        log.info("Logged in as %s", self.bot.user)

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        await send_to_system_channel(
            member.guild,
            embeds.info(f"Welcome to the server, {member.mention}!", title="👋 Welcome"),
        )

    @commands.Cog.listener()
    async def on_member_remove(self, member: discord.Member):
        await send_to_system_channel(
            member.guild,
            embeds.info(f"**{member.name}** left the server.", title="🚪 Goodbye"),
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Events(bot))
