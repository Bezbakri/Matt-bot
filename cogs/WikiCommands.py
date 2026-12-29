# -*- coding: utf-8 -*-
"""
Created on Tue Jun  7 19:37:32 2022

@author: bezbakri
"""

import discord
from discord.ext import commands
import requests
import asyncio


def member_role_color(member):
    for role in reversed(member.roles): # go top to bottom
        if role.color.value:
            return role.color
        
    return 0xEF8A01


    
def search_wikipedia(query):
    r = requests.get("https://en.wikipedia.org/w/api.php",
        params={"action": "opensearch", "search": query, "limit": 5, "format": "json"},
        headers={"User-Agent": "MyDiscordBot/1.0 (bezbakri@gmail.com)"}, timeout=10)
    r.raise_for_status()
    _, titles, _, urls = r.json()
    return list(zip(titles, urls))   

def search_wookieepedia(query):
    r = requests.get("https://starwars.fandom.com/api.php",
        params={"action": "opensearch", "search": query, "limit": 5, "format": "json"},
        headers={"User-Agent": "MyDiscordBot/1.0 (bezbakri@gmail.com)"}, timeout=10)
    r.raise_for_status()
    _, titles, _, urls = r.json()
    return list(zip(titles, urls))   

class WikiCommands(commands.Cog):
    def __init(self, bot):
        self.bot = bot
        
    @commands.command(aliases = ['wiki', ])
    async def discordwikisearch(self, ctx, *, query):
        "Returns the summary of a wikipedia article"
        await ctx.send(f"Searching for {query}...")
        try:
            search_result = await asyncio.to_thread(search_wikipedia, query)
        except Exception as E:
            print(E)
            await ctx.send("Search is still broken")
        await ctx.send(f"Search done! {search_result[0][1]}")
        # All the parsing fucking died now for some reason
        
    
    @commands.command(aliases = ['wookiee', "starwars"])
    async def discordwookieesearch(self, ctx, *, query):
        "Returns the summary of a wookieepedia article"
        
        await ctx.send(f"Searching for {query}...")
        try:
            search_result = await asyncio.to_thread(search_wookieepedia, query)
        except Exception as E:
            print(E)
            await ctx.send("Search is still broken")
        await ctx.send(f"Search done! {search_result[0][1]}")
       # Can't parse thanks to AI scraping
    @commands.command()
    async def wookie(self, ctx):
        "Respect the double E."
        await ctx.reply("Respect the double E.")

    # Dead command, parsing is broken
    # @commands.command(aliases = ['wikifind', ])
    # async def specificwikisearch(self, ctx, article, keyword):
    #     "Searches for a certain header in the wikipedia article you want to search up. CURRENTLY ONLY WORKS WITH h3."
    #     search_result = resource.list(q=article, cx=wiki_cse_token).execute()['items']
    #     wiki_link =  search_result[0]['link']
    #     await ctx.send(f"<{wiki_link}>")
        
    #     response = requests.get(wiki_link)
    #     soup = BeautifulSoup(response.text, 'html.parser')
    #     wiki_text = soup.find('div', attrs = {"class": "mw-parser-output"})
        
    #     try:
    #         for header in wiki_text.find_all('h3'): 
    #             if keyword.lower() in header.text.lower():
    #                 next_node = header
    #                 while True:
    #                     next_node = next_node.nextSibling
    #                     if next_node == None:
    #                         break
    #                     if next_node.name is not None:
    #                         if next_node.name != "p":
    #                             break
                            
    #                         text_to_send =next_node.get_text(strip = True)
    #                         await ctx.send(f"```{text_to_send}```")
    #                 break
    #             else:
    #                 pass
    #         else:
    #             for header in wiki_text.find_all('h2'): 
    #                 if keyword.lower() in header.text.lower():
    #                     await ctx.send("Found something")
    #                     next_node = header
    #                     while True:
    #                         next_node = next_node.nextSibling
    #                         await ctx.send(next_node)
    #                         if next_node == None:
    #                             break
    #                         if next_node.name is not None:
    #                             if next_node.name != "h3" or next_node.name != "p":
    #                                 break
    #                             if next_node.name == "h3":
    #                                 await ctx.send(f"**{next_node.text}**")
    #                                 while True:
    #                                     next_node = next_node.nextSibling
    #                                     if next_node == None:
    #                                         break
    #                                     if next_node.name is not None:
    #                                         if next_node.name != "p":
    #                                             break
                                            
    #                                         text_to_send =next_node.get_text(strip = True)
    #                                         await ctx.send(f"```{text_to_send}```")
    #                             text_to_send =next_node.get_text(strip = True)
    #                             await ctx.send(f"```{text_to_send}```")
    #                     break
    #                 else:
    #                     pass
    #             else:
    #                 await ctx.send("The topic you were looking for wasn't found.")
    #     except:
    #         await ctx.send("Some error occurred idk bru 🤓")
        
        
async def setup(bot):
    await bot.add_cog(WikiCommands(bot))