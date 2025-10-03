# Render.com Deployment Guide

## Environment Variables Required

Add these environment variables in your Render.com dashboard:

### Required Variables:
1. **DISCORD_TOKEN**
   - Your Discord bot token from Discord Developer Portal
   - Get it from: https://discord.com/developers/applications
   - Navigate to Bot section → Reset Token → Copy the token

2. **PORT** (Optional)
   - Value: `8080`
   - Note: Render automatically provides PORT, but the bot defaults to 8080 if not set

## Render.com Configuration

### Service Settings:
- **Environment**: Python 3
- **Build Command**: `pip install -r requirements.txt` (auto-generated)
- **Start Command**: `python main.py`
- **Port**: 8080 (automatically detected)
- **Health Check Path**: `/health` or `/`

### Important Discord Bot Settings:

Before deploying, ensure your Discord bot has these intents enabled in the Developer Portal:

1. Go to https://discord.com/developers/applications
2. Select your bot application
3. Navigate to the "Bot" section
4. Enable the following Privileged Gateway Intents:
   - ✅ **Presence Intent**
   - ✅ **Server Members Intent**
   - ✅ **Message Content Intent**

### Deployment Steps:

1. **Connect Repository to Render**
   - Link your GitHub/GitLab repository to Render
   - Select the branch to deploy

2. **Configure Environment Variables**
   - In Render dashboard, go to Environment
   - Add `DISCORD_TOKEN` with your bot token value

3. **Deploy**
   - Click "Create Web Service"
   - Render will automatically build and deploy

4. **Verify Deployment**
   - Check the logs for "Bot is ready and connected to X guilds"
   - Visit your Render URL to see "Bot is running!"
   - Test bot functionality in your Discord server

## Features Overview

### Logging System
- Logs to channel: `1417950854782259210`
- Tracks: joins, leaves, edits, deletions, bans, kicks, boosts, role changes, channel updates, voice states, emojis, stickers, invites

### Welcome System
- Sends decorative welcome embeds
- Shows previous and current member count
- Displays server rules in bold format

### Auto-Reactions
- YouTube channel (`1421567126149271662`): Reacts with <:youtube:1421849890153173165>
- Art channel (`1415411062127464561`): Reacts with <:__:1423337546984718410> & <:__:1423337434715783178>

### Echo Command
- `/echo` - Administrator only
- Can send as text or embed
- Can reply to messages
- Can react with emojis
- Completely anonymous (hides command user)

## Uptime System

The bot includes a bulletproof uptime system:
- HTTP server on port 8080 for health checks
- Automatic reconnection handling
- Exponential backoff for rate limits
- Heartbeat monitoring

## Troubleshooting

### Bot not starting:
- Check DISCORD_TOKEN is correctly set
- Verify all intents are enabled in Discord Developer Portal

### Reactions not working:
- Ensure bot has "Add Reactions" permission
- Verify custom emoji IDs are correct for your server

### Commands not appearing:
- Wait a few minutes for slash commands to sync
- Check bot has "Use Application Commands" permission

### Logs not sending:
- Verify log channel ID (1417950854782259210) exists
- Ensure bot has "Send Messages" and "Embed Links" permissions in that channel

## Support
For issues or questions, check the bot logs in Render dashboard under the "Logs" tab.
