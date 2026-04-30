import asyncio
from os import getenv, getcwd
from youtube import YoutubeDownloader

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile
from aiogram.client.session.aiohttp import AiohttpSession

TOKEN = getenv("BOT_TOKEN")

session = AiohttpSession(timeout=1200)

dp = Dispatcher()
bot = Bot(token=TOKEN, session=session)

youtube_downloader = YoutubeDownloader()

# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Hello! I'm a bot created with aiogram.")

@dp.message()
async def message_send(message: Message) -> None:
    link = message#.text
    # Youtube
    if "www.youtube.com" in link or "youtu.be" in link:
        if youtube_downloader.try_download(link):
            # Send video
            video=FSInputFile(f"{getcwd()}/YoutubeVideos/{youtube_downloader.get_id(link)}.mp4")
            await bot.send_video(chat_id=message.chat.id,video=video)
        else:
            await message.answer("Link is invalid")
    else:
        await message.answer("Link is invalid")

# Run the bot
async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
