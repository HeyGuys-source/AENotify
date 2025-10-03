import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import asyncio
from aiohttp import web
import logging

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('discord')

class AERBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.all()
        super().__init__(
            command_prefix='!',
            intents=intents,
            help_command=None
        )
        self.initial_extensions = [
            'cogs.logging',
            'cogs.welcome',
            'cogs.reactions',
            'cogs.echo'
        ]
        
    async def setup_hook(self):
        for ext in self.initial_extensions:
            try:
                await self.load_extension(ext)
                logger.info(f'Loaded extension: {ext}')
            except Exception as e:
                logger.error(f'Failed to load extension {ext}: {e}')
        
        await self.tree.sync()
        logger.info('Synced slash commands')
    
    async def on_ready(self):
        logger.info(f'Logged in as {self.user.name} ({self.user.id})')
        logger.info(f'Bot is ready and connected to {len(self.guilds)} guilds')
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="Ancient Earth: Revival"
            )
        )

bot = AERBot()

async def handle_health(request):
    return web.Response(text='Bot is running!')

async def web_server():
    app = web.Application()
    app.router.add_get('/', handle_health)
    app.router.add_get('/health', handle_health)
    
    runner = web.AppRunner(app)
    await runner.setup()
    
    port = int(os.getenv('PORT', 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    logger.info(f'Web server running on port {port}')

async def main():
    async with bot:
        bot.loop.create_task(web_server())
        
        token = os.getenv('DISCORD_TOKEN')
        if not token:
            logger.error('DISCORD_TOKEN not found in environment variables!')
            return
        
        try:
            await bot.start(token)
        except Exception as e:
            logger.error(f'Error starting bot: {e}')
            raise

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info('Bot shutting down...')
