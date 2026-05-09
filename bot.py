"""
╔══════════════════════════════════════════════════════════╗
║           PX DISCORD MANAGER — bot.py                   ║
║           Developer : pxdbg                             ║
║           GitHub    : Amar                              ║
╚══════════════════════════════════════════════════════════╝
"""

import discord
from discord.ext import commands
import datetime
import asyncio
import os
from config import (
    TOKEN, PREFIX, LOG_CHANNEL_NAME, WELCOME_CHANNEL_NAME,
    EMBED_COLOR, SUCCESS_COLOR, ERROR_COLOR, WARN_COLOR,
    BOT_NAME, BOT_VERSION, DEVELOPER
)

# ─────────────────────────────────────────
#  Intents & Bot Setup
# ─────────────────────────────────────────
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.guilds = True
intents.bans = True

bot = commands.Bot(
    command_prefix=PREFIX,
    intents=intents,
    help_command=None,
    case_insensitive=True
)

# ─────────────────────────────────────────
#  Helper Utilities
# ─────────────────────────────────────────
def base_embed(title: str, description: str = "", color: int = EMBED_COLOR) -> discord.Embed:
    embed = discord.Embed(title=title, description=description, color=color)
    embed.set_footer(text=f"{BOT_NAME} v{BOT_VERSION} • {DEVELOPER}")
    embed.timestamp = datetime.datetime.utcnow()
    return embed


async def send_log(guild: discord.Guild, embed: discord.Embed):
    """Send an embed to the designated log channel if it exists."""
    log_channel = discord.utils.get(guild.text_channels, name=LOG_CHANNEL_NAME)
    if log_channel:
        try:
            await log_channel.send(embed=embed)
        except discord.Forbidden:
            pass


# ─────────────────────────────────────────
#  Events
# ─────────────────────────────────────────
@bot.event
async def on_ready():
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name=f"{PREFIX}help | {BOT_VERSION}"
        )
    )
    print(f"""
╔══════════════════════════════════════════════╗
║   {BOT_NAME:<42}║
║   Developer : {DEVELOPER:<36}║
║   Version   : {BOT_VERSION:<36}║
║   Prefix    : {PREFIX:<36}║
║   Guilds    : {len(bot.guilds):<36}║
╚══════════════════════════════════════════════╝
    """)


@bot.event
async def on_member_join(member: discord.Member):
    """Send a welcome message when a new member joins."""
    welcome_channel = discord.utils.get(member.guild.text_channels, name=WELCOME_CHANNEL_NAME)
    if not welcome_channel:
        return

    embed = base_embed(
        title="👾 Welcome!",
        description=(
            f"Hey {member.mention}, welcome to **{member.guild.name}**!\n\n"
            f"You're member **#{member.guild.member_count}**.\n"
            f"Make sure to read the rules and enjoy your stay."
        ),
        color=SUCCESS_COLOR
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="Account Created", value=f"<t:{int(member.created_at.timestamp())}:R>", inline=True)
    await welcome_channel.send(content=member.mention, embed=embed)

    log_embed = base_embed(
        title="📥 Member Joined",
        description=f"{member.mention} joined the server.",
        color=SUCCESS_COLOR
    )
    log_embed.add_field(name="User", value=str(member), inline=True)
    log_embed.add_field(name="ID", value=member.id, inline=True)
    log_embed.set_thumbnail(url=member.display_avatar.url)
    await send_log(member.guild, log_embed)


@bot.event
async def on_member_remove(member: discord.Member):
    """Log when a member leaves."""
    log_embed = base_embed(
        title="📤 Member Left",
        description=f"**{member}** has left the server.",
        color=WARN_COLOR
    )
    log_embed.add_field(name="User", value=str(member), inline=True)
    log_embed.add_field(name="ID", value=member.id, inline=True)
    await send_log(member.guild, log_embed)


@bot.event
async def on_message_delete(message: discord.Message):
    """Log deleted messages."""
    if message.author.bot:
        return
    log_embed = base_embed(
        title="🗑️ Message Deleted",
        description=f"A message by {message.author.mention} was deleted in {message.channel.mention}.",
        color=WARN_COLOR
    )
    log_embed.add_field(name="Content", value=message.content[:1024] or "*Empty*", inline=False)
    await send_log(message.guild, log_embed)


@bot.event
async def on_command_error(ctx: commands.Context, error):
    """Global error handler."""
    if isinstance(error, commands.MissingPermissions):
        embed = base_embed("🚫 Permission Denied", "You don't have permission to use this command.", ERROR_COLOR)
    elif isinstance(error, commands.BotMissingPermissions):
        embed = base_embed("🚫 Bot Permission Denied", "I don't have the required permissions.", ERROR_COLOR)
    elif isinstance(error, commands.MissingRequiredArgument):
        embed = base_embed("⚠️ Missing Argument", f"Usage: `{PREFIX}{ctx.command.name} {ctx.command.signature}`", WARN_COLOR)
    elif isinstance(error, commands.CommandNotFound):
        return
    elif isinstance(error, commands.BadArgument):
        embed = base_embed("⚠️ Bad Argument", str(error), WARN_COLOR)
    elif isinstance(error, commands.MemberNotFound):
        embed = base_embed("⚠️ Member Not Found", "I could not find that member.", WARN_COLOR)
    else:
        embed = base_embed("❌ Unknown Error", f"```{str(error)[:500]}```", ERROR_COLOR)
    await ctx.send(embed=embed, delete_after=8)


# ─────────────────────────────────────────
#  Commands — General
# ─────────────────────────────────────────
@bot.command(name="ping")
async def ping(ctx: commands.Context):
    """Check bot latency."""
    latency = round(bot.latency * 1000)
    color = SUCCESS_COLOR if latency < 100 else WARN_COLOR if latency < 200 else ERROR_COLOR
    embed = base_embed("🏓 Pong!", color=color)
    embed.add_field(name="Latency", value=f"`{latency}ms`", inline=True)
    embed.add_field(name="Status", value="`Online`", inline=True)
    await ctx.send(embed=embed)


@bot.command(name="help")
async def help_command(ctx: commands.Context):
    """Display all commands."""
    embed = base_embed(
        title=f"📖 {BOT_NAME} — Command Reference",
        description="All available commands with their usage.",
        color=EMBED_COLOR
    )
    embed.add_field(
        name="⚙️ General",
        value=(
            f"`{PREFIX}ping` — Bot latency\n"
            f"`{PREFIX}serverinfo` — Server information\n"
            f"`{PREFIX}userinfo [@user]` — User information\n"
            f"`{PREFIX}help` — This menu"
        ),
        inline=False
    )
    embed.add_field(
        name="🛡️ Moderation",
        value=(
            f"`{PREFIX}clear <amount>` — Delete messages\n"
            f"`{PREFIX}kick <@user> [reason]` — Kick a member\n"
            f"`{PREFIX}ban <@user> [reason]` — Ban a member\n"
            f"`{PREFIX}unban <user#tag>` — Unban a user"
        ),
        inline=False
    )
    embed.set_thumbnail(url=ctx.guild.icon.url if ctx.guild.icon else discord.embeds.EmptyEmbed)
    await ctx.send(embed=embed)


@bot.command(name="serverinfo")
async def server_info(ctx: commands.Context):
    """Display server information."""
    guild = ctx.guild
    embed = base_embed(title=f"🖥️ {guild.name}", color=EMBED_COLOR)

    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)

    embed.add_field(name="Owner", value=guild.owner.mention, inline=True)
    embed.add_field(name="Server ID", value=f"`{guild.id}`", inline=True)
    embed.add_field(name="Region", value=f"`{str(guild.preferred_locale)}`", inline=True)
    embed.add_field(name="Members", value=f"`{guild.member_count}`", inline=True)
    embed.add_field(name="Channels", value=f"`{len(guild.channels)}`", inline=True)
    embed.add_field(name="Roles", value=f"`{len(guild.roles)}`", inline=True)
    embed.add_field(name="Boosts", value=f"`{guild.premium_subscription_count}` (Tier {guild.premium_tier})", inline=True)
    embed.add_field(name="Created", value=f"<t:{int(guild.created_at.timestamp())}:R>", inline=True)
    embed.add_field(name="Verification", value=f"`{str(guild.verification_level).capitalize()}`", inline=True)

    await ctx.send(embed=embed)


@bot.command(name="userinfo")
async def user_info(ctx: commands.Context, member: discord.Member = None):
    """Display user information."""
    member = member or ctx.author
    roles = [r.mention for r in member.roles if r != ctx.guild.default_role]

    embed = base_embed(title=f"👤 {member}", color=EMBED_COLOR)
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="User ID", value=f"`{member.id}`", inline=True)
    embed.add_field(name="Nickname", value=f"`{member.display_name}`", inline=True)
    embed.add_field(name="Bot", value=f"`{member.bot}`", inline=True)
    embed.add_field(name="Account Created", value=f"<t:{int(member.created_at.timestamp())}:R>", inline=True)
    embed.add_field(name="Joined Server", value=f"<t:{int(member.joined_at.timestamp())}:R>", inline=True)
    embed.add_field(name="Top Role", value=member.top_role.mention, inline=True)
    if roles:
        embed.add_field(name=f"Roles ({len(roles)})", value=" ".join(roles[:10]), inline=False)

    await ctx.send(embed=embed)


# ─────────────────────────────────────────
#  Commands — Moderation
# ─────────────────────────────────────────
@bot.command(name="clear")
@commands.has_permissions(manage_messages=True)
@commands.bot_has_permissions(manage_messages=True)
async def clear(ctx: commands.Context, amount: int):
    """Clear a specified number of messages (1–100)."""
    if not 1 <= amount <= 100:
        embed = base_embed("⚠️ Invalid Amount", "Please provide a number between **1** and **100**.", WARN_COLOR)
        return await ctx.send(embed=embed, delete_after=5)

    await ctx.message.delete()
    deleted = await ctx.channel.purge(limit=amount)
    embed = base_embed("🧹 Messages Cleared", f"Successfully deleted **{len(deleted)}** messages.", SUCCESS_COLOR)
    msg = await ctx.send(embed=embed)
    await asyncio.sleep(4)
    await msg.delete()

    log_embed = base_embed(
        title="🧹 Purge",
        description=f"{ctx.author.mention} cleared **{len(deleted)}** messages in {ctx.channel.mention}.",
        color=WARN_COLOR
    )
    await send_log(ctx.guild, log_embed)


@bot.command(name="kick")
@commands.has_permissions(kick_members=True)
@commands.bot_has_permissions(kick_members=True)
async def kick(ctx: commands.Context, member: discord.Member, *, reason: str = "No reason provided."):
    """Kick a member from the server."""
    if member == ctx.author:
        return await ctx.send(embed=base_embed("⚠️ Error", "You cannot kick yourself.", WARN_COLOR))
    if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
        return await ctx.send(embed=base_embed("🚫 Hierarchy Error", "You cannot kick someone with an equal or higher role.", ERROR_COLOR))

    await member.kick(reason=reason)
    embed = base_embed("👢 Member Kicked", color=WARN_COLOR)
    embed.add_field(name="User", value=str(member), inline=True)
    embed.add_field(name="Moderator", value=str(ctx.author), inline=True)
    embed.add_field(name="Reason", value=reason, inline=False)
    await ctx.send(embed=embed)

    log_embed = base_embed(title="👢 Kick", color=WARN_COLOR)
    log_embed.add_field(name="User", value=f"{member} (`{member.id}`)", inline=True)
    log_embed.add_field(name="Moderator", value=str(ctx.author), inline=True)
    log_embed.add_field(name="Reason", value=reason, inline=False)
    await send_log(ctx.guild, log_embed)


@bot.command(name="ban")
@commands.has_permissions(ban_members=True)
@commands.bot_has_permissions(ban_members=True)
async def ban(ctx: commands.Context, member: discord.Member, *, reason: str = "No reason provided."):
    """Ban a member from the server."""
    if member == ctx.author:
        return await ctx.send(embed=base_embed("⚠️ Error", "You cannot ban yourself.", WARN_COLOR))
    if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
        return await ctx.send(embed=base_embed("🚫 Hierarchy Error", "You cannot ban someone with an equal or higher role.", ERROR_COLOR))

    await member.ban(reason=reason, delete_message_days=0)
    embed = base_embed("🔨 Member Banned", color=ERROR_COLOR)
    embed.add_field(name="User", value=str(member), inline=True)
    embed.add_field(name="Moderator", value=str(ctx.author), inline=True)
    embed.add_field(name="Reason", value=reason, inline=False)
    await ctx.send(embed=embed)

    log_embed = base_embed(title="🔨 Ban", color=ERROR_COLOR)
    log_embed.add_field(name="User", value=f"{member} (`{member.id}`)", inline=True)
    log_embed.add_field(name="Moderator", value=str(ctx.author), inline=True)
    log_embed.add_field(name="Reason", value=reason, inline=False)
    await send_log(ctx.guild, log_embed)


@bot.command(name="unban")
@commands.has_permissions(ban_members=True)
@commands.bot_has_permissions(ban_members=True)
async def unban(ctx: commands.Context, *, user_tag: str):
    """Unban a user by their tag (e.g., username#1234 or user ID)."""
    banned_users = [entry async for entry in ctx.guild.bans()]

    target = None
    for ban_entry in banned_users:
        if str(ban_entry.user) == user_tag or str(ban_entry.user.id) == user_tag:
            target = ban_entry.user
            break

    if not target:
        return await ctx.send(embed=base_embed("⚠️ Not Found", f"No banned user found matching `{user_tag}`.", WARN_COLOR))

    await ctx.guild.unban(target)
    embed = base_embed("✅ Member Unbanned", color=SUCCESS_COLOR)
    embed.add_field(name="User", value=str(target), inline=True)
    embed.add_field(name="Moderator", value=str(ctx.author), inline=True)
    await ctx.send(embed=embed)

    log_embed = base_embed(title="✅ Unban", color=SUCCESS_COLOR)
    log_embed.add_field(name="User", value=f"{target} (`{target.id}`)", inline=True)
    log_embed.add_field(name="Moderator", value=str(ctx.author), inline=True)
    await send_log(ctx.guild, log_embed)


# ─────────────────────────────────────────
#  Entry Point
# ─────────────────────────────────────────
if __name__ == "__main__":
    if not TOKEN:
        print("[ERROR] DISCORD_TOKEN is missing. Please check your .env file.")
    else:
        bot.run(TOKEN)
