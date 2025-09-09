# requirements: pip install -U discord.py
import discord
from discord import app_commands
from discord.ext import commands
import os

# ---------- CONFIGURATION ----------
# Paste your bot token directly here (or use environment variable)
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# Channel where staff should see applications
STAFF_CHANNEL_ID = 1414188182009806858  # Your staff review channel ID
# -----------------------------------

intents = discord.Intents.default()  # no privileged intents needed for slash commands
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user} (slash commands synced)")

# ---------- SESSION COMMAND ----------
@bot.tree.command(description="Start a GVRP session announcement")
@app_commands.describe(server_code="Private server code / join info",
                       rules_url="Link to rules",
                       notes="Optional extra notes")
async def session(interaction: discord.Interaction,
                  server_code: str,
                  rules_url: str,
                  notes: str = ""):
    ch = interaction.channel  # Post in the same channel the command is used
    embed = discord.Embed(
        title="🚦 GVRP Session Starting",
        description=notes or "Join up!",
        color=0x2ecc71
    )
    embed.add_field(name="Host", value=interaction.user.mention, inline=True)
    embed.add_field(name="Server Code", value=f"`{server_code}`", inline=True)
    embed.add_field(name="Rules", value=rules_url, inline=False)
    embed.set_footer(text="Drive realistically. Follow FRP rules.")
    await ch.send(embed=embed)
    await interaction.response.send_message("Session announced!", ephemeral=True)

# ---------- END SESSION COMMAND ----------
@bot.tree.command(description="End the current GVRP session")
async def endsession(interaction: discord.Interaction):
    ch = interaction.channel
    embed = discord.Embed(title="🏁 GVRP Session Ended", color=0xe74c3c)
    await ch.send(embed=embed)
    await interaction.response.send_message("Session ended.", ephemeral=True)

# ---------- APPLY COMMAND ----------
@bot.tree.command(description="Submit a short GVRP application")
@app_commands.describe(age="Your age",
                       timezone="Your time zone",
                       why="Why should we accept you?")
async def apply(interaction: discord.Interaction,
                age: str,
                timezone: str,
                why: str):
    staff_ch = bot.get_channel(STAFF_CHANNEL_ID)
    if not staff_ch:
        await interaction.response.send_message("Staff channel not set correctly.", ephemeral=True)
        return
    embed = discord.Embed(title="New GVRP Application", color=0x3498db)
    embed.add_field(name="User", value=interaction.user.mention, inline=False)
    embed.add_field(name="Age", value=age, inline=True)
    embed.add_field(name="Time zone", value=timezone, inline=True)
    embed.add_field(name="Why", value=why, inline=False)
    await staff_ch.send(embed=embed)
    await interaction.response.send_message("Application submitted! Staff will review it soon.", ephemeral=True)

# ---------- RUN THE BOT ----------
bot.run("MTQxNDczNTUwMTIyMjc0NDE2Mw.Gfo6qv.sJFEfm1GTIsM4lxSFRzF9DJ0__pqk82MnkwMtE")
