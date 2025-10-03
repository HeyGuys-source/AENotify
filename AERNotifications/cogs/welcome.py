import discord
from discord.ext import commands
from datetime import datetime

WELCOME_CHANNEL_ID = 1417950854782259210

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        try:
            channel = self.bot.get_channel(WELCOME_CHANNEL_ID)
            if not channel:
                return
            
            previous_count = member.guild.member_count - 1
            current_count = member.guild.member_count
            
            embed = discord.Embed(
                title="╔═══════════════════════════════════╗",
                description=f"**Welcome to Ancient Earth: Revival!**",
                color=discord.Color.from_rgb(88, 101, 242),
                timestamp=datetime.utcnow()
            )
            
            embed.add_field(
                name="",
                value=f"**Our previous membercount was `{previous_count}`, now you made it to `{current_count}`!! Thank you {member.mention}!!**",
                inline=False
            )
            
            embed.add_field(
                name="╚═══════════════════════════════════╝",
                value="",
                inline=False
            )
            
            rules_text = """# -《RULES & INFO》-


**- Info -**
Ancient Earth: Revival is a wip dinosaur survival game based on the now abandoned Ancient Earth, I've been given permission by the previous owner of Ancient earth Tuboflard/Ummidrk to name this after his game and continue its legacy.

**- Rules -**

**Rule 1:** posting anything nsfw, gore etc will result in a timeout and a warning.

**Rule 2:** self promo is not allowed unless if you personally ask me yourself.

**Rule 3:** Racism, homophobia, transphobia, and anything else similar to such offensive actions will result in a warning and a timeout, and if serious enough, will result in a kick or a ban.

**Rule 4:** be respectful to the developers and staff.

**Rule 5:** please refrain from asking for release dates, they'll never be personally told to you unless if publically announced.

**Rule 6:** be a decent human being, have some common sense, its the 2020s man

**Rule 7:** be above the age of 13, if you publically state to be under the age of 13 then you will be kicked (not banned)

**Rule 8:** listen to Discord's tos

--------------"""
            
            embed.add_field(
                name="📜 Server Rules",
                value=rules_text,
                inline=False
            )
            
            embed.set_thumbnail(url=member.display_avatar.url)
            embed.set_footer(text=f"Member #{current_count}", icon_url=member.guild.icon.url if member.guild.icon else None)
            
            await channel.send(embed=embed)
            
        except Exception as e:
            print(f"Error in welcome message: {e}")

async def setup(bot):
    await bot.add_cog(Welcome(bot))
