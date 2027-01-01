
import logging
import time

from google import genai
from google.genai import types

from config.settings import Config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("LLM_Client")


class LLMClient:
    """Gemini modeli ile iletişim kuran LLM istemcisi."""

    def __init__(self):
        Config.validate()

        try:
            self.client = genai.Client(
                api_key=Config.GEMINI_API_KEY
            )

            self.model_name = Config.MODEL_NAME

            logger.info(
                "Gemini Client başlatıldı. Model: %s",
                self.model_name
            )

        except Exception as error:
            logger.exception("Gemini Client başlatılamadı.")
            raise RuntimeError(
                f"Gemini istemcisi başlatılamadı: {error}"
            ) from error

    def ask(
        self,
        prompt: str,
        system_instruction: str = None
    ) -> str:
        """Gemini modelinden yanıt alır."""

        start_time = time.perf_counter()

        try:
            config = types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(
                    thinking_level="LOW"
                ),
                system_instruction=(
                    system_instruction
                    if system_instruction else None
                ),
                max_output_tokens=2048,
            )

            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=config
            )

            answer = response.text

            elapsed = time.perf_counter() - start_time

            logger.info(
                "Gemini yanıtı %.2f saniyede üretildi.",
                elapsed
            )

            if answer and answer.strip():
                return answer.strip()

            logger.warning("Gemini boş yanıt döndürdü.")

            return "Bu sorguya anlamlı bir yanıt üretemedim."

        except Exception as error:
            elapsed = time.perf_counter() - start_time

            logger.exception(
                "Gemini isteği başarısız. Süre: %.2f saniye",
                elapsed
            )

            return (
                "API Bağlantı Hatası: "
                f"Gemini sunucusuyla iletişim kurulamadı. "
                f"Detay: {error}"
            )
