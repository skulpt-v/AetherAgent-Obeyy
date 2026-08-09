import streamlit as st


def render_sidebar(
    database,
    logo_path,
    create_new_conversation,
    get_conversations,
    delete_conversation,
):
    """Obeyy sol sidebar arayüzünü oluşturur."""

    # ======================================================
    # SIDEBAR
    # ======================================================

    with st.sidebar:

        # --------------------------------------------------
        # LOGO
        # --------------------------------------------------

        if logo_path.exists():

            st.image(
                str(logo_path),
                width=58,
            )

        st.markdown(
            """
            <div class="logo-title">
                OBEYY
            </div>

            <div class="logo-subtitle">
                Intelligent AI Assistant
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        # --------------------------------------------------
        # YENİ SOHBET
        # --------------------------------------------------

        if st.button(
            "＋  Yeni Sohbet",
            use_container_width=True,
        ):

            create_new_conversation()

            st.rerun()

        # --------------------------------------------------
        # HAFIZA
        # --------------------------------------------------

        if st.button(
            "🧠  Hafıza",
            use_container_width=True,
        ):

            st.session_state.page = "memory"

            st.rerun()

        # --------------------------------------------------
        # AYARLAR
        # --------------------------------------------------

        if st.button(
            "⚙️  Ayarlar",
            use_container_width=True,
        ):

            st.session_state.page = "settings"

            st.rerun()

        # --------------------------------------------------
        # SOHBETE DÖN
        # --------------------------------------------------

        if st.session_state.page != "chat":

            if st.button(
                "←  Sohbete Dön",
                use_container_width=True,
            ):

                st.session_state.page = "chat"

                st.rerun()

        st.divider()

        # ==================================================
        # SOHBETLER
        # ==================================================

        st.markdown("### Sohbetler")

        conversations = get_conversations()

        if conversations:

            for conversation in conversations:

                conversation_id_item = (
                    conversation["id"]
                )

                # ------------------------------------------
                # SOHBET BAŞLIĞI
                # ------------------------------------------

                title = conversation["title"]

                if not title:
                    title = "Yeni Sohbet"

                # ------------------------------------------
                # AKTİF SOHBET
                # ------------------------------------------

                is_active = (
                    conversation_id_item
                    == st.session_state.conversation_id
                )

                # ------------------------------------------
                # BAŞLIK KISALTMA
                # ------------------------------------------

                display_title = title.strip()

                if len(display_title) > 32:

                    display_title = (
                        display_title[:32].rstrip()
                        + "..."
                    )

                # ------------------------------------------
                # SOHBET / SİLME BUTONLARI
                # ------------------------------------------

                col1, col2 = st.columns(
                    [5, 1],
                    gap="small",
                )

                # ------------------------------------------
                # SOHBETE GİR
                # ------------------------------------------

                with col1:

                    button_label = (
                        "● " + display_title
                        if is_active
                        else "○ " + display_title
                    )

                    if st.button(
                        button_label,
                        key=(
                            f"conversation_"
                            f"{conversation_id_item}"
                        ),
                        use_container_width=True,
                    ):

                        st.session_state.conversation_id = (
                            conversation_id_item
                        )

                        st.session_state.page = "chat"

                        st.rerun()

                # ------------------------------------------
                # SOHBETİ SİL
                # ------------------------------------------

                with col2:

                    if st.button(
                        "🗑️",
                        key=(
                            f"delete_"
                            f"{conversation_id_item}"
                        ),
                        help="Bu sohbeti sil",
                    ):

                        delete_conversation(
                            conversation_id_item
                        )

                        remaining = get_conversations()

                        # ----------------------------------
                        # Hiç sohbet kalmadıysa yeni oluştur.
                        # ----------------------------------

                        if not remaining:

                            create_new_conversation()

                        # ----------------------------------
                        # Silinen sohbet aktifse başka
                        # bir sohbete geç.
                        # ----------------------------------

                        elif (
                            st.session_state.get(
                                "conversation_id"
                            )
                            == conversation_id_item
                        ):

                            st.session_state.conversation_id = (
                                remaining[0]["id"]
                            )

                        st.session_state.page = "chat"

                        st.rerun()

        else:

            st.caption(
                "Henüz sohbet bulunmuyor."
            )

        # ==================================================
        # ALT BİLGİ
        # ==================================================

        st.divider()

        st.caption(
            "Obeyy • AI Assistant"
        )

