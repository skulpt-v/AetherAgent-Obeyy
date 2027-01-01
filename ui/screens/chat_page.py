import streamlit as st


def render_chat_page(
    database,
    agent,
    conversation_id,
    logo_path,
):
    """
    Obeyy ana sohbet sayfasını render eder.

    Bu modül yalnızca sohbet arayüzünden sorumludur.
    Agent, database ve aktif conversation dışarıdan sağlanır.
    """

    # ======================================================
    # ANA BAŞLIK
    # ======================================================

    header_col1, header_col2 = st.columns(
        [1, 10],
        vertical_alignment="center",
    )

    with header_col1:

        if logo_path.exists():

            st.image(
                str(logo_path),
                width=64,
            )

    with header_col2:

        st.markdown(
            """
            <div class="obeyy-title">
                OBEYY
            </div>

            <div class="obeyy-subtitle">
                Intelligent AI Assistant
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # ======================================================
    # MESAJLAR
    # ======================================================

    messages = database.get_messages(
        conversation_id
    )

    if not messages:

        # --------------------------------------------------
        # BOŞ SOHBET
        # --------------------------------------------------

        st.markdown(
            "<div style='height: 100px;'></div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            "## ◉ Obeyy"
        )

        st.caption(
            "Sana nasıl yardımcı olabilirim?"
        )

    else:

        # --------------------------------------------------
        # MESAJLARI GÖSTER
        # --------------------------------------------------

        for message in messages:

            role = message["role"]
            content = message["content"]

            # ----------------------------------------------
            # KULLANICI
            # ----------------------------------------------

            if role == "user":

                with st.chat_message(
                    "user",
                    avatar="👤",
                ):

                    st.markdown(
                        content
                    )

            # ----------------------------------------------
            # OBEYY
            # ----------------------------------------------

            elif role == "assistant":

                with st.chat_message(
                    "assistant",
                    avatar="🤖",
                ):

                    st.markdown(
                        content
                    )

    # ======================================================
    # CHAT INPUT
    # ======================================================

    user_message = st.chat_input(
        "Bir şey sor..."
    )

    if not user_message:
        return

    # ======================================================
    # OTOMATİK SOHBET BAŞLIĞI
    # ======================================================

    conversation = database.get_conversation(
        conversation_id
    )

    if conversation:

        current_title = conversation["title"]

        # Yalnızca ilk mesajda başlık oluştur.
        if current_title == "Yeni Sohbet":

            generated_title = " ".join(
                user_message.strip().split()
            )

            # Başlığı maksimum 45 karakter tut.
            if len(generated_title) > 45:

                generated_title = (
                    generated_title[:45].rstrip()
                    + "..."
                )

            # Güvenlik: mesaj boşsa varsayılan başlığı koru.
            if not generated_title:

                generated_title = "Yeni Sohbet"

            database.update_conversation_title(
                conversation_id=conversation_id,
                title=generated_title,
            )

    # ======================================================
    # KULLANICI MESAJI
    # ======================================================

    with st.chat_message(
        "user",
        avatar="👤",
    ):

        st.markdown(
            user_message
        )

    # ======================================================
    # OBEYY CEVABI
    # ======================================================

    with st.chat_message(
        "assistant",
        avatar="🤖",
    ):

        with st.spinner(
            "Obeyy düşünüyor..."
        ):

            try:

                response = agent.chat(
                    conversation_id=conversation_id,
                    user_message=user_message,
                )

                st.markdown(
                    response
                )

            except Exception as error:

                st.error(
                    f"Bir hata oluştu: {error}"
                )

    # ======================================================
    # YENİ MESAJLARI GÖSTER
    # ======================================================

    st.rerun()