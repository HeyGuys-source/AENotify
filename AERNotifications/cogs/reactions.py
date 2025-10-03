import discord
from discord.ext import commands

YOUTUBE_CHANNEL_ID = 1421567126149271662
ART_CHANNEL_ID = 1415411062127464561

YOUTUBE_EMOJI_ID = 1421849890153173165
ART_EMOJI_1_ID = 1423337546984718410
ART_EMOJI_2_ID = 1423337434715783178

class Reactions(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return
        
        try:
            if message.channel.id == YOUTUBE_CHANNEL_ID:
                youtube_emoji = self.bot.get_emoji(YOUTUBE_EMOJI_ID)
                if youtube_emoji:
                    await message.add_reaction(youtube_emoji)
                else:
                    print(f"YouTube emoji {YOUTUBE_EMOJI_ID} not found")
            
            elif message.channel.id == ART_CHANNEL_ID:
                emoji1 = self.bot.get_emoji(ART_EMOJI_1_ID)
                emoji2 = self.bot.get_emoji(ART_EMOJI_2_ID)
                
                if emoji1:
                    await message.add_reaction(emoji1)
                else:
                    print(f"Art emoji 1 {ART_EMOJI_1_ID} not found")
                
                if emoji2:
                    await message.add_reaction(emoji2)
                else:
                    print(f"Art emoji 2 {ART_EMOJI_2_ID} not found")
        
        except discord.errors.NotFound:
            print(f"Could not add reaction - emoji or message not found")
        except discord.errors.Forbidden:
            print(f"Missing permissions to add reactions")
        except Exception as e:
            print(f"Error adding reaction: {e}")

async def setup(bot):
    await bot.add_cog(Reactions(bot))
