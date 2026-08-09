"""
Obeyy UI Theme System

Bu modül yalnızca görsel tema tanımlarını ve tema yardımcılarını içerir.

Amaç:
- UI renklerini tek merkezden yönetmek
- CSS / Streamlit katmanını tema tanımlarından ayırmak
- Yeni tema eklemeyi kolaylaştırmak
- İleride Streamlit yerine farklı bir frontend kullanıldığında
  tema sistemini mümkün olduğunca yeniden kullanabilmek
"""

from __future__ import annotations

from copy import deepcopy
from typing import Final


# ==========================================================
# TEMA ANAHTARLARI
# ==========================================================

THEME_KEYS: Final[tuple[str, ...]] = (
    "APP_BACKGROUND",
    "APP_TEXT",
    "SECONDARY_TEXT",
    "BORDER",
    "CARD_BACKGROUND",
    "SIDEBAR_BACKGROUND",
    "BUTTON_BACKGROUND",
    "BUTTON_HOVER",
    "INPUT_BACKGROUND",
    "INPUT_TEXT",
    "ACCENT",
    "ACCENT_TEXT",
    "GLOW",
    "RADIAL_1",
    "RADIAL_2",
    "USER_BUBBLE",
    "USER_BUBBLE_TEXT",
    "ASSISTANT_BUBBLE",
    "ASSISTANT_BUBBLE_TEXT",
    "BUBBLE_BORDER",
)


# ==========================================================
# KOYU
# ==========================================================

DARK_THEME = {
    "APP_BACKGROUND": "#000000",
    "APP_TEXT": "#f5f5f5",
    "SECONDARY_TEXT": "#a1a1aa",
    "BORDER": "#27272a",

    "CARD_BACKGROUND": "#0d0d0f",
    "SIDEBAR_BACKGROUND": "#050505",

    "BUTTON_BACKGROUND": "#0a0a0a",
    "BUTTON_HOVER": "#18181b",

    "INPUT_BACKGROUND": "#0d0d0f",
    "INPUT_TEXT": "#ffffff",

    "ACCENT": "#ffffff",
    "ACCENT_TEXT": "#000000",

    "GLOW": "rgba(255,255,255,0.07)",
    "RADIAL_1": "rgba(255,255,255,0.035)",
    "RADIAL_2": "rgba(120,120,140,0.025)",

    "USER_BUBBLE": "#ffffff",
    "USER_BUBBLE_TEXT": "#000000",

    "ASSISTANT_BUBBLE": "#0d0d0f",
    "ASSISTANT_BUBBLE_TEXT": "#f5f5f5",

    "BUBBLE_BORDER": "#27272a",
}


# ==========================================================
# AÇIK
# ==========================================================

LIGHT_THEME = {
    "APP_BACKGROUND": "#f5f5f7",
    "APP_TEXT": "#111111",
    "SECONDARY_TEXT": "#4b4b52",
    "BORDER": "#d1d1d6",

    "CARD_BACKGROUND": "#ffffff",
    "SIDEBAR_BACKGROUND": "#e9e9ec",

    "BUTTON_BACKGROUND": "#ffffff",
    "BUTTON_HOVER": "#dedee3",

    "INPUT_BACKGROUND": "#ffffff",
    "INPUT_TEXT": "#111111",

    "ACCENT": "#111111",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(0,0,0,0.06)",
    "RADIAL_1": "rgba(0,0,0,0.035)",
    "RADIAL_2": "rgba(80,80,100,0.025)",

    "USER_BUBBLE": "#111111",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#ffffff",
    "ASSISTANT_BUBBLE_TEXT": "#111111",

    "BUBBLE_BORDER": "#d1d1d6",
}


# ==========================================================
# MOR
# ==========================================================

PURPLE_THEME = {
    "APP_BACKGROUND": "#f5f0ff",
    "APP_TEXT": "#24113f",
    "SECONDARY_TEXT": "#5f4a78",
    "BORDER": "#d8c8ed",

    "CARD_BACKGROUND": "#ffffff",
    "SIDEBAR_BACKGROUND": "#ebe1f8",

    "BUTTON_BACKGROUND": "#ffffff",
    "BUTTON_HOVER": "#ded0ef",

    "INPUT_BACKGROUND": "#ffffff",
    "INPUT_TEXT": "#24113f",

    "ACCENT": "#7c3aed",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(124,58,237,0.12)",
    "RADIAL_1": "rgba(124,58,237,0.10)",
    "RADIAL_2": "rgba(168,85,247,0.07)",

    "USER_BUBBLE": "#7c3aed",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#ffffff",
    "ASSISTANT_BUBBLE_TEXT": "#24113f",

    "BUBBLE_BORDER": "#d8c8ed",
}


# ==========================================================
# KOYU MOR
# ==========================================================

DARK_PURPLE_THEME = {
    "APP_BACKGROUND": "#10051c",
    "APP_TEXT": "#f7f1ff",
    "SECONDARY_TEXT": "#c2a9d8",
    "BORDER": "#39204d",

    "CARD_BACKGROUND": "#170a24",
    "SIDEBAR_BACKGROUND": "#0c0315",

    "BUTTON_BACKGROUND": "#160820",
    "BUTTON_HOVER": "#281037",

    "INPUT_BACKGROUND": "#170a24",
    "INPUT_TEXT": "#ffffff",

    "ACCENT": "#a855f7",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(168,85,247,0.15)",
    "RADIAL_1": "rgba(168,85,247,0.12)",
    "RADIAL_2": "rgba(126,34,206,0.08)",

    "USER_BUBBLE": "#a855f7",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#170a24",
    "ASSISTANT_BUBBLE_TEXT": "#f7f1ff",

    "BUBBLE_BORDER": "#39204d",
}


# ==========================================================
# MAVİ
# ==========================================================

BLUE_THEME = {
    "APP_BACKGROUND": "#eef6ff",
    "APP_TEXT": "#10233f",
    "SECONDARY_TEXT": "#50657f",
    "BORDER": "#c7d9ee",

    "CARD_BACKGROUND": "#ffffff",
    "SIDEBAR_BACKGROUND": "#e1edfa",

    "BUTTON_BACKGROUND": "#ffffff",
    "BUTTON_HOVER": "#d5e4f5",

    "INPUT_BACKGROUND": "#ffffff",
    "INPUT_TEXT": "#10233f",

    "ACCENT": "#2563eb",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(37,99,235,0.10)",
    "RADIAL_1": "rgba(37,99,235,0.09)",
    "RADIAL_2": "rgba(14,165,233,0.06)",

    "USER_BUBBLE": "#2563eb",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#ffffff",
    "ASSISTANT_BUBBLE_TEXT": "#10233f",

    "BUBBLE_BORDER": "#c7d9ee",
}


# ==========================================================
# GECE MAVİSİ
# ==========================================================

NIGHT_BLUE_THEME = {
    "APP_BACKGROUND": "#06111f",
    "APP_TEXT": "#edf6ff",
    "SECONDARY_TEXT": "#9eb4ca",
    "BORDER": "#18304a",

    "CARD_BACKGROUND": "#0a1929",
    "SIDEBAR_BACKGROUND": "#040c16",

    "BUTTON_BACKGROUND": "#091726",
    "BUTTON_HOVER": "#10283e",

    "INPUT_BACKGROUND": "#0a1929",
    "INPUT_TEXT": "#ffffff",

    "ACCENT": "#3b82f6",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(59,130,246,0.15)",
    "RADIAL_1": "rgba(59,130,246,0.12)",
    "RADIAL_2": "rgba(14,165,233,0.08)",

    "USER_BUBBLE": "#3b82f6",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#0a1929",
    "ASSISTANT_BUBBLE_TEXT": "#edf6ff",

    "BUBBLE_BORDER": "#18304a",
}


# ==========================================================
# ZÜMRÜT
# ==========================================================

EMERALD_THEME = {
    "APP_BACKGROUND": "#f0fdf8",
    "APP_TEXT": "#0f2920",
    "SECONDARY_TEXT": "#527066",
    "BORDER": "#c4e5d9",

    "CARD_BACKGROUND": "#ffffff",
    "SIDEBAR_BACKGROUND": "#e2f5ed",

    "BUTTON_BACKGROUND": "#ffffff",
    "BUTTON_HOVER": "#d4eee4",

    "INPUT_BACKGROUND": "#ffffff",
    "INPUT_TEXT": "#0f2920",

    "ACCENT": "#059669",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(5,150,105,0.11)",
    "RADIAL_1": "rgba(5,150,105,0.08)",
    "RADIAL_2": "rgba(16,185,129,0.06)",

    "USER_BUBBLE": "#059669",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#ffffff",
    "ASSISTANT_BUBBLE_TEXT": "#0f2920",

    "BUBBLE_BORDER": "#c4e5d9",
}


# ==========================================================
# KOYU ZÜMRÜT
# ==========================================================

DARK_EMERALD_THEME = {
    "APP_BACKGROUND": "#031611",
    "APP_TEXT": "#ecfdf5",
    "SECONDARY_TEXT": "#91b8aa",
    "BORDER": "#16483a",

    "CARD_BACKGROUND": "#071f18",
    "SIDEBAR_BACKGROUND": "#020d09",

    "BUTTON_BACKGROUND": "#061b15",
    "BUTTON_HOVER": "#0d3025",

    "INPUT_BACKGROUND": "#071f18",
    "INPUT_TEXT": "#ffffff",

    "ACCENT": "#10b981",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(16,185,129,0.15)",
    "RADIAL_1": "rgba(16,185,129,0.11)",
    "RADIAL_2": "rgba(5,150,105,0.08)",

    "USER_BUBBLE": "#10b981",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#071f18",
    "ASSISTANT_BUBBLE_TEXT": "#ecfdf5",

    "BUBBLE_BORDER": "#16483a",
}


