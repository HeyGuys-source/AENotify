# AE:R Notifications Discord Bot

## Overview
Advanced Discord notification bot for Ancient Earth: Revival server with comprehensive logging, custom welcome system, auto-reactions, and admin tools.

## Features
- **Comprehensive Logging System**: Tracks all server events including member joins/leaves, message edits/deletes, role changes, channel updates, server boosts, voice state changes, bans/kicks, emoji/sticker changes, and invites
- **Custom Welcome System**: Decorative embeds with member count tracking and server rules
- **Auto-Reaction System**: Instant reactions on specific channels with custom emojis
- **Echo Command**: Administrator-only anonymous messaging with embed support and reply functionality
- **Advanced Uptime System**: HTTP server for Render.com deployment with automatic reconnection

## Project Structure
```
├── main.py                 # Main bot file with uptime system
├── cogs/
│   ├── logging.py         # Comprehensive event logging
│   ├── welcome.py         # Welcome messages with member count
│   ├── reactions.py       # Auto-reaction system
│   └── echo.py           # Admin echo command
├── .env                   # Environment variables (not tracked)
├── .env.example          # Example environment variables
└── .gitignore            # Git ignore configuration
```

## Channel Configuration
- **Log Channel ID**: 1417950854782259210
- **YouTube Channel ID**: 1421567126149271662 (auto-reacts with YouTube emoji)
- **Art Channel ID**: 1415411062127464561 (auto-reacts with dual custom emojis)

## Custom Emoji IDs
- YouTube: 1421849890153173165
- Art Emoji 1: 1423337546984718410
- Art Emoji 2: 1423337434715783178

## Recent Changes
- 2025-10-03: Initial bot creation with all core features implemented
- Added comprehensive logging for all Discord events
- Implemented custom welcome system with decorative embeds
- Created auto-reaction system for specified channels
- Built administrator-only echo command with reply and embed support
- Set up HTTP server for Render.com deployment on port 8080

## Environment Variables
See RENDER_DEPLOYMENT.md for complete deployment instructions.
