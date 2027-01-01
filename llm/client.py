
import logging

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
                "Gemini Client başarıyla başlatıldı. Model: %s",
                self.model_name
            )

        except Exception as error:
            logger.exception(
                "Gemini Client başlatılırken hata oluştu."
            )
            raise RuntimeError(
                f"Gemini istemcisi başlatılamadı: {error}"
            ) from error

    def ask(
        self,
        prompt: str,
        system_instruction: str = None
    ) -> str:
        """Gemini modeline istek gönderir ve yanıtı döndürür."""

        try:
            config = types.GenerateContentConfig(
                temperature=0.7,
                system_instruction=system_instruction
                if system_instruction else None
            )

            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=config
            )

            answer = response.text

            if answer and answer.strip():
                return answer.strip()

            logger.warning("Gemini API boş yanıt döndürdü.")

            return (
                "Üzgünüm, bu sorguya anlamlı "
                "bir yanıt üretemedim."
            )

        except Exception as error:
            logger.exception(
                "Gemini API isteği başarısız oldu."
            )

            return (
                "API Bağlantı Hatası: "
                f"Gemini sunucusuyla iletişim kurulamadı. "
                f"Detay: {error}"
            )
