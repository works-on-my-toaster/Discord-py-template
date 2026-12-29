import random

import discord
from discord import app_commands
from discord.ext import commands

from utils import embeds

EIGHT_BALL_ANSWERS = [
    "Yes, definitely.",
    "Most likely.",
    "Without a doubt.",
    "Ask again later.",
    "I'm not sure yet.",
    "Don't count on it.",
    "Very doubtful.",
    "No.",
]


class Fun(commands.Cog):
    @app_commands.command(name="8ball", description="Ask the magic 8-ball a question.")
    @app_commands.describe(question="Your question")
    async def eight_ball(
        self,
        interaction: discord.Interaction,
        question: app_commands.Range[str, 1, 200],
    ):
        answer = random.choice(EIGHT_BALL_ANSWERS)
        await interaction.response.send_message(
            embed=embeds.info(
                f"**Question:** {question}\n**Answer:** {answer}",
                title="🎱 Magic 8-Ball",
            )
        )

    @app_commands.command(description="Flip a coin.")
    async def coinflip(self, interaction: discord.Interaction):
        result = random.choice(["Heads", "Tails"])
        await interaction.response.send_message(
            embed=embeds.info(f"**{result}!**", title="🪙 Coin Flip")
        )

    @app_commands.command(description="Roll a dice.")
    @app_commands.describe(sides="Number of sides (default: 6)")
    async def roll(
        self,
        interaction: discord.Interaction,
        sides: app_commands.Range[int, 2, 1000] = 6,
    ):
        result = random.randint(1, sides)
        await interaction.response.send_message(
            embed=embeds.info(f"You rolled **{result}** (1-{sides}).", title="🎲 Roll")
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Fun())
