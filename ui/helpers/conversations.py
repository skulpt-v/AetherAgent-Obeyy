import streamlit as st


# ==========================================================
# SABİTLER
# ==========================================================

DEFAULT_TITLE = "Yeni Sohbet"
EMPTY_TITLE = "Bir şey sor..."
MAX_TITLE_LENGTH = 40
MAX_DISPLAY_TITLE_LENGTH = 32


# ==========================================================
# YENİ SOHBET
# ==========================================================

def create_new_conversation(database):
    """
    Yeni bir sohbet oluşturur.

    Yeni oluşturulan sohbeti aktif hale getirir
    ve kullanıcıyı sohbet sayfasına yönlendirir.
    """

    conversation_id = database.create_conversation(
        title=DEFAULT_TITLE
    )

    st.session_state.conversation_id = conversation_id
    st.session_state.page = "chat"

    return conversation_id


# ==========================================================
# SOHBETLERİ GETİR
# ==========================================================

def get_conversations(database):
    """
    Tüm konuşmaları güncellenme tarihine göre
    yeniden eskiye doğru getirir.
    """

    cursor = database.connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            title,
            created_at,
            updated_at
        FROM conversations
        ORDER BY updated_at DESC
        """
    )

    return cursor.fetchall()


# ==========================================================
# AKTİF SOHBET ID
# ==========================================================

def get_conversation_id(database):
    """
    Aktif konuşma ID'sini getirir.

    Session state içerisinde aktif konuşma varsa
    onu kullanır.

    Yoksa:
    - Son konuşmayı kullanır.
    - Hiç konuşma yoksa yeni konuşma oluşturur.
    """

    if "conversation_id" not in st.session_state:

        latest_conversation = (
            database.get_latest_conversation()
        )

        if latest_conversation:

            st.session_state.conversation_id = (
                latest_conversation["id"]
            )

        else:

            st.session_state.conversation_id = (
                database.create_conversation(
                    title=DEFAULT_TITLE
                )
            )

    return st.session_state.conversation_id


# ==========================================================
# BAŞLIK OLUŞTUR
# ==========================================================

def generate_conversation_title(
    user_message: str,
) -> str:
    """
    İlk kullanıcı mesajından kısa bir
    sohbet başlığı oluşturur.
    """

    if not user_message:
        return DEFAULT_TITLE

    title = user_message.strip()

    if not title:
        return DEFAULT_TITLE

    # Satır sonlarını boşluğa çevir.
    title = title.replace("\n", " ")

    # Fazla boşlukları temizle.
    title = " ".join(title.split())

    # Başlığı sınırla.
    if len(title) > MAX_TITLE_LENGTH:

        title = (
            title[:MAX_TITLE_LENGTH]
            .rstrip()
            + "..."
        )

    return title


# ==========================================================
# SOHBET BAŞLIĞINI GÜNCELLE
# ==========================================================

def update_conversation_title_if_needed(
    database,
    conversation_id: int,
    user_message: str,
):
    """
    Sohbetin başlığı hâlâ 'Yeni Sohbet' ise
    ilk kullanıcı mesajından başlık oluşturur.
    """

    conversation = database.get_conversation(
        conversation_id
    )

    if not conversation:
        return

    current_title = conversation["title"]

    if (
        not current_title
        or current_title == DEFAULT_TITLE
    ):

        new_title = generate_conversation_title(
            user_message
        )

        database.update_conversation_title(
            conversation_id=conversation_id,
            title=new_title,
        )


# ==========================================================
# SOHBET BAŞLIĞINI GÖSTER
# ==========================================================

def get_display_title(
    database,
    conversation,
) -> str:
    """
    Sidebar'da gösterilecek sohbet başlığını döndürür.

    Boş 'Yeni Sohbet' kayıtlarını
    'Bir şey sor...' şeklinde gösterir.
    """

    conversation_id = conversation["id"]
    title = conversation["title"]

    if not title:
        return EMPTY_TITLE

    if title == DEFAULT_TITLE:

        messages = database.get_messages(
            conversation_id
        )

        if not messages:
            return EMPTY_TITLE

    return title


# ==========================================================
# BAŞLIĞI KISALT
# ==========================================================

def shorten_conversation_title(
    title: str,
) -> str:
    """
    Sidebar'da çok uzun başlıkları kısaltır.
    """

    if not title:
        return EMPTY_TITLE

    if len(title) <= MAX_DISPLAY_TITLE_LENGTH:
        return title

    return (
        title[:MAX_DISPLAY_TITLE_LENGTH].rstrip()
        + "..."
    )


# ==========================================================
# SOHBET SEÇ
# ==========================================================

def select_conversation(
    conversation_id: int,
):
    """
    Verilen sohbeti aktif hale getirir
    ve chat sayfasına geçer.
    """

    st.session_state.conversation_id = (
        conversation_id
    )

    st.session_state.page = "chat"


# ==========================================================
# SOHBET SİL
# ==========================================================

def delete_conversation(
    database,
    conversation_id: int,
):
    """
    Verilen konuşmayı siler.

    Silinen konuşma aktif konuşmaysa
    session state içerisindeki ID de temizlenir.
    """

    database.delete_conversation(
        conversation_id
    )

    if (
        "conversation_id" in st.session_state
        and
        st.session_state.conversation_id
        == conversation_id
    ):

        del st.session_state.conversation_id


# ==========================================================
# SİLME SONRASI AKTİF SOHBETİ AYARLA
# ==========================================================

def restore_active_conversation(database):
    """
    Aktif sohbet silindikten sonra yeni aktif sohbet seçer.

    Başka sohbetler varsa en güncel olanı seçer.
    Hiç sohbet kalmadıysa yeni sohbet oluşturur.
    """

    conversations = get_conversations(
        database
    )

    if conversations:

        st.session_state.conversation_id = (
            conversations[0]["id"]
        )

        st.session_state.page = "chat"

        return st.session_state.conversation_id

    return create_new_conversation(
        database
    )


# ==========================================================
# SOHBETİ SİL VE AKTİF SOHBETİ KORU
# ==========================================================

def remove_conversation(
    database,
    conversation_id: int,
):
    """
    Sohbeti siler.

    Eğer silinen sohbet aktif sohbetse,
    başka bir sohbeti aktif hale getirir.
    """

    was_active = (
        "conversation_id" in st.session_state
        and
        st.session_state.conversation_id
        == conversation_id
    )

    delete_conversation(
        database,
        conversation_id,
    )

    if was_active:

        restore_active_conversation(
            database
        )

