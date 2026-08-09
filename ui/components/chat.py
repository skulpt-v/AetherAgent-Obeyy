# ui/components/chat.py

from __future__ import annotations

from typing import Any

import streamlit as st


# ==========================================================
# CHAT
# ==========================================================

def render_chat(
    database: Any,
    agent: Any,
    conversation_id: int,
) -> None:
    """
    Aktif sohbet ekranını oluşturur.

    Sorumluluklar:
    - Sohbet başlığını göstermek
    - Mesaj geçmişini göstermek
    - Boş sohbet ekranını göstermek
    - Kullanıcı mesajını almak
    - Agent'a mesaj göndermek
    - Agent cevabını göstermek
    """

    # ------------------------------------------------------
    # AKTİF KONUŞMA
    # ------------------------------------------------------

    conversation = database.get_conversation(
        conversation_id
    )

    conversation_title = "Yeni Sohbet"

    if conversation:
        conversation_title = (
            conversation["title"]
            or "Yeni Sohbet"
        )

    # ------------------------------------------------------
    # HEADER
    # ------------------------------------------------------

    render_chat_header(
        conversation_title=conversation_title,
    )

    st.divider()

    # ------------------------------------------------------
    # MESAJLAR
    # ------------------------------------------------------

    messages = database.get_messages(
        conversation_id
    )

    if messages:
        render_messages(
            messages=messages,
        )

    else:
        render_empty_chat()

    # ------------------------------------------------------
    # INPUT
    # ------------------------------------------------------

    handle_chat_input(
        database=database,
        agent=agent,
        conversation_id=conversation_id,
    )


# ==========================================================
# CHAT HEADER
# ==========================================================

