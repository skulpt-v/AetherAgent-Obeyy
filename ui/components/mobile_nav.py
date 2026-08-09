import streamlit as st


# ==========================================================
# MOBİL ALT NAVİGASYON
# ==========================================================

def render_mobile_nav():
    """
    Mobil cihazlar için alt navigasyon menüsünü oluşturur.

    Mevcut session_state.page yapısını kullanır:
        chat
        memory
        settings
    """

    # ------------------------------------------------------
    # AKTİF SAYFA
    # ------------------------------------------------------

    current_page = st.session_state.get(
        "page",
        "chat",
    )

    # ------------------------------------------------------
    # MOBİL NAV
    # ------------------------------------------------------

    st.markdown(
        f"""
        <div class="mobile-nav">

            <div class="
                mobile-nav-item
                {"active" if current_page == "chat" else ""}
            ">
                <div class="mobile-nav-icon">
                    💬
                </div>

                <div class="mobile-nav-label">
                    Sohbet
                </div>
            </div>


            <div class="
                mobile-nav-item
                {"active" if current_page == "memory" else ""}
            ">
                <div class="mobile-nav-icon">
                    🧠
                </div>

                <div class="mobile-nav-label">
                    Hafıza
                </div>
            </div>


            <div class="
                mobile-nav-item
                {"active" if current_page == "settings" else ""}
            ">
                <div class="mobile-nav-icon">
                    ⚙️
                </div>

                <div class="mobile-nav-label">
                    Ayarlar
                </div>
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# MOBİL NAVİGASYON BUTONLARI
# ==========================================================

def render_mobile_nav_actions():
    """
    Mobil navigasyon için Streamlit butonlarını oluşturur.

    CSS tarafında butonlar mobil-nav'ın üzerine
    konumlandırılabilir. Böylece gerçek navigasyon
    işlevi korunur.
    """

    col1, col2, col3 = st.columns(
        3,
        gap="small",
    )

    # ------------------------------------------------------
    # SOHBET
    # ------------------------------------------------------

    with col1:

        if st.button(
            "💬\nSohbet",
            key="mobile_nav_chat",
            use_container_width=True,
        ):

            if st.session_state.page != "chat":

                st.session_state.page = "chat"

                st.rerun()

    # ------------------------------------------------------
    # HAFIZA
    # ------------------------------------------------------

    with col2:

        if st.button(
            "🧠\nHafıza",
            key="mobile_nav_memory",
            use_container_width=True,
        ):

            if st.session_state.page != "memory":

                st.session_state.page = "memory"

                st.rerun()

    # ------------------------------------------------------
    # AYARLAR
    # ------------------------------------------------------

    with col3:

        if st.button(
            "⚙️\nAyarlar",
            key="mobile_nav_settings",
            use_container_width=True,
        ):

            if st.session_state.page != "settings":

                st.session_state.page = "settings"

                st.rerun()


# ==========================================================
# ANA RENDER
# ==========================================================

def render():
    """
    Mobil alt navigasyonun ana giriş noktasıdır.
    """

    render_mobile_nav()
    render_mobile_nav_actions()

