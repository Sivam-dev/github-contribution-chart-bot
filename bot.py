import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

intents  = discord.Intents.default()

intents.message_content = True

bot = commands.Bot(command_prefix = '!' , 
                   intents = intents)


@bot.event
async def on_ready():
    print(f"logged in as {bot.user}")

@bot.command
async def github(ctx , username):
    await ctx.send(f"Looking up GitHub user: {username}")

    