import streamlit as st


# ==========================================================
# SESSION STATE VARSAYILANLARI
# ==========================================================

DEFAULT_SESSION_STATE = {
    "page": "chat",
    "appearance": "Koyu",
    "compact_mode": False,
}


# ==========================================================
# SESSION STATE BAŞLATMA
# ==========================================================

def initialize_session_state():
    """Gerekli Streamlit session state değerlerini oluşturur."""

    for key, default_value in DEFAULT_SESSION_STATE.items():

        if key not in st.session_state:
            st.session_state[key] = default_value


# ==========================================================
# SAYFA
# ==========================================================

def get_page() -> str:
    """Aktif sayfayı döndürür."""

    return st.session_state.get(
        "page",
        DEFAULT_SESSION_STATE["page"],
    )


def set_page(page: str):
    """Aktif sayfayı değiştirir."""

    st.session_state.page = page


# ==========================================================
# GÖRÜNÜM
# ==========================================================

def get_appearance() -> str:
    """Aktif tema adını döndürür."""

    return st.session_state.get(
        "appearance",
        DEFAULT_SESSION_STATE["appearance"],
    )


def set_appearance(appearance: str):
    """Aktif temayı değiştirir."""

    st.session_state.appearance = appearance


def is_compact_mode() -> bool:
    """Kompakt modun aktif olup olmadığını döndürür."""

    return st.session_state.get(
        "compact_mode",
        DEFAULT_SESSION_STATE["compact_mode"],
    )


def set_compact_mode(enabled: bool):
    """Kompakt modu açar veya kapatır."""

    st.session_state.compact_mode = enabled


# ==========================================================
# KONUŞMA
# ==========================================================

def has_conversation() -> bool:
    """Aktif bir konuşma ID'si bulunup bulunmadığını kontrol eder."""

    return (
        "conversation_id" in st.session_state
        and st.session_state.conversation_id is not None
    )


def get_conversation_id():
    """Aktif konuşma ID'sini döndürür."""

    return st.session_state.get("conversation_id")


def set_conversation_id(conversation_id: int):
    """Aktif konuşma ID'sini ayarlar."""

    st.session_state.conversation_id = conversation_id


def clear_conversation_id():
    """Aktif konuşma ID'sini session state'ten kaldırır."""

    st.session_state.pop(
        "conversation_id",
        None,
    )


# ==========================================================
# GENEL
# ==========================================================

def initialize():
    """
    Obeyy'nin gerekli session state değerlerini başlatır.

    web_app.py içerisinden uygulama başlarken
    bir kez çağrılması yeterlidir.
    """

    initialize_session_state()

