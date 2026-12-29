import asyncio
import os
import traceback

from deep_translator import GoogleTranslator, single_detection
from deep_translator.exceptions import LanguageNotSupportedException
from translate import Translator
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TRANSLATION_API_KEY = os.getenv("TRANSLATION_API_KEY")


def run_translation(text, target):
    translator = Translator(to_lang=target)
    return translator.translate(text)


class Translate(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def send_translation(self, ctx, text, target):
        try:
            translated = await asyncio.to_thread(run_translation, text, target)
        except LanguageNotSupportedException:
            await ctx.send("Mofo gimme a valid language code.")
            return
        except Exception as error:
            traceback.print_exc()
            await ctx.send(f"Translation failed: {type(error).__name__}")
            return

        if not translated:
            await ctx.send("Got nothing back from the translator.")
            return

        # Discord caps messages at 2000 characters
        for start in range(0, len(translated), 2000):
            await ctx.send(translated[start:start + 2000])

    @commands.command(aliases=["langs", "languages"])
    async def languageList(self, ctx):
        """Gives you all the available languages and their language codes."""
        languages = GoogleTranslator().get_supported_languages(as_dict=True)
        paginator = commands.Paginator(prefix="```", suffix="```")
        for name, code in languages.items():
            paginator.add_line(f"{code}: {name}")

        await ctx.send("List of languages:")
        for page in paginator.pages:
            await ctx.send(page)

    @commands.command(aliases=["englishPls"])
    async def translateToEnglish(self, ctx, *, text = None):
        """Translates text to English."""
        # Detection is a separate service, so its failure shouldn't block translation
        if ctx.message.reference:
            message = await ctx.channel.fetch_message(ctx.message.reference.message_id)
            text = message.content
        try:
            detected = await asyncio.to_thread(
                single_detection, text, api_key=TRANSLATION_API_KEY
            )
            await ctx.send(f"Possible language = {detected}")
        except Exception:
            traceback.print_exc()

        await self.send_translation(ctx, text, "en")

    @commands.command()
    async def translate(self, ctx, target, *, text = None):
        """Translate text to the specified language."""
        if ctx.message.reference:
            message = await ctx.channel.fetch_message(ctx.message.reference.message_id)
            text = message.content
        await self.send_translation(ctx, text, target)


async def setup(bot):
    await bot.add_cog(Translate(bot))