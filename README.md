<div align="center">

<a id="top"></a>

<img src="https://api.iconify.design/simple-icons/discord.svg?color=%235865F2" width="96" height="96" alt="Discord logo">

# Discord Bot Template

**Skip the boilerplate. Ship your Discord bot today.**<br>
A clean discord.py starter with slash commands, moderation and a console you'll enjoy looking at.

[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-5865F2?style=for-the-badge&logo=python&logoColor=white&labelColor=1e1f22)](https://www.python.org/downloads/)
[![discord.py 2.x](https://img.shields.io/badge/discord.py-2.x-5865F2?style=for-the-badge&logo=discord&logoColor=white&labelColor=1e1f22)](https://github.com/Rapptz/discord.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-5865F2?style=for-the-badge&labelColor=1e1f22)](LICENSE)
[![Use this template](https://img.shields.io/badge/Use_this-Template-2ea043?style=for-the-badge&logo=github&logoColor=white&labelColor=1e1f22)](https://github.com/works-on-my-toaster/Discord-py-template/generate)

**[Features](#features)** &nbsp;•&nbsp;
**[Quick Start](#quick-start)** &nbsp;•&nbsp;
**[Architecture](#architecture)** &nbsp;•&nbsp;
**[Commands](#commands)** &nbsp;•&nbsp;
**[Creating a Cog](#creating-a-cog)**

<br>

<table>
<tr>
<th align="left">
<img src="https://api.iconify.design/material-symbols/circle.svg?color=%23ff5f57" width="14" height="14" alt="">
<img src="https://api.iconify.design/material-symbols/circle.svg?color=%23febc2e" width="14" height="14" alt="">
<img src="https://api.iconify.design/material-symbols/circle.svg?color=%2328c840" width="14" height="14" alt="">
&nbsp; <code>python main.py</code>
</th>
</tr>
<tr>
<td>
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&duration=1800&pause=700&color=5865F2&background=0D1117&center=true&vCenter=true&width=760&height=220&lines=Loading+general...;Loading+moderation...;Synced+13+slash+commands;Online+and+ready" width="760" alt="Animated demo of the console startup">
</td>
</tr>
</table>

</div>

<details>
<summary><b>Show the full startup output</b></summary>

```text
    ____  _________ __________  ____  ____     ____  ____  ______
   / __ \/  _/ ___// ____/ __ \/ __ \/ __ \   / __ )/ __ \/_  __/
  / / / // / \__ \/ /   / / / / /_/ / / / /  / __  / / / / / /
 / /_/ // / ___/ / /___/ /_/ / _, _/ /_/ /  / /_/ / /_/ / / /
/_____/___//____/\____/\____/_/ |_/_____/  /_____/\____/ /_/

           INFO     Synced 13 slash commands
          Cogs
┌────────────┬──────────┐
│ Cog        │ Status   │
├────────────┼──────────┤
│ events     │ ✔ Loaded │
│ fun        │ ✔ Loaded │
│ general    │ ✔ Loaded │
│ moderation │ ✔ Loaded │
└────────────┴──────────┘
┌──────── ● Online ────────┐
│ Username    MyBot#1234   │
│ Bot ID      123456789012 │
│ Servers     1            │
│ Latency     42 ms        │
│ Python      3.12.10      │
│ discord.py  2.7.1        │
└──────────────────────────┘
```

</details>

<a id="features"></a>

## <img src="https://api.iconify.design/lucide/layers.svg?color=%235865F2" width="26" height="26" align="absmiddle" alt=""> Features

<table>
<tr>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/terminal.svg?color=%235865F2" width="20" height="20" align="absmiddle" alt=""> **Rich Console UI**

ASCII banner, animated cog loader, live status panel and readable logs.

</td>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/blocks.svg?color=%235865F2" width="20" height="20" align="absmiddle" alt=""> **Modular Cogs**

Drop a file into `cogs/` and it loads automatically. A broken cog never stops the rest.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/zap.svg?color=%235865F2" width="20" height="20" align="absmiddle" alt=""> **Slash Commands**

13 ready-to-use commands, synced with Discord on every start.

</td>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/palette.svg?color=%235865F2" width="20" height="20" align="absmiddle" alt=""> **Reusable Embeds**

One helper for consistent success, error, info and warning messages.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/feather.svg?color=%235865F2" width="20" height="20" align="absmiddle" alt=""> **Zero-Database Setup**

Nothing to host or migrate. Add your token to `.env` and start.

</td>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/shield-check.svg?color=%235865F2" width="20" height="20" align="absmiddle" alt=""> **Permission Handling**

Checks user permissions, bot permissions and role order, with clear error messages.

</td>
</tr>
</table>

<a id="quick-start"></a>

## <img src="https://api.iconify.design/lucide/rocket.svg?color=%235865F2" width="26" height="26" align="absmiddle" alt=""> Quick Start

#### 1. Create your own repository

Click **[Use this template](https://github.com/works-on-my-toaster/Discord-py-template/generate)**, choose a name and create the repository. You get your own copy with a clean Git history.

#### 2. Clone it

Replace `YOUR_USERNAME` and `YOUR_REPOSITORY` with your own:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

#### 3. Install the dependencies

You need [Python 3.11+](https://www.python.org/downloads/).

<details open>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
```

</details>

<details>
<summary><b>Linux and macOS</b></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

</details>

#### 4. Create the Discord bot

1. Open the [Discord Developer Portal](https://discord.com/developers/applications) and create a **New Application**.
2. On the **Bot** page, click **Reset Token** and copy the token.
3. On the **OAuth2** page, select the scopes `bot` and `applications.commands`.
4. Select these bot permissions: View Channels, Send Messages, Embed Links, Read Message History, Manage Messages, Kick Members, Ban Members and Timeout Members.
5. Open the generated URL and invite the bot to your server.

> [!IMPORTANT]
> Enable the **Server Members Intent** under **Bot > Privileged Gateway Intents**. The bot does not start without it. The Presence and Message Content intents are not needed.

#### 5. Add your settings to `.env`

```env
DISCORD_TOKEN=YOUR_BOT_TOKEN
GUILD_ID=YOUR_GUILD_ID
```

> [!TIP]
> `GUILD_ID` is your server ID. Turn on **Developer Mode** in the Discord settings, then right-click your server and choose **Copy Server ID**. Leave it empty to sync the commands to every server.

> [!WARNING]
> Never share or commit your token. If it leaks, reset it in the Developer Portal right away.

#### 6. Start the bot

```bash
python main.py
```

When the **Online** panel appears, type `/ping` in your server.

<a id="architecture"></a>

## <img src="https://api.iconify.design/lucide/workflow.svg?color=%235865F2" width="26" height="26" align="absmiddle" alt=""> Architecture

```mermaid
flowchart TB
    env[".env"] -->|settings| config["config.py"]
    config -->|token and server ID| main["main.py"]
    main -->|loads automatically| cogs

    subgraph cogs["cogs/"]
        direction TB
        general["general.py"]
        moderation["moderation.py"]
        fun["fun.py"]
        events["events.py"]
    end

    user(["Discord user"]) -->|slash command or event| cogs
    cogs -->|builds the reply| embeds["utils/embeds.py"]
    embeds -->|embed| reply(["Reply in Discord"])

    classDef core fill:#5865F2,stroke:#4752C4,color:#ffffff
    classDef cog fill:#2b2d31,stroke:#5865F2,color:#ffffff
    classDef discord fill:#248046,stroke:#1a6334,color:#ffffff
    class env,config,main,embeds core
    class general,moderation,fun,events cog
    class user,reply discord
```

<details>
<summary><b>Show the project structure</b></summary>

```text
Discord-py-template/
├── cogs/                 Bot features, loaded automatically
│   ├── __init__.py
│   ├── general.py        Info commands
│   ├── moderation.py     Moderation commands
│   ├── fun.py            Fun commands
│   └── events.py         Ready, join and leave events
├── utils/
│   ├── __init__.py
│   └── embeds.py         Reusable embeds
├── .env.example          Example configuration
├── .gitignore
├── main.py               Starts the bot and the console UI
├── config.py             Loads settings from .env
├── requirements.txt      Dependencies
├── README.md
└── LICENSE
```

</details>

<a id="commands"></a>

## <img src="https://api.iconify.design/lucide/square-slash.svg?color=%235865F2" width="26" height="26" align="absmiddle" alt=""> Commands

| Category | Command | Description | Required permission |
| :--- | :--- | :--- | :--- |
| **General** | `/ping` | Display the bot latency | None |
| | `/help` | Display all available commands | None |
| | `/botinfo` | Display information about the bot | None |
| | `/serverinfo` | Display information about the server | None |
| | `/userinfo` | Display information about a user | None |
| **Moderation** | `/ban` | Ban a member | Ban Members |
| | `/kick` | Kick a member | Kick Members |
| | `/timeout` | Time out a member for up to 28 days | Timeout Members |
| | `/untimeout` | Remove a member's timeout | Timeout Members |
| | `/purge` | Delete up to 100 recent messages | Manage Messages |
| **Fun** | `/8ball` | Ask the magic 8-ball a question | None |
| | `/coinflip` | Flip a coin | None |
| | `/roll` | Roll a dice with 2 to 1000 sides | None |

> [!NOTE]
> For moderation commands, both you and the bot need the permission. To act on a member, the bot's role must also be above that member's highest role.

<a id="creating-a-cog"></a>

## <img src="https://api.iconify.design/lucide/code.svg?color=%235865F2" width="26" height="26" align="absmiddle" alt=""> Creating a Cog

One file, one restart, one new command.

<details>
<summary><b>Show the complete example</b></summary>

<br>

**1.** Create the file `cogs/greetings.py` and paste this code:

```python
import discord
from discord import app_commands
from discord.ext import commands

from utils import embeds


class Greetings(commands.Cog):
    @app_commands.command(description="Say hello to someone.")
    @app_commands.describe(user="Who to greet (default: you)")
    async def hello(
        self,
        interaction: discord.Interaction,
        user: discord.User | None = None,
    ):
        user = user or interaction.user
        await interaction.response.send_message(
            embed=embeds.success(f"Hello, {user.mention}!", title="Greetings")
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Greetings())
```

**2.** Restart the bot with `python main.py`. The new cog appears in the startup table.

**3.** Type `/hello` in your server.

To add more commands, add more methods to the class. Function parameters become command options.

</details>

<a id="troubleshooting"></a>

## <img src="https://api.iconify.design/lucide/life-buoy.svg?color=%235865F2" width="26" height="26" align="absmiddle" alt=""> Troubleshooting

<details>
<summary><b>Show common problems and solutions</b></summary>

<br>

| Problem | Solution |
| :--- | :--- |
| `DISCORD_TOKEN is missing` | Make sure the file is named exactly `.env` and is in the same folder as `main.py`. |
| `Invalid DISCORD_TOKEN` | Reset the token in the Developer Portal and paste the new one into `.env`. |
| `Enable the Server Members Intent` | Turn it on under **Bot > Privileged Gateway Intents**. |
| `Could not sync commands` | Check `GUILD_ID` and make sure the bot was invited to that server. |
| A cog shows `Failed` | Read the error above the table. It names the file and line. |
| Slash commands don't appear | Restart Discord and check that the bot was invited with the `applications.commands` scope. |
| PowerShell blocks `Activate.ps1` | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then activate again. |

</details>

<br>

---

<div align="center">

<a id="support"></a>

<img src="https://api.iconify.design/lucide/star.svg?color=%235865F2" width="40" height="40" alt="">

## Support & Star

**Did this template save you time?** A star helps other developers find it.

[![Star this repository](https://img.shields.io/badge/Star_this_repository-5865F2?style=for-the-badge&logo=github&logoColor=white)](https://github.com/works-on-my-toaster/Discord-py-template)

[Report a bug](https://github.com/works-on-my-toaster/Discord-py-template/issues) &nbsp;•&nbsp;
[Request a feature](https://github.com/works-on-my-toaster/Discord-py-template/issues) &nbsp;•&nbsp;
[Contribute](https://github.com/works-on-my-toaster/Discord-py-template/pulls)

Released under the [MIT License](LICENSE) &nbsp;•&nbsp; [Back to top](#top)

</div>
