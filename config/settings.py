
import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Sistemin genel ayarlarını yöneten merkez."""

    # Gemini API
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    # Model seçimi
    MODEL_NAME = os.getenv(
        "GEMINI_MODEL",
        "gemini-4-hydrogen"
    )

    # Dizinler
    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    MEMORY_DIR = os.path.join(
        BASE_DIR,
        "memory"
    )

    LOGS_DIR = os.path.join(
        BASE_DIR,
        "logs"
    )

    # Veritabanı ve log
    DB_PATH = os.path.join(
        MEMORY_DIR,
        "hafiza.db"
    )

    LOG_FILE = os.path.join(
        LOGS_DIR,
        "agent.log"
    )

    # Agent ayarları
    AGENT_NAME = "Obeyy"

    @classmethod
    def validate(cls):
        """Kritik sistem ayarlarını kontrol eder."""

        if not cls.GEMINI_API_KEY:
            raise ValueError(
                "KRİTİK HATA: GEMINI_API_KEY bulunamadı. "
                ".env dosyasını kontrol et."
            )

        os.makedirs(
            cls.MEMORY_DIR,
            exist_ok=True
        )

        os.makedirs(
            cls.LOGS_DIR,
            exist_ok=True
        )

        return True
