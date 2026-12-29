import os

from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

guild_id = os.getenv("GUILD_ID", "")
GUILD_ID = int(guild_id) if guild_id.isdecimal() else None
