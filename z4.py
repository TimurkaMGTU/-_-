import os
import aiohttp
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Токены и ключи API
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
GOOGLE_API_KEY = "YOUR_GOOGLE_API_KEY"
GOOGLE_SEARCH_ENGINE_ID = "YOUR_GOOGLE_SEARCH_ENGINE_ID"

# Инициализация бота и диспетчера
bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()


class GoogleImageSearch:
    def __init__(self, api_key, search_engine_id):
        self.api_key = api_key
        self.search_engine_id = search_engine_id
        self.base_url = "https://www.googleapis.com/customsearch/v1"

    async def search_image(self, query: str, num_results: int = 5) -> list:
        """Асинхронный поиск изображений через Google Custom Search API"""
        params = {
            'key': self.api_key,
            'cx': self.search_engine_id,
            'q': query,
            'searchType': 'image',
            'num': num_results,
            'safe': 'active'  # Безопасный поиск
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(self.base_url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        images = []

                        if 'items' in data:
                            for item in data['items']:
                                image_info = {
                                    'url': item['link'],
                                    'title': item.get('title', 'No title'),
                                    'thumbnail': item.get('image', {}).get('thumbnailLink', ''),
                                    'context': item.get('image', {}).get('contextLink', '')
                                }
                                images.append(image_info)

                        return images
                    else:
                        logger.error(f"Google API error: {response.status}")
                        return []

        except Exception as e:
            logger.error(f"Error searching images: {e}")
            return []


class ImageDownloader:
    @staticmethod
    async def download_image(url: str) -> bytes:
        """Асинхронная загрузка изображения по URL"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        return await response.read()
                    else:
                        raise Exception(f"HTTP {response.status}")
        except Exception as e:
            logger.error(f"Error downloading image: {e}")
            raise


# Инициализация поисковика
image_search = GoogleImageSearch(GOOGLE_API_KEY, GOOGLE_SEARCH_ENGINE_ID)
image_downloader = ImageDownloader()


@dp.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    welcome_text = """
    🖼️ Бот для поиска изображений из Google

    Просто отправьте мне запрос, и я найду для вас подходящие изображения!

    Например:
    - "кошки"
    - "горы закат"
    - "рецепт пиццы"
    - "технологии будущего"
    """
    await message.answer(welcome_text)


@dp.message(Command("help"))
async def cmd_help(message: Message):
    """Обработчик команды /help"""
    help_text = """
    🤖 Как использовать бота:

    • Отправьте любой текстовый запрос для поиска изображений
    • Бот вернет до 5 наиболее релевантных изображений
    • Используйте конкретные запросы для лучших результатов

    Примеры хороших запросов:
    - "милые котята играют"
    - "архитектура барселоны"
    - "научные эксперименты"
    """
    await message.answer(help_text)


@dp.message()
async def handle_search_query(message: Message):
    """Обработчик поисковых запросов"""
    query = message.text.strip()

    if not query:
        await message.answer("Пожалуйста, введите запрос для поиска изображений.")
        return

    # Отправляем сообщение о начале поиска
    search_message = await message.answer(f"🔍 Ищу изображения по запросу: \"{query}\"...")

    try:
        # Поиск изображений
        images = await image_search.search_image(query)

        if not images:
            await search_message.edit_text(f"❌ По запросу \"{query}\" ничего не найдено.")
            return

        # Отправляем найденные изображения
        sent_count = 0
        for i, image in enumerate(images[:5], 1):  # Ограничиваем 5 изображениями
            try:
                # Скачиваем изображение
                image_data = await image_downloader.download_image(image['url'])

                # Отправляем изображение с подписью
                caption = f"📸 {image['title']}\n\n🔍 Запрос: {query}"
                await message.answer_photo(
                    types.BufferedInputFile(image_data, filename="image.jpg"),
                    caption=caption
                )
                sent_count += 1

                # Небольшая задержка между отправками
                await asyncio.sleep(1)

            except Exception as e:
                logger.warning(f"Failed to send image {i}: {e}")
                continue

        # Итоговое сообщение
        if sent_count > 0:
            await message.answer(f"✅ Найдено и отправлено {sent_count} изображений по запросу: \"{query}\"")
        else:
            await search_message.edit_text(f"❌ Не удалось загрузить ни одного изображения по запросу: \"{query}\"")

    except Exception as e:
        logger.error(f"Error processing query '{query}': {e}")
        await search_message.edit_text("❌ Произошла ошибка при поиске изображений. Попробуйте позже.")


async def main():
    """Основная функция запуска бота"""
    logger.info("Бот запускается...")

    # Запускаем опрос обновлений
    await dp.start_polling(bot)


if __name__ == "__main__":
    # Проверка наличия необходимых токенов
    required_vars = {
        "TELEGRAM_BOT_TOKEN": TELEGRAM_BOT_TOKEN,
        "GOOGLE_API_KEY": GOOGLE_API_KEY,
        "GOOGLE_SEARCH_ENGINE_ID": GOOGLE_SEARCH_ENGINE_ID
    }

    missing_vars = [var for var, value in required_vars.items() if value == "YOUR_..."]

    if missing_vars:
        print("❌ Ошибка: Не установлены следующие переменные:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n📝 Инструкция по получению токенов:")
        print("1. Telegram Bot Token: Создайте бота через @BotFather")
        print("2. Google API Key: Создайте в Google Cloud Console")
        print("3. Search Engine ID: Создайте в Google Custom Search")
        exit(1)

    # Запуск бота
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен")