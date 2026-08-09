"""
Obeyy UI — Cards
================

Tekrarlanabilir kart ve içerik bileşenleri.

Bu dosya:
- Chat mesaj kartlarını
- Boş sohbet ekranını
- Hafıza kartlarını
- Bilgi / durum kartlarını
- Basit UI kartlarını

merkezi şekilde yönetir.

NOT:
Bu dosya veritabanı işlemi yapmaz.
Database veya Agent bağımlılığı içermez.
Sadece kendisine verilen veriyi görüntüler.
"""

from __future__ import annotations

from typing import Any, Callable, Optional

import streamlit as st


# ==========================================================
# SABİTLER
# ==========================================================

DEFAULT_USER_AVATAR = "👤"
DEFAULT_ASSISTANT_AVATAR = "🤖"
DEFAULT_MEMORY_ICON = "🧠"

MAX_MESSAGE_WIDTH = 900
MAX_MEMORY_VALUE_LENGTH = 500


# ==========================================================
# YARDIMCI FONKSİYONLAR
# ==========================================================

def _safe_text(value: Any, fallback: str = "") -> str:
    """
    Değeri güvenli şekilde string'e çevirir.
    """
    if value is None:
        return fallback

    return str(value).strip()


def _truncate_text(
    text: str,
    max_length: int,
    suffix: str = "...",
) -> str:
    """
    Uzun metinleri kontrollü şekilde kısaltır.
    """
    text = _safe_text(text)

    if len(text) <= max_length:
        return text

    return text[: max_length - len(suffix)].rstrip() + suffix


# ==========================================================
# CHAT MESSAGE CARD
# ==========================================================

def render_message_card(
    role: str,
    content: str,
    *,
    avatar: Optional[str] = None,
) -> None:
    """
    Tek bir chat mesajını görüntüler.

    Parameters
    ----------
    role:
        'user' veya 'assistant'.

    content:
        Mesaj içeriği.

    avatar:
        İsteğe bağlı özel avatar.
    """

    role = _safe_text(role).lower()
    content = _safe_text(content)

    if not content:
        return

    if role == "user":

        message_avatar = (
            avatar
            if avatar is not None
            else DEFAULT_USER_AVATAR
        )

        with st.chat_message(
            "user",
            avatar=message_avatar,
        ):
            st.markdown(content)

        return

    if role == "assistant":

        message_avatar = (
            avatar
            if avatar is not None
            else DEFAULT_ASSISTANT_AVATAR
        )

        with st.chat_message(
            "assistant",
            avatar=message_avatar,
        ):
            st.markdown(content)

        return

    # Bilinmeyen roller için güvenli fallback.
    with st.chat_message(
        "assistant",
        avatar=avatar or DEFAULT_ASSISTANT_AVATAR,
    ):
        st.markdown(content)


# ==========================================================
# CHAT MESSAGE LIST
# ==========================================================

def render_messages(
    messages: list[Any],
) -> None:
    """
    Verilen mesaj listesini sırayla görüntüler.

    Database'den gelen dictionary / sqlite Row
    benzeri nesnelerle çalışabilir.
    """

    if not messages:
        render_empty_chat()
        return

    for message in messages:

        try:
            role = message["role"]
            content = message["content"]
        except (KeyError, TypeError):
            continue

        render_message_card(
            role=role,
            content=content,
        )


# ==========================================================
# EMPTY CHAT
# ==========================================================

def render_empty_chat(
    *,
    title: str = "◉ Obeyy",
    subtitle: str = "Sana nasıl yardımcı olabilirim?",
) -> None:
    """
    Henüz mesaj olmayan sohbet ekranını görüntüler.
    """

    st.markdown(
        """
        <div class="obeyy-empty-space"></div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="obeyy-empty-chat">
            <div class="obeyy-empty-logo">
                ◉
            </div>

            <div class="obeyy-empty-title">
                {title}
            </div>

            <div class="obeyy-empty-subtitle">
                {subtitle}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# MEMORY CARD
# ==========================================================

def render_memory_card(
    memory: Any,
    *,
    on_edit: Optional[Callable[[Any], None]] = None,
    on_delete: Optional[Callable[[Any], None]] = None,
) -> None:
    """
    Tek bir hafıza kaydını kart olarak görüntüler.

    Database işlemlerini kendisi yapmaz.
    Düzenleme / silme callback üzerinden dışarıya bırakılır.
    """

    try:
        memory_id = memory["id"]
        key = memory["key"]
        value = memory["value"]
        memory_type = memory["memory_type"]
        importance = memory["importance"]

    except (KeyError, TypeError):
        return

    key = _safe_text(key, "Adsız Hafıza")
    value = _safe_text(value)
    memory_type = _safe_text(memory_type, "Bilinmiyor")

    try:
        importance_value = float(importance)
    except (TypeError, ValueError):
        importance_value = 0.0

    importance_value = max(
        0.0,
        min(1.0, importance_value),
    )

    with st.container(
        border=True,
    ):

        # --------------------------------------------------
        # BAŞLIK
        # --------------------------------------------------

        st.markdown(
            f"""
            <div class="memory-card-title">
                <span class="memory-card-icon">
                    {DEFAULT_MEMORY_ICON}
                </span>

                <span>
                    {key}
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # --------------------------------------------------
        # DEĞER
        # --------------------------------------------------

        st.markdown(
            f"""
            <div class="memory-card-value">
                {_truncate_text(
                    value,
                    MAX_MEMORY_VALUE_LENGTH,
                )}
            </div>
            """,
            unsafe_allow_html=True,
        )

        # --------------------------------------------------
        # META
        # --------------------------------------------------

        st.caption(
            f"Tür: {memory_type}  •  "
            f"Önem: {importance_value:.1f}"
        )

        # --------------------------------------------------
        # ÖNEM GÖSTERGESİ
        # --------------------------------------------------

        st.progress(
            importance_value,
            text=f"Hafıza önemi %{int(importance_value * 100)}",
        )

        # --------------------------------------------------
        # AKSİYONLAR
        # --------------------------------------------------

        col_edit, col_delete = st.columns(
            [1, 1],
            gap="small",
        )

        with col_edit:

            if st.button(
                "✏️ Düzenle",
                key=f"edit_memory_card_{memory_id}",
                use_container_width=True,
            ):

                if on_edit:
                    on_edit(memory_id)

        with col_delete:

            if st.button(
                "🗑️ Sil",
                key=f"delete_memory_card_{memory_id}",
                use_container_width=True,
            ):

                if on_delete:
                    on_delete(memory_id)


# ==========================================================
# INFO CARD
# ==========================================================

def render_info_card(
    title: str,
    description: str,
    *,
    icon: str = "ℹ️",
) -> None:
    """
    Genel amaçlı bilgi kartı.
    """

    title = _safe_text(title)
    description = _safe_text(description)

    st.markdown(
        f"""
        <div class="obeyy-info-card">

            <div class="obeyy-info-card-header">
                <span class="obeyy-info-card-icon">
                    {icon}
                </span>

                <span class="obeyy-info-card-title">
                    {title}
                </span>
            </div>

            <div class="obeyy-info-card-description">
                {description}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# STATUS CARD
# ==========================================================

def render_status_card(
    title: str,
    value: str,
    *,
    status: str = "neutral",
    icon: str = "●",
) -> None:
    """
    Küçük durum / istatistik kartı.

    status:
        success
        warning
        error
        neutral
    """

    valid_statuses = {
        "success",
        "warning",
        "error",
        "neutral",
    }

    if status not in valid_statuses:
        status = "neutral"

    title = _safe_text(title)
    value = _safe_text(value)

    st.markdown(
        f"""
        <div class="obeyy-status-card {status}">

            <div class="obeyy-status-icon">
                {icon}
            </div>

            <div class="obeyy-status-content">

                <div class="obeyy-status-title">
                    {title}
                </div>

                <div class="obeyy-status-value">
                    {value}
                </div>

            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# FEATURE CARD
# ==========================================================

def render_feature_card(
    title: str,
    description: str,
    *,
    icon: str = "✨",
) -> None:
    """
    Özellik / yetenek tanıtım kartı.
    """

    title = _safe_text(title)
    description = _safe_text(description)

    st.markdown(
        f"""
        <div class="obeyy-feature-card">

            <div class="obeyy-feature-icon">
                {icon}
            </div>

            <div class="obeyy-feature-content">

                <div class="obeyy-feature-title">
                    {title}
                </div>

                <div class="obeyy-feature-description">
                    {description}
                </div>

            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# CONVERSATION PREVIEW CARD
# ==========================================================

def render_conversation_preview(
    title: str,
    *,
    preview: str = "",
    active: bool = False,
    icon: str = "💬",
) -> None:
    """
    Sohbet listelerinde kullanılabilecek
    salt görsel önizleme kartı.
    """

    title = _truncate_text(
        _safe_text(title, "Bir şey sor..."),
        40,
    )

    preview = _truncate_text(
        _safe_text(preview),
        70,
    )

    active_class = "active" if active else ""

    preview_html = ""

    if preview:
        preview_html = f"""
        <div class="conversation-preview-text">
            {preview}
        </div>
        """

    st.markdown(
        f"""
        <div class="
            obeyy-conversation-card
            {active_class}
        ">

            <div class="conversation-card-icon">
                {icon}
            </div>

            <div class="conversation-card-content">

                <div class="conversation-card-title">
                    {title}
                </div>

                {preview_html}

            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# WELCOME FEATURE CARDS
# ==========================================================

def render_welcome_features() -> None:
    """
    Yeni sohbet ekranında gösterilebilecek
    hazır Obeyy yetenek kartları.
    """

    col1, col2, col3 = st.columns(
        3,
        gap="medium",
    )

    with col1:

        render_feature_card(
            title="Akıllı Sohbet",
            description=(
                "Sorularını anlayıp bağlama göre "
                "yanıtlar üretir."
            ),
            icon="💬",
        )

    with col2:

        render_feature_card(
            title="Hafıza",
            description=(
                "Önemli bilgileri saklayarak "
                "daha tutarlı konuşmalar sağlar."
            ),
            icon="🧠",
        )

    with col3:

        render_feature_card(
            title="Araçlar",
            description=(
                "Hesaplama gibi yardımcı araçları "
                "gerektiğinde kullanabilir."
            ),
            icon="⚡",
        )


# ==========================================================
# ERROR CARD
# ==========================================================

def render_error_card(
    message: str,
    *,
    title: str = "Bir şeyler ters gitti",
) -> None:
    """
    Hata mesajını standart Obeyy kartı olarak gösterir.
    """

    st.markdown(
        f"""
        <div class="obeyy-error-card">

            <div class="obeyy-error-title">
                ❌ {title}
            </div>

            <div class="obeyy-error-message">
                {_safe_text(message)}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# SUCCESS CARD
# ==========================================================

def render_success_card(
    message: str,
    *,
    title: str = "Tamamlandı",
) -> None:
    """
    Başarılı işlemler için standart kart.
    """

    st.markdown(
        f"""
        <div class="obeyy-success-card">

            <div class="obeyy-success-title">
                ✅ {title}
            </div>

            <div class="obeyy-success-message">
                {_safe_text(message)}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# DIVIDER CARD
# ==========================================================

def render_section_card(
    title: str,
    description: str = "",
    *,
    icon: str = "◈",
) -> None:
    """
    Sayfa bölümlerinde kullanılabilecek
    başlık + açıklama kartı.
    """

    title = _safe_text(title)
    description = _safe_text(description)

    description_html = ""

    if description:
        description_html = f"""
        <div class="obeyy-section-description">
            {description}
        </div>
        """

    st.markdown(
        f"""
        <div class="obeyy-section-card">

            <div class="obeyy-section-header">

                <span class="obeyy-section-icon">
                    {icon}
                </span>

                <span class="obeyy-section-title">
                    {title}
                </span>

            </div>

            {description_html}

        </div>
        """,
        unsafe_allow_html=True,
    )
