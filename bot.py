import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from discord import app_commands
from contributions import get_contributions
from chart_renderer import draw_chart

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


@bot.event
async def on_ready():
    synced = await bot.tree.sync()
    print(f"Logged in as {bot.user}")
    print(len(synced))


@bot.tree.command(
    name = "github",
    description = "generate github contributions chart"
)

@app_commands.describe(
    username= "Github username"
)


async def github(interaction: discord.Interaction, username:str):
    await interaction.response.defer()
    weeks = get_contributions(username)
    if weeks is None:
        await interaction.followup.send("Could not find the username")
        return

    image_path = draw_chart(weeks)

    await interaction.followup.send(
        file=discord.File(image_path)
    )


bot.run(TOKEN)

