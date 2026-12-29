<div align="center">

# 🤖 Discord Bot Template

**Clone it, add your token, and have a modern Discord bot online in minutes.**

[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![discord.py 2.x](https://img.shields.io/badge/discord.py-2.x-5865F2?logo=discord&logoColor=white)](https://github.com/Rapptz/discord.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
![Code style: clean](https://img.shields.io/badge/Code%20style-clean-ff69b4)

[Preview](#-preview) •
[Features](#-features) •
[Quick Start](#-quick-start) •
[Discord Setup](#-discord-portal-setup) •
[Commands](#-commands) •
[New Cog](#-creating-a-new-cog)

</div>

---

## 📸 Preview

<div align="center">

![Console startup animation](https://placehold.co/800x400/1e1f22/5865F2?text=Console+Startup+Animation)

![Custom embeds](https://placehold.co/800x400/1e1f22/5865F2?text=Custom+Embeds)

</div>

## ✨ Features

- 🎨 **Rich console UI** – ASCII banner, animated cog loader, status panel and clean logs
- 🧩 **Modular cogs** – drop a file into `cogs/` and it loads automatically
- ⚡ **Slash commands** – 13 ready-to-use commands, synced on every start
- 💬 **Reusable embeds** – consistent success, error, info and warning messages
- 🛡️ **Safe moderation** – permission and role checks with clear error messages
- 👋 **Welcome and goodbye messages** – sent to your server's system messages channel
- 🪶 **Lightweight** – no database required

## 🚀 Quick Start

You need [Python 3.11+](https://www.python.org/downloads/), [Git](https://git-scm.com/downloads) and a bot token. No token yet? Do the [Discord Portal Setup](#-discord-portal-setup) first.

**1. Clone the repository**

```bash
git clone https://github.com/works-on-my-toaster/discord-bot-template.git
cd discord-bot-template
```

**2. Create and activate a virtual environment**

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux and macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

**4. Rename `.env.example` to `.env`**

Windows (PowerShell):

```powershell
Rename-Item .env.example .env
```

Linux and macOS:

```bash
mv .env.example .env
```

Open `.env` and fill in your values:

```env
DISCORD_TOKEN=YOUR_BOT_TOKEN
GUILD_ID=YOUR_GUILD_ID
```

| Variable | Required | Description |
| --- | :---: | --- |
| `DISCORD_TOKEN` | ✅ | Your bot token |
| `GUILD_ID` | ❌ | Your server ID. Commands sync only to this server. Leave it empty to sync them to every server. |

> [!TIP]
> To copy your server ID, enable **Developer Mode** in the Discord settings, then right-click your server and choose **Copy Server ID**.

**5. Start the bot**

```bash
python main.py
```

When the **● Online** panel appears, type `/ping` in your server. 🎉

## 🔧 Discord Portal Setup

1. Open the [Discord Developer Portal](https://discord.com/developers/applications) and create a **New Application**.
2. On the **Bot** page, click **Reset Token** and copy the token.
3. On the same page, enable the **Server Members Intent**.
4. On the **OAuth2** page, select the scopes `bot` and `applications.commands`.
5. Select these bot permissions: View Channels, Send Messages, Embed Links, Read Message History, Manage Messages, Kick Members, Ban Members and Timeout Members.
6. Open the generated URL and invite the bot to your server.

> [!IMPORTANT]
> The bot does not start without the **Server Members Intent**. Enable it under **Bot → Privileged Gateway Intents**. The Presence and Message Content intents are not needed.

> [!WARNING]
> Never share or commit your token. If it leaks, reset it in the Developer Portal right away.

## 📁 Project Structure

```text
discord-bot-template/
├── cogs/                 # Bot features, loaded automatically
│   ├── __init__.py
│   ├── general.py        # Info commands
│   ├── moderation.py     # Moderation commands
│   ├── fun.py            # Fun commands
│   └── events.py         # Ready, join and leave events
├── utils/
│   ├── __init__.py
│   └── embeds.py         # Reusable embeds
├── .env.example          # Example configuration
├── .gitignore
├── main.py               # Starts the bot and console UI
├── config.py             # Loads settings from .env
├── requirements.txt      # Dependencies
├── README.md
└── LICENSE
```

## 📋 Commands

| Command | Description | Required permission |
| --- | --- | --- |
| **General** | | |
| `/ping` | Display the bot latency | – |
| `/help` | Display all available commands | – |
| `/botinfo` | Display information about the bot | – |
| `/serverinfo` | Display information about the server | – |
| `/userinfo` | Display information about a user | – |
| **Moderation** | | |
| `/ban` | Ban a member | Ban Members |
| `/kick` | Kick a member | Kick Members |
| `/timeout` | Time out a member for up to 28 days | Timeout Members |
| `/untimeout` | Remove a member's timeout | Timeout Members |
| `/purge` | Delete up to 100 recent messages | Manage Messages |
| **Fun** | | |
| `/8ball` | Ask the magic 8-ball a question | – |
| `/coinflip` | Flip a coin | – |
| `/roll` | Roll a dice with 2 to 1000 sides | – |

For moderation commands, both you and the bot need the permission. To ban, kick or time out someone, the bot's role must also be above that member's highest role.

## 🧩 Creating a New Cog

<details>
<summary><b>Click to expand the tutorial</b></summary>

<br>

**1. Create the file `cogs/greetings.py`:**

```python
import discord
from discord import app_commands
from discord.ext import commands

from utils import embeds


class Greetings(commands.Cog):
    @app_commands.command(description="Say hello.")
    async def hello(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            embed=embeds.success(f"Hello, {interaction.user.mention}!")
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Greetings())
```

**2. Restart the bot.** The cog is loaded and `/hello` is synced automatically.

**3. Add more commands** as methods of the same class. Parameters become command options:

```python
@app_commands.command(description="Add two numbers.")
@app_commands.describe(first="First number", second="Second number")
async def add(self, interaction: discord.Interaction, first: int, second: int):
    await interaction.response.send_message(
        embed=embeds.info(f"{first} + {second} = **{first + second}**")
    )
```

**4. React to events** by adding a listener:

```python
@commands.Cog.listener()
async def on_member_update(self, before: discord.Member, after: discord.Member):
    if before.nick != after.nick:
        print(f"{after.name} changed their nickname")
```

See the [discord.py event reference](https://discordpy.readthedocs.io/en/stable/api.html#event-reference) for all events.

</details>

## 📄 License

Released under the [MIT License](LICENSE).
