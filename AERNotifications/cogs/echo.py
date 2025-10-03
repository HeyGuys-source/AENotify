import discord
from discord import app_commands
from discord.ext import commands

class Echo(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="echo", description="Send a message anonymously (Administrator only)")
    @app_commands.describe(
        message="The message to send",
        embed="Send as embed instead of plain text",
        reply_to_message_id="Message ID to reply to (optional)",
        emoji="Emoji to react with (optional)"
    )
    @app_commands.checks.has_permissions(administrator=True)
    async def echo(
        self,
        interaction: discord.Interaction,
        message: str,
        embed: bool = False,
        reply_to_message_id: str = None,
        emoji: str = None
    ):
        await interaction.response.defer(ephemeral=True)
        
        try:
            target_message = None
            
            if reply_to_message_id:
                try:
                    target_message = await interaction.channel.fetch_message(int(reply_to_message_id))
                except:
                    await interaction.followup.send("Could not find message with that ID!", ephemeral=True)
                    return
            
            if embed:
                embed_obj = discord.Embed(
                    description=message,
                    color=discord.Color.from_rgb(88, 101, 242)
                )
                
                if target_message:
                    sent_message = await target_message.reply(embed=embed_obj)
                else:
                    sent_message = await interaction.channel.send(embed=embed_obj)
            else:
                if target_message:
                    sent_message = await target_message.reply(message)
                else:
                    sent_message = await interaction.channel.send(message)
            
            if emoji:
                try:
                    await sent_message.add_reaction(emoji)
                except:
                    await interaction.followup.send(f"Message sent but could not add emoji '{emoji}'", ephemeral=True)
                    return
            
            await interaction.followup.send("Message sent successfully!", ephemeral=True)
            
        except discord.errors.Forbidden:
            await interaction.followup.send("I don't have permission to send messages in this channel!", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"An error occurred: {str(e)}", ephemeral=True)
    
    @echo.error
    async def echo_error(self, interaction: discord.Interaction, error):
        if isinstance(error, app_commands.errors.MissingPermissions):
            await interaction.response.send_message("You need Administrator permissions to use this command!", ephemeral=True)
        else:
            await interaction.response.send_message(f"An error occurred: {str(error)}", ephemeral=True)

async def setup(bot):
    await bot.add_cog(Echo(bot))
