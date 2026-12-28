import discord
from discord.ext import commands
from discord import app_commands
import logging
import os

from dotenv import load_dotenv

load_dotenv()
token = os.getenv("DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

# Uses the default enabled bot intents.
intents = discord.Intents.default()

# For each intent, you have to manually enable it.
intents.message_content = True
intents.members = True

# commands.Bot() is an extension of discord.Client(), with additional features.
bot = commands.Bot(command_prefix='!', intents=intents)

# The tree holds all the application commands, a registry of commands.
# IMPORTANT: commands.Bot() already provides a command tree through bot.tree.

# Triggered when the bot is ready and logged in.
@bot.event
async def on_ready():
    print(f"We have logged in as {bot.user}")

# Triggered any time any message is sent in the server.
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith('hello'):
        await message.channel.send('Hello!')

# Triggered any time a user joins the server.
@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server {member.name}")

# Discord command; ctx is context, ctx is the channel and ctx.author is who ran the command.
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")

@bot.tree.command(
    name="add-task",
    description="Tells the bot to append a task"
)
async def add_task(interaction):
    await interaction.response.send_message("Task added!")


bot.run(token, log_handler=handler, log_level=logging.DEBUG);
