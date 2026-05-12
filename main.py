import asyncio
from os import getenv, getcwd
from youtube import YoutubeDownloader

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.client.session.aiohttp import AiohttpSession

TOKEN = getenv("BOT_TOKEN")

session = AiohttpSession(timeout=1200)

dp = Dispatcher()
bot = Bot(token=TOKEN, session=session)

youtube_downloader = YoutubeDownloader()

# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Usage: just send link to video")

@dp.message()
async def message_send(message: Message) -> None:
    link = message.text
    # Buttons to select format
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="video", callback_data="v_"+link),
        InlineKeyboardButton(text="audio", callback_data="a_" + link))
    await message.answer(text="Choose media format", reply_markup=builder.as_markup())

@dp.callback_query(lambda c: "v_" in c.data or "a_" in c.data)
async def send_video(callback_query: CallbackQuery):
    media_format = callback_query.data[0]
    link = callback_query.data[2:]
    path = get_media(link,media_format)
    if path != "" and path[-3:] == "mp4":
        # Send video
        video=FSInputFile(path)
        await bot.send_video(chat_id=callback_query.message.chat.id,video=video)
    elif path != "" and path[-3:] == "mp3":
        # Send audio
        audio=FSInputFile(path)
        await bot.send_audio(chat_id=callback_query.message.chat.id,audio=audio)
    else:
        # Link is invalid
        await bot.send_message(chat_id=callback_query.message.chat.id, text="Link is invalid")
    await callback_query.answer()


def get_media(link,media_format):
    # Youtube
    if "www.youtube.com" in link or "youtu.be" in link:
        if media_format=="v":
            # Download video
            return f"{getcwd()}/YoutubeVideos/{youtube_downloader.get_id(link)}.mp4" if youtube_downloader.try_download_video(link) else ""
        elif media_format=="a":
            # Download audio
            return f"{getcwd()}/YoutubeVideos/{youtube_downloader.get_id(link)}.mp3" if youtube_downloader.try_download_audio(link) else ""
        else:
            return ""

# Run the bot
async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