def render_chat_header(
    conversation_title: str,
) -> None:
    """
    Aktif konuşmanın üst başlığını oluşturur.
    """

    col1, col2 = st.columns(
        [8, 2],
        vertical_alignment="center",
    )

    with col1:

        st.markdown(
            f"""
            <div class="chat-header">
                <div class="chat-header-title">
                    {escape_html(conversation_title)}
                </div>

                <div class="chat-header-subtitle">
                    Obeyy ile sohbet
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:

        compact_mode = st.session_state.get(
            "compact_mode",
            False,
        )

        mode_label = (
            "▣ Kompakt"
            if compact_mode
            else "▤ Rahat"
        )

        if st.button(
            mode_label,
            key="chat_compact_toggle",
            use_container_width=True,
            help="Mesaj yoğunluğunu değiştir",
        ):

            st.session_state.compact_mode = (
                not compact_mode
            )

            st.rerun()


# ==========================================================
# MESAJLAR
# ==========================================================

def render_messages(
    messages: list[Any],
) -> None:
    """
    Konuşma geçmişindeki tüm mesajları oluşturur.
    """

    compact_mode = st.session_state.get(
        "compact_mode",
        False,
    )

    if compact_mode:

        st.markdown(
            """
            <style>
                [data-testid="stChatMessage"] {
                    padding-top: 0.35rem;
                    padding-bottom: 0.35rem;
                }

                [data-testid="stChatMessageContent"] {
                    padding-top: 0.1rem;
                    padding-bottom: 0.1rem;
                }
            </style>
            """,
            unsafe_allow_html=True,
        )

    for message in messages:

        role = message["role"]
        content = message["content"]

        render_message(
            role=role,
            content=content,
        )


# ==========================================================
# TEK MESAJ
# ==========================================================

def render_message(
    role: str,
    content: str,
) -> None:
    """
    Tek bir mesajı role göre oluşturur.
    """

    if role == "user":

        with st.chat_message(
            "user",
            avatar="👤",
        ):

            st.markdown(content)

        return

    if role == "assistant":

        with st.chat_message(
            "assistant",
            avatar="🤖",
        ):

            st.markdown(content)

        return


# ==========================================================
# BOŞ CHAT
# ==========================================================

def render_empty_chat() -> None:
    """
    Henüz mesaj bulunmayan konuşmanın başlangıç ekranını oluşturur.
    """

    st.markdown(
        "<div style='height: 120px;'></div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="empty-chat">
            <div class="empty-chat-icon">
                ◉
            </div>

            <div class="empty-chat-title">
                Obeyy
            </div>

            <div class="empty-chat-subtitle">
                Sana nasıl yardımcı olabilirim?
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # ------------------------------------------------------
    # ÖNERİLER
    # ------------------------------------------------------

    render_chat_suggestions()


# ==========================================================
# CHAT ÖNERİLERİ
# ==========================================================

def render_chat_suggestions() -> None:
    """
    Boş sohbet ekranındaki hızlı başlangıç önerilerini gösterir.
    """

    suggestions = [
        "Bir konuyu açıkla",
        "Bir matematik sorusu çöz",
        "Kodumu incele",
        "Bir fikir geliştirelim",
    ]

    cols = st.columns(
        len(suggestions),
        gap="small",
    )

    for index, suggestion in enumerate(
        suggestions
    ):

        with cols[index]:

            if st.button(
                suggestion,
                key=f"chat_suggestion_{index}",
                use_container_width=True,
            ):

                st.session_state.chat_prefill = (
                    suggestion
                )

                st.rerun()


# ==========================================================
# CHAT INPUT
# ==========================================================

def handle_chat_input(
    database: Any,
    agent: Any,
    conversation_id: int,
) -> None:
    """
    Kullanıcı mesajını alır ve Agent'a gönderir.
    """

    prefilled_message = st.session_state.pop(
        "chat_prefill",
        None,
    )

    if prefilled_message:

        process_user_message(
            database=database,
            agent=agent,
            conversation_id=conversation_id,
            user_message=prefilled_message,
        )

        return

    user_message = st.chat_input(
        "Obeyy'ye bir şey sor..."
    )

    if not user_message:
        return

    process_user_message(
        database=database,
        agent=agent,
        conversation_id=conversation_id,
        user_message=user_message,
    )


# ==========================================================
# MESAJ İŞLEME
# ==========================================================

def process_user_message(
    database: Any,
    agent: Any,
    conversation_id: int,
    user_message: str,
) -> None:
    """
    Kullanıcı mesajını kaydeder/gösterir ve Agent cevabını üretir.
    """

    user_message = user_message.strip()

    if not user_message:
        return

    # ------------------------------------------------------
    # BAŞLIK
    # ------------------------------------------------------

    update_conversation_title_if_needed(
        database=database,
        conversation_id=conversation_id,
        user_message=user_message,
    )

    # ------------------------------------------------------
    # KULLANICI MESAJI
    # ------------------------------------------------------

    with st.chat_message(
        "user",
        avatar="👤",
    ):

        st.markdown(user_message)

    # ------------------------------------------------------
    # OBEYY
    # ------------------------------------------------------

    with st.chat_message(
        "assistant",
        avatar="🤖",
    ):

        try:

            with st.spinner(
                "Obeyy düşünüyor..."
            ):

                response = agent.chat(
                    conversation_id=conversation_id,
                    user_message=user_message,
                )

            if response:

                st.markdown(response)

            else:

                st.warning(
                    "Obeyy boş bir cevap döndürdü."
                )

        except Exception as error:

            st.error(
                "Obeyy cevap oluştururken bir "
                "hata ile karşılaştı."
            )

            with st.expander(
                "Hata ayrıntıları"
            ):

                st.code(
                    str(error)
                )

    # ------------------------------------------------------
    # YENİDEN ÇİZ
    # ------------------------------------------------------

    st.rerun()


# ==========================================================
# SOHBET BAŞLIĞI
# ==========================================================

def update_conversation_title_if_needed(
    database: Any,
    conversation_id: int,
    user_message: str,
) -> None:
    """
    Sohbetin ilk mesajını başlık olarak kullanır.
    """

    conversation = database.get_conversation(
        conversation_id
    )

    if not conversation:
        return

    current_title = conversation.get(
        "title"
    )

    if (
        current_title
        and current_title != "Yeni Sohbet"
    ):
        return

    new_title = generate_conversation_title(
        user_message
    )

    database.update_conversation_title(
        conversation_id=conversation_id,
        title=new_title,
    )


def generate_conversation_title(
    user_message: str,
) -> str:
    """
    Kullanıcı mesajından kısa ve okunabilir
    bir sohbet başlığı oluşturur.
    """

    title = user_message.strip()

    if not title:
        return "Yeni Sohbet"

    title = title.replace(
        "\n",
        " ",
    )

    title = " ".join(
        title.split()
    )

    if len(title) > 40:

        title = (
            title[:40].rstrip()
            + "..."
        )

    return title


# ==========================================================
# HTML GÜVENLİĞİ
# ==========================================================

def escape_html(
    value: str,
) -> str:
    """
    HTML içerisinde gösterilecek kullanıcı verisini
    güvenli hale getirir.
    """

    return (
        value
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#039;")
    )