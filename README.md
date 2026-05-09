<div align="center">

```
██████╗ ██╗  ██╗    ██████╗ ██╗███████╗ ██████╗
██╔══██╗╚██╗██╔╝    ██╔══██╗██║██╔════╝██╔════╝
██████╔╝ ╚███╔╝     ██║  ██║██║███████╗██║
██╔═══╝  ██╔██╗     ██║  ██║██║╚════██║██║
██║     ██╔╝ ██╗    ██████╔╝██║███████║╚██████╗
╚═╝     ╚═╝  ╚═╝    ╚═════╝ ╚═╝╚══════╝ ╚═════╝
```

# PX Discord Manager

**A professional Discord bot for server management, moderation, logging, and automation.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![discord.py](https://img.shields.io/badge/discord.py-2.3.2%2B-5865F2?style=for-the-badge&logo=discord&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-00E5A0?style=for-the-badge)
![Developer](https://img.shields.io/badge/Developer-pxdbg-FF3B3B?style=for-the-badge)

</div>

---

## 📌 Overview

**PX Discord Manager** is a clean, safe, and modular Discord bot built with `discord.py`. It provides essential moderation tools, an automatic logging system, a welcome message system, and embed-based responses — all configurable through environment variables.

> Built by **pxdbg** · GitHub: **Amar**

---

## ✨ Features

| Category | Commands / Features |
|---|---|
| 🏓 General | `!ping`, `!help`, `!serverinfo`, `!userinfo` |
| 🛡️ Moderation | `!clear`, `!kick`, `!ban`, `!unban` |
| 📥 Welcome System | Auto welcome message on member join |
| 📋 Logging | Message delete, member join/leave, kick, ban, unban |
| 🎨 UI | Rich Discord embeds with cyber color palette |
| 🔐 Security | Token via `.env`, no hardcoded secrets |

---

## 📁 Project Structure

```
PX-Discord-Manager/
├── bot.py            # Main bot file — all commands and events
├── config.py         # Centralized configuration loaded from .env
├── requirements.txt  # Python dependencies
├── .env.example      # Template for environment variables
├── .gitignore        # Excludes .env and other sensitive files
└── README.md         # This file
```

---

## ⚙️ Setup — Windows PowerShell

### 1. Prerequisites
Make sure you have **Python 3.10+** installed.
```powershell
python --version
```

### 2. Clone the Repository
```powershell
git clone https://github.com/Amar/PX-Discord-Manager.git
cd PX-Discord-Manager
```

### 3. Create a Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

> If you get an execution policy error, run:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

### 4. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 5. Configure Environment Variables
```powershell
Copy-Item .env.example .env
notepad .env
```

Edit `.env` and fill in your values (see below).

### 6. Run the Bot
```powershell
python bot.py
```

---

## 🔑 Environment Variables (`.env` file)

Copy `.env.example` to `.env` and configure:

```env
# Your Discord bot token — get it from https://discord.com/developers/applications
DISCORD_TOKEN=your_bot_token_here

# Command prefix (default: !)
BOT_PREFIX=!

# Name of the channel where logs are posted
LOG_CHANNEL=px-logs

# Name of the channel where welcome messages are posted
WELCOME_CHANNEL=welcome
```

> ⚠️ **Never share or commit your `.env` file.** It is already listed in `.gitignore`.

---

## 🤖 Creating a Discord Bot Token

1. Go to [discord.com/developers/applications](https://discord.com/developers/applications)
2. Click **New Application** → give it a name
3. Go to **Bot** → click **Add Bot**
4. Under **Token**, click **Reset Token** and copy it
5. Paste it into your `.env` file as `DISCORD_TOKEN`
6. Under **Privileged Gateway Intents**, enable:
   - ✅ Server Members Intent
   - ✅ Message Content Intent

---

## 📨 Inviting the Bot to Your Server

In the Developer Portal:
1. Go to **OAuth2 → URL Generator**
2. Select scopes: `bot`
3. Select bot permissions:
   - Manage Messages
   - Kick Members
   - Ban Members
   - Read/Send Messages
   - Embed Links
   - View Audit Log
4. Copy the generated URL and open it in your browser

---

## 🛡️ Command Reference

### General
| Command | Description |
|---|---|
| `!ping` | Shows bot latency |
| `!help` | Displays all commands |
| `!serverinfo` | Shows server information |
| `!userinfo [@user]` | Shows user information |

### Moderation
| Command | Permission Required | Description |
|---|---|---|
| `!clear <1-100>` | Manage Messages | Deletes N messages in the channel |
| `!kick <@user> [reason]` | Kick Members | Kicks a member from the server |
| `!ban <@user> [reason]` | Ban Members | Bans a member from the server |
| `!unban <user#tag or ID>` | Ban Members | Unbans a user |

---

## 📋 Logging System

The bot automatically logs the following events to a channel named `px-logs` (configurable):

- 📥 Member joined
- 📤 Member left
- 🗑️ Message deleted
- 👢 Kick executed
- 🔨 Ban executed
- ✅ Unban executed

> Create a text channel named `px-logs` in your server (or change the name in `.env`).

---

## 👾 Welcome System

When a member joins, an embed welcome message is sent to the `welcome` channel (configurable via `.env`).

> Create a text channel named `welcome` in your server (or change the name in `.env`).

---

## 🔒 Security

- ✅ Bot token is loaded from `.env` — never hardcoded
- ✅ `.env` is excluded from Git via `.gitignore`
- ✅ Role hierarchy checks on kick/ban
- ✅ Permission checks on all moderation commands
- ✅ No malicious, spam, raid, or token-grabbing features

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

Made with precision by **pxdbg** · [GitHub: Amar](https://github.com/Amar)

</div>
