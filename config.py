"""
╔══════════════════════════════════════════════════════════╗
║           PX DISCORD MANAGER — config.py                ║
║           Developer : pxdbg                             ║
║           GitHub    : Amar                              ║
╚══════════════════════════════════════════════════════════╝
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────
#  Bot Identity
# ─────────────────────────────────────────
BOT_NAME    = "PX Discord Manager"
BOT_VERSION = "1.0.0"
DEVELOPER   = "pxdbg"

# ─────────────────────────────────────────
#  Environment Variables
# ─────────────────────────────────────────
TOKEN  = os.getenv("DISCORD_TOKEN", "")
PREFIX = os.getenv("BOT_PREFIX", "!")

# ─────────────────────────────────────────
#  Channel Names
# ─────────────────────────────────────────
LOG_CHANNEL_NAME     = os.getenv("LOG_CHANNEL", "px-logs")
WELCOME_CHANNEL_NAME = os.getenv("WELCOME_CHANNEL", "welcome")

# ─────────────────────────────────────────
#  Embed Colors  (hex → int)
# ─────────────────────────────────────────
EMBED_COLOR   = 0x2B2D31   # Dark neutral — default
SUCCESS_COLOR = 0x00E5A0   # Cyber green
ERROR_COLOR   = 0xFF3B3B   # Cyber red
WARN_COLOR    = 0xFFB800   # Amber
