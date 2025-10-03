import discord
from discord.ext import commands
from datetime import datetime

LOG_CHANNEL_ID = 1417950854782259210

class Logging(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    async def send_log(self, embed):
        try:
            channel = self.bot.get_channel(LOG_CHANNEL_ID)
            if channel:
                await channel.send(embed=embed)
        except Exception as e:
            print(f"Error sending log: {e}")
    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        embed = discord.Embed(
            title="📥 Member Joined",
            description=f"{member.mention} joined the server",
            color=discord.Color.green(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="User", value=f"{member.name} ({member.id})", inline=False)
        embed.add_field(name="Account Created", value=discord.utils.format_dt(member.created_at, style='R'), inline=False)
        embed.set_thumbnail(url=member.display_avatar.url)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        embed = discord.Embed(
            title="📤 Member Left",
            description=f"{member.mention} left the server",
            color=discord.Color.red(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="User", value=f"{member.name} ({member.id})", inline=False)
        embed.add_field(name="Joined At", value=discord.utils.format_dt(member.joined_at, style='R') if member.joined_at else "Unknown", inline=False)
        embed.set_thumbnail(url=member.display_avatar.url)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_member_update(self, before, after):
        embed = discord.Embed(
            title="👤 Member Updated",
            color=discord.Color.blue(),
            timestamp=datetime.utcnow()
        )
        embed.set_author(name=f"{after.name}", icon_url=after.display_avatar.url)
        
        changes = []
        
        if before.nick != after.nick:
            changes.append(f"**Nickname:** `{before.nick}` → `{after.nick}`")
        
        if before.roles != after.roles:
            added_roles = set(after.roles) - set(before.roles)
            removed_roles = set(before.roles) - set(after.roles)
            
            if added_roles:
                changes.append(f"**Roles Added:** {', '.join(r.mention for r in added_roles)}")
            if removed_roles:
                changes.append(f"**Roles Removed:** {', '.join(r.mention for r in removed_roles)}")
        
        if before.pending != after.pending and not after.pending:
            changes.append("**Membership Screening:** Completed")
        
        if changes:
            embed.description = '\n'.join(changes)
            await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_message_delete(self, message):
        if message.author.bot:
            return
        
        embed = discord.Embed(
            title="🗑️ Message Deleted",
            color=discord.Color.orange(),
            timestamp=datetime.utcnow()
        )
        embed.set_author(name=f"{message.author.name}", icon_url=message.author.display_avatar.url)
        embed.add_field(name="Channel", value=message.channel.mention, inline=False)
        
        if message.content:
            content = message.content[:1024]
            embed.add_field(name="Content", value=content, inline=False)
        
        if message.attachments:
            embed.add_field(name="Attachments", value=f"{len(message.attachments)} attachment(s)", inline=False)
        
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_message_edit(self, before, after):
        if before.author.bot or before.content == after.content:
            return
        
        embed = discord.Embed(
            title="✏️ Message Edited",
            color=discord.Color.gold(),
            timestamp=datetime.utcnow()
        )
        embed.set_author(name=f"{after.author.name}", icon_url=after.author.display_avatar.url)
        embed.add_field(name="Channel", value=after.channel.mention, inline=False)
        embed.add_field(name="Before", value=before.content[:1024] if before.content else "No content", inline=False)
        embed.add_field(name="After", value=after.content[:1024] if after.content else "No content", inline=False)
        embed.add_field(name="Jump to Message", value=f"[Click Here]({after.jump_url})", inline=False)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_member_ban(self, guild, user):
        embed = discord.Embed(
            title="🔨 Member Banned",
            description=f"{user.mention} was banned",
            color=discord.Color.dark_red(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="User", value=f"{user.name} ({user.id})", inline=False)
        embed.set_thumbnail(url=user.display_avatar.url)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_member_unban(self, guild, user):
        embed = discord.Embed(
            title="✅ Member Unbanned",
            description=f"{user.mention} was unbanned",
            color=discord.Color.green(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="User", value=f"{user.name} ({user.id})", inline=False)
        embed.set_thumbnail(url=user.display_avatar.url)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_channel_create(self, channel):
        embed = discord.Embed(
            title="➕ Channel Created",
            description=f"Channel {channel.mention} was created",
            color=discord.Color.green(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Channel Name", value=channel.name, inline=False)
        embed.add_field(name="Channel Type", value=str(channel.type), inline=False)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_channel_delete(self, channel):
        embed = discord.Embed(
            title="➖ Channel Deleted",
            description=f"Channel **{channel.name}** was deleted",
            color=discord.Color.red(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Channel Type", value=str(channel.type), inline=False)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_channel_update(self, before, after):
        embed = discord.Embed(
            title="🔄 Channel Updated",
            color=discord.Color.blue(),
            timestamp=datetime.utcnow()
        )
        
        changes = []
        
        if before.name != after.name:
            changes.append(f"**Name:** `{before.name}` → `{after.name}`")
        
        if hasattr(before, 'topic') and before.topic != after.topic:
            changes.append(f"**Topic:** `{before.topic}` → `{after.topic}`")
        
        if before.position != after.position:
            changes.append(f"**Position:** `{before.position}` → `{after.position}`")
        
        if changes:
            embed.description = f"Channel {after.mention} was updated\n" + '\n'.join(changes)
            await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_role_create(self, role):
        embed = discord.Embed(
            title="🎭 Role Created",
            description=f"Role {role.mention} was created",
            color=discord.Color.green(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Role Name", value=role.name, inline=False)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_role_delete(self, role):
        embed = discord.Embed(
            title="🎭 Role Deleted",
            description=f"Role **{role.name}** was deleted",
            color=discord.Color.red(),
            timestamp=datetime.utcnow()
        )
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_role_update(self, before, after):
        embed = discord.Embed(
            title="🎭 Role Updated",
            color=discord.Color.blue(),
            timestamp=datetime.utcnow()
        )
        
        changes = []
        
        if before.name != after.name:
            changes.append(f"**Name:** `{before.name}` → `{after.name}`")
        
        if before.permissions != after.permissions:
            changes.append(f"**Permissions:** Updated")
        
        if before.color != after.color:
            changes.append(f"**Color:** `{before.color}` → `{after.color}`")
        
        if before.hoist != after.hoist:
            changes.append(f"**Hoisted:** `{before.hoist}` → `{after.hoist}`")
        
        if changes:
            embed.description = f"Role {after.mention} was updated\n" + '\n'.join(changes)
            await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        if before.channel == after.channel:
            return
        
        embed = discord.Embed(
            title="🔊 Voice State Update",
            color=discord.Color.purple(),
            timestamp=datetime.utcnow()
        )
        embed.set_author(name=f"{member.name}", icon_url=member.display_avatar.url)
        
        if before.channel is None:
            embed.description = f"{member.mention} joined voice channel {after.channel.mention}"
        elif after.channel is None:
            embed.description = f"{member.mention} left voice channel {before.channel.mention}"
        else:
            embed.description = f"{member.mention} moved from {before.channel.mention} to {after.channel.mention}"
        
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_update(self, before, after):
        embed = discord.Embed(
            title="🏰 Server Updated",
            color=discord.Color.blue(),
            timestamp=datetime.utcnow()
        )
        
        changes = []
        
        if before.name != after.name:
            changes.append(f"**Name:** `{before.name}` → `{after.name}`")
        
        if before.premium_tier != after.premium_tier:
            changes.append(f"**Boost Level:** `{before.premium_tier}` → `{after.premium_tier}`")
        
        if before.premium_subscription_count != after.premium_subscription_count:
            changes.append(f"**Boosts:** `{before.premium_subscription_count}` → `{after.premium_subscription_count}`")
            
            if after.premium_subscription_count > before.premium_subscription_count:
                boost_embed = discord.Embed(
                    title="🚀 Server Boosted!",
                    description=f"Someone just boosted the server! 🎉\nTotal boosts: {after.premium_subscription_count}",
                    color=discord.Color.magenta(),
                    timestamp=datetime.utcnow()
                )
                await self.send_log(boost_embed)
                return
        
        if changes:
            embed.description = '\n'.join(changes)
            await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_emojis_update(self, guild, before, after):
        embed = discord.Embed(
            title="😀 Emojis Updated",
            color=discord.Color.blue(),
            timestamp=datetime.utcnow()
        )
        
        added = set(after) - set(before)
        removed = set(before) - set(after)
        
        if added:
            embed.add_field(name="Added", value=' '.join(str(e) for e in added), inline=False)
        if removed:
            embed.add_field(name="Removed", value=' '.join(e.name for e in removed), inline=False)
        
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_guild_stickers_update(self, guild, before, after):
        embed = discord.Embed(
            title="🎨 Stickers Updated",
            color=discord.Color.blue(),
            timestamp=datetime.utcnow()
        )
        
        added = set(after) - set(before)
        removed = set(before) - set(after)
        
        if added:
            embed.add_field(name="Added", value=', '.join(s.name for s in added), inline=False)
        if removed:
            embed.add_field(name="Removed", value=', '.join(s.name for s in removed), inline=False)
        
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_invite_create(self, invite):
        embed = discord.Embed(
            title="📨 Invite Created",
            color=discord.Color.green(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Code", value=invite.code, inline=False)
        embed.add_field(name="Channel", value=invite.channel.mention if invite.channel else "Unknown", inline=False)
        if invite.inviter:
            embed.add_field(name="Created By", value=invite.inviter.mention, inline=False)
        await self.send_log(embed)
    
    @commands.Cog.listener()
    async def on_invite_delete(self, invite):
        embed = discord.Embed(
            title="📪 Invite Deleted",
            color=discord.Color.red(),
            timestamp=datetime.utcnow()
        )
        embed.add_field(name="Code", value=invite.code, inline=False)
        await self.send_log(embed)

async def setup(bot):
    await bot.add_cog(Logging(bot))
