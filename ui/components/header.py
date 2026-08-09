# ui/components/header.py

from __future__ import annotations

from pathlib import Path
from typing import Optional

import streamlit as st


# ==========================================================
# HEADER
# ==========================================================

def render_header(
    logo_path: Optional[Path] = None,
    title: str = "OBEYY",
    subtitle: str = "Intelligent AI Assistant",
    conversation_title: Optional[str] = None,
) -> None:
    """
    Obeyy uygulamasının ana header bölümünü oluşturur.

    Sorumluluklar:
    - Logo
    - Ana uygulama başlığı
    - Alt başlık
    - Aktif konuşma başlığı
    """

    # ------------------------------------------------------
    # HEADER CONTAINER
    # ------------------------------------------------------

    header_col1, header_col2 = st.columns(
        [1, 10],
        vertical_alignment="center",
    )

    # ------------------------------------------------------
    # LOGO
    # ------------------------------------------------------

    with header_col1:

        render_logo(
            logo_path=logo_path,
        )

    # ------------------------------------------------------
    # BAŞLIK
    # ------------------------------------------------------

    with header_col2:

        render_title(
            title=title,
            subtitle=subtitle,
            conversation_title=conversation_title,
        )


# ==========================================================
# LOGO
# ==========================================================

def render_logo(
    logo_path: Optional[Path],
    width: int = 64,
) -> None:
    """
    Header logosunu oluşturur.

    Logo bulunamazsa boş alan bırakır;
    uygulamanın çalışmasını engellemez.
    """

    if logo_path is None:
        return

    if not logo_path.exists():
        return

    st.image(
        str(logo_path),
        width=width,
    )


# ==========================================================
# TITLE
# ==========================================================

def render_title(
    title: str,
    subtitle: str,
    conversation_title: Optional[str] = None,
) -> None:
    """
    Header başlık alanını oluşturur.
    """

    safe_title = escape_html(
        title
    )

    safe_subtitle = escape_html(
        subtitle
    )

    # ------------------------------------------------------
    # ANA BAŞLIK
    # ------------------------------------------------------

    st.markdown(
        f"""
        <div class="obeyy-title">
            {safe_title}
        </div>

        <div class="obeyy-subtitle">
            {safe_subtitle}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------
    # AKTİF KONUŞMA
    # ------------------------------------------------------

    if conversation_title:

        normalized_title = (
            conversation_title.strip()
        )

        if normalized_title:

            st.markdown(
                f"""
                <div class="header-conversation">
                    <span class="header-conversation-dot">
                        ●
                    </span>

                    <span>
                        {escape_html(normalized_title)}
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ==========================================================
# SIMPLE HEADER
# ==========================================================

def render_simple_header(
    title: str,
    subtitle: Optional[str] = None,
    logo_path: Optional[Path] = None,
) -> None:
    """
    Sayfa bazlı basit header.

    Hafıza / Ayarlar gibi sayfalarda kullanılabilir.
    """

    header_col1, header_col2 = st.columns(
        [1, 10],
        vertical_alignment="center",
    )

    with header_col1:

        render_logo(
            logo_path=logo_path,
            width=56,
        )

    with header_col2:

        st.markdown(
            f"""
            <div class="obeyy-title">
                {escape_html(title)}
            </div>
            """,
            unsafe_allow_html=True,
        )

        if subtitle:

            st.markdown(
                f"""
                <div class="obeyy-subtitle">
                    {escape_html(subtitle)}
                </div>
                """,
                unsafe_allow_html=True,
            )


# ==========================================================
# DIVIDER
# ==========================================================

def render_header_divider() -> None:
    """
    Header ile içerik arasına ayraç koyar.
    """

    st.divider()


# ==========================================================
# HTML ESCAPE
# ==========================================================

def escape_html(
    value: str,
) -> str:
    """
    Header içerisinde gösterilecek metni
    HTML açısından güvenli hale getirir.
    """

    return (
        value
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#039;")
    )