# ==========================================================
# KIRMIZI / SİYAH
# ==========================================================

CRIMSON_THEME = {
    "APP_BACKGROUND": "#120708",
    "APP_TEXT": "#fff1f2",
    "SECONDARY_TEXT": "#c9a2a6",
    "BORDER": "#452024",

    "CARD_BACKGROUND": "#1a0b0d",
    "SIDEBAR_BACKGROUND": "#0c0405",

    "BUTTON_BACKGROUND": "#170809",
    "BUTTON_HOVER": "#2a1013",

    "INPUT_BACKGROUND": "#1a0b0d",
    "INPUT_TEXT": "#ffffff",

    "ACCENT": "#ef4444",
    "ACCENT_TEXT": "#ffffff",

    "GLOW": "rgba(239,68,68,0.15)",
    "RADIAL_1": "rgba(239,68,68,0.10)",
    "RADIAL_2": "rgba(190,24,93,0.07)",

    "USER_BUBBLE": "#ef4444",
    "USER_BUBBLE_TEXT": "#ffffff",

    "ASSISTANT_BUBBLE": "#1a0b0d",
    "ASSISTANT_BUBBLE_TEXT": "#fff1f2",

    "BUBBLE_BORDER": "#452024",
}


# ==========================================================
# TEMA REGISTRY
# ==========================================================

THEMES = {
    "Koyu": DARK_THEME,
    "Açık": LIGHT_THEME,
    "Mor": PURPLE_THEME,
    "Koyu Mor": DARK_PURPLE_THEME,
    "Mavi": BLUE_THEME,
    "Gece Mavisi": NIGHT_BLUE_THEME,
    "Zümrüt": EMERALD_THEME,
    "Koyu Zümrüt": DARK_EMERALD_THEME,
    "Kızıl": CRIMSON_THEME,
}


# ==========================================================
# VARSAYILAN TEMA
# ==========================================================

DEFAULT_THEME_NAME = "Koyu"


# ==========================================================
# TEMA YARDIMCILARI
# ==========================================================

def get_theme(name: str | None = None) -> dict[str, str]:
    """
    İstenen temayı döndürür.

    Geçersiz veya boş bir tema adı verilirse varsayılan
    tema kullanılır.

    Kopya döndürülmesinin sebebi, UI katmanının registry
    içerisindeki orijinal temayı yanlışlıkla değiştirmesini
    engellemektir.
    """

    theme_name = name or DEFAULT_THEME_NAME

    theme = THEMES.get(
        theme_name,
        THEMES[DEFAULT_THEME_NAME],
    )

    return deepcopy(theme)


def get_theme_names() -> list[str]:
    """Kullanılabilir tema isimlerini döndürür."""

    return list(THEMES.keys())


def has_theme(name: str) -> bool:
    """Bir temanın mevcut olup olmadığını kontrol eder."""

    return name in THEMES


def validate_theme(theme: dict[str, str]) -> bool:
    """
    Bir temanın gerekli bütün renk değişkenlerini içerip
    içermediğini kontrol eder.
    """

    return all(
        key in theme
        for key in THEME_KEYS
    )


def register_theme(
    name: str,
    theme: dict[str, str],
    *,
    overwrite: bool = False,
) -> None:
    """
    Sisteme yeni tema ekler.

    Örnek:

        register_theme(
            "Cyber",
            {
                ...
            }
        )

    Yeni temanın mevcut UI sisteminin ihtiyaç duyduğu
    bütün değişkenleri içermesi gerekir.
    """

    if not name or not name.strip():
        raise ValueError(
            "Tema adı boş olamaz."
        )

    if not validate_theme(theme):
        missing_keys = [
            key
            for key in THEME_KEYS
            if key not in theme
        ]

        raise ValueError(
            "Tema eksik değişkenler içeriyor: "
            + ", ".join(missing_keys)
        )

    if (
        name in THEMES
        and not overwrite
    ):
        raise ValueError(
            f"'{name}' adlı tema zaten mevcut."
        )

    THEMES[name] = deepcopy(theme)


# ==========================================================
# TEMA EXPORT
# ==========================================================

__all__ = [
    "THEMES",
    "THEME_KEYS",
    "DEFAULT_THEME_NAME",
    "get_theme",
    "get_theme_names",
    "has_theme",
    "validate_theme",
    "register_theme",
]
