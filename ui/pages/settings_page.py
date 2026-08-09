import streamlit as st


# ==========================================================
# AYARLAR SAYFASI
# ==========================================================


def render_settings_page(logo_path):
    """
    Obeyy ayarlar sayfasını oluşturur.

    Args:
        logo_path: Obeyy logo dosyasının yolu.
    """

    # ------------------------------------------------------
    # BAŞLIK
    # ------------------------------------------------------

    st.markdown(
        """
        <div class="obeyy-title">
            ⚙️ Ayarlar
        </div>

        <div class="obeyy-subtitle">
            Obeyy'nin görünümünü ve çalışma şeklini özelleştir.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    # ======================================================
    # GÖRÜNÜM
    # ======================================================

    st.markdown(
        "### 🎨 Görünüm"
    )

    st.markdown(
        """
        <div class="settings-card">
            <b>Arayüz teması</b><br>
            Obeyy'nin renklerini ve genel görünümünü değiştir.
        </div>
        """,
        unsafe_allow_html=True,
    )

    theme_names = [
        "Koyu",
        "Açık",
        "Mor",
        "Koyu Mor",
        "Mavi",
        "Gece Mavisi",
    ]

    current_appearance = st.session_state.get(
        "appearance",
        "Koyu",
    )

    # Session'daki tema artık listede bulunmuyorsa
    # güvenli şekilde varsayılan temaya dön.
    if current_appearance not in theme_names:
        current_appearance = "Koyu"
        st.session_state.appearance = current_appearance

    selected_appearance = st.selectbox(
        "Tema",
        theme_names,
        index=theme_names.index(
            current_appearance
        ),
    )

    if selected_appearance != st.session_state.appearance:

        st.session_state.appearance = (
            selected_appearance
        )

        st.rerun()

    # ======================================================
    # KOMPAKT MOD
    # ======================================================

    st.markdown(
        "### 📐 Arayüz"
    )

    compact_mode = st.session_state.get(
        "compact_mode",
        False,
    )

    compact_value = st.toggle(
        "Kompakt sohbet görünümü",
        value=compact_mode,
        help=(
            "Mesaj alanını daha dar ve yoğun "
            "hale getir."
        ),
    )

    if compact_value != st.session_state.compact_mode:

        st.session_state.compact_mode = (
            compact_value
        )

        st.rerun()

    # ======================================================
    # OBEYY
    # ======================================================

    st.markdown(
        "### 🤖 Obeyy"
    )

    if logo_path.exists():

        st.image(
            str(logo_path),
            width=120,
        )

        st.caption(
            "Obeyy logosu"
        )

    else:

        st.warning(
            "Logo bulunamadı: assets/obeyy_logo.png"
        )

    # ======================================================
    # ALT BİLGİ
    # ======================================================

    st.divider()

    st.caption(
        "Obeyy • Faz 5 • Arayüz ve Kalite Kontrol"
    )

