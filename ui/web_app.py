from pathlib import Path

import streamlit as st

from memory import Database
from core.agent import AetherAgent

from ui.css import inject_css
from ui.mobile_nav import render
from ui.sidebar import render_sidebar

from ui.pages.chat_page import render_chat_page
from ui.pages.memory_page import render_memory_page
from ui.pages.settings_page import render_settings_page

from ui.themes import (
    DEFAULT_THEME_NAME,
    get_theme,
)


# ==========================================================
# PROJE
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

LOGO_PATH = (
    BASE_DIR
    / "assets"
    / "obeyy_logo.png"
)


# ==========================================================
# SAYFA AYARLARI
# ==========================================================

st.set_page_config(
    page_title="Obeyy",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# SESSION STATE
# ==========================================================

if "page" not in st.session_state:
    st.session_state.page = "chat"

if "appearance" not in st.session_state:
    st.session_state.appearance = DEFAULT_THEME_NAME

if "compact_mode" not in st.session_state:
    st.session_state.compact_mode = False

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None


# ==========================================================
# DATABASE
# ==========================================================

@st.cache_resource
def get_database() -> Database:
    """
    Uygulamanın ortak Database instance'ını oluşturur.
    """

    return Database()


database = get_database()


# ==========================================================
# AGENT
# ==========================================================

@st.cache_resource
def get_agent(database: Database) -> AetherAgent:
    """
    Uygulamanın ortak AetherAgent instance'ını oluşturur.
    """

    return AetherAgent(database)


agent = get_agent(database)


# ==========================================================
# CONVERSATION HELPERS
# ==========================================================

def get_conversations():
    """
    Tüm konuşmaları getirir.
    """

    return database.get_conversations()


def create_new_conversation() -> int:
    """
    Yeni konuşma oluşturur ve aktif konuşmayı değiştirir.
    """

    conversation_id = database.create_conversation(
        title="Yeni Sohbet"
    )

    st.session_state.conversation_id = conversation_id
    st.session_state.page = "chat"

    return conversation_id


def delete_conversation(
    conversation_id: int,
) -> None:
    """
    Konuşmayı siler.

    Aktif konuşma silindiyse:
    - başka konuşma varsa onu seçer
    - hiç konuşma kalmadıysa yeni konuşma oluşturur
    """

    database.delete_conversation(
        conversation_id
    )

    # ------------------------------------------------------
    # Aktif konuşma silindiyse yeni konuşma seç
    # ------------------------------------------------------

    if (
        st.session_state.get("conversation_id")
        == conversation_id
    ):

        remaining = get_conversations()

        if remaining:

            st.session_state.conversation_id = (
                remaining[0]["id"]
            )

        else:

            create_new_conversation()


# ==========================================================
# İLK KONUŞMA
# ==========================================================

conversations = get_conversations()

if not conversations:

    create_new_conversation()

else:

    conversation_ids = {
        conversation["id"]
        for conversation in conversations
    }

    current_conversation_id = (
        st.session_state.get(
            "conversation_id"
        )
    )

    if (
        current_conversation_id is None
        or current_conversation_id
        not in conversation_ids
    ):

        st.session_state.conversation_id = (
            conversations[0]["id"]
        )


# ==========================================================
# TEMA
# ==========================================================

active_theme = get_theme(
    st.session_state.appearance
)


# ==========================================================
# CSS
# ==========================================================

inject_css(
    theme=active_theme,
    compact_mode=st.session_state.compact_mode,
)


# ==========================================================
# SIDEBAR
# ==========================================================

render_sidebar(
    database=database,
    logo_path=LOGO_PATH,
    create_new_conversation=create_new_conversation,
    get_conversations=get_conversations,
    delete_conversation=delete_conversation,
)


# ==========================================================
# SAYFA ROUTING
# ==========================================================

current_page = st.session_state.page


# ==========================================================
# CHAT
# ==========================================================

if current_page == "chat":

    render_chat_page(
        database=database,
        agent=agent,
        conversation_id=(
            st.session_state.conversation_id
        ),
        logo_path=LOGO_PATH,
    )


# ==========================================================
# MEMORY
# ==========================================================

elif current_page == "memory":

    render_memory_page(
        database=database,
    )


# ==========================================================
# SETTINGS
# ==========================================================

elif current_page == "settings":

    render_settings_page(
        logo_path=LOGO_PATH,
    )


# ==========================================================
# BİLİNMEYEN SAYFA
# ==========================================================

else:

    st.session_state.page = "chat"

    st.rerun()


# ==========================================================
# MOBİL NAVİGASYON
# ==========================================================

render()