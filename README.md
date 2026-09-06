╔══════════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                              ║
║  📊 GITHUB CONTRIBUTION CHART DISCORD BOT                                                    ║
║                                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════════════════════╝

This is a Discord bot that generates visual GitHub contribution heatmaps. It fetches contribution calendar data from GitHub's GraphQL API, renders a custom pixel grid image using Pillow, and posts it inside Discord embeds.

┌── WHAT'S INSIDE
└──────────────────────────────────────────────────────────────────────────────────────────────

The project is organized into modular Python files:

bot.py - Main entry point that registers the /github slash command and handles Discord events
contributions.py - Connects to GitHub's GraphQL API to fetch user contribution calendar data
chart_renderer.py - Pillow (PIL) graphic engine that draws the 52-week green contribution grid
github_api.py - REST client helper for basic GitHub user profile details
requirements.txt - List of required Python packages

┌── GETTING STARTED
└──────────────────────────────────────────────────────────────────────────────────────────────

Before you can run the bot, you'll need:
• Python 3.8 or newer
• A Discord bot token (from the Discord Developer Portal with Message Content Intent enabled)
• A GitHub Personal Access Token (PAT) for GraphQL queries

Install the required Python packages:

```bash
pip install -r requirements.txt
```

┌── CONFIGURATION & SECRETS
└──────────────────────────────────────────────────────────────────────────────────────────────

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` and fill in your API credentials:
   ```env
   DISCORD_TOKEN=your_discord_bot_token_here
   GITHUB_TOKEN=your_github_personal_access_token_here
   ```

Note: Keep your `.env` file secret and never commit tokens to public repositories.

┌── RUNNING THE BOT
└──────────────────────────────────────────────────────────────────────────────────────────────

Start the bot by running:

```bash
python bot.py
```

Once online, the bot will sync slash commands with Discord and listen for incoming requests.

┌── HOW TO USE
└──────────────────────────────────────────────────────────────────────────────────────────────

In any Discord channel where the bot is present, type:

```text
/github username:<github_username>
```

Example: `/github username:torvalds`

When triggered, the bot will:
1. Defer the Discord response to prevent timeouts.
2. Query GitHub's GraphQL API for the user's annual contribution calendar.
3. Render a custom 52-week green heatmap PNG graphic.
4. Reply with an embed containing the user's contribution chart.

┌── HEATMAP COLOR PALETTE
└──────────────────────────────────────────────────────────────────────────────────────────────

Daily contribution counts are mapped to 5 distinct green shades:

• 0 contributions: #212122 (Dark gray background)
• 1 to 3 contributions: #9be9a8 (Light green)
• 4 to 6 contributions: #40c463 (Medium green)
• 7 to 9 contributions: #30a14e (Darker green)
• 10+ contributions: #216e39 (Deep green)
