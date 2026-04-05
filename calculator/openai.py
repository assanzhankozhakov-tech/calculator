import asyncio
import logging
import google.generativeai as genai
from typing import List, Dict

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="ai_engine.log"
)

class PowerAI:
    def __init__(self, api_key: str, model_name: str = "Gemini 2.5 Flash-Lite"):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(
            model_name=model_name,
            system_instruction="Ты — высокотехнологичный терминал управления. Отвечай технически точно и профессионально."
        )
        # Инициализируем сессию с пустой историей
        self.chat = self.model.start_chat(history=[])
        logging.info("AI Engine успешно инициализирован.")

    async def get_response(self, user_text: str) -> str:
        """Асинхронная отправка запроса к модели."""
        try:
            logging.info(f"Запрос пользователя: {user_text[:50]}...")
            
            # Выполняем блокирующий вызов API в отдельном потоке, чтобы не вешать программу
            response = await asyncio.to_thread(self.chat.send_message, user_text)
            
            logging.info("Ответ от модели получен успешно.")
            return response.text
        except Exception as e:
            logging.error(f"Критическая ошибка при генерации: {e}")
            return f"Error: {str(e)}"

    def get_history(self) -> List[Dict]:
        """Возвращает текущую историю диалога."""
        return self.chat.history

async def main():
    # Замени на свой реальный ключ
    API_KEY = "AIzaSyDDcv01l8RePW7J-mHrjabNVuys-BcpJg8"
    ai_assistant = PowerAI(api_key=API_KEY)

    print("--- СИСТЕМА ИИ АКТИВИРОВАНА (Async Mode) ---")
    
    while True:
        user_input = input(">>> ")
        if user_input.lower() in ["exit", "quit", "выход"]:
            break

        # Запускаем асинхронную задачу
        task = asyncio.create_task(ai_assistant.get_response(user_input))
        
        # Пока ИИ думает, мы можем делать что-то еще (например, крутить лоадер)
        print("Обработка данных...", end="\r")
        
        result = await task
        print(f"\n[AI]: {result}\n")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nСистема остановлена пользователем.")