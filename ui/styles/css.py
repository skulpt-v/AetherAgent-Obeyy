from __future__ import annotations

import streamlit as st


def inject_css(theme: dict, compact_mode: bool = False) -> None:
    """
    Obeyy arayüzünün tüm CSS stillerini uygular.

    theme:
        themes.py tarafından sağlanan aktif tema sözlüğü.

    compact_mode:
        Kompakt sohbet görünümünü aktif eder.

    Sidebar davranışı:
        - Masaüstünde sidebar sürekli açık.
        - Mobilde sidebar açılıp kapanabilir.
    """

    # ======================================================
    # TEMA DEĞİŞKENLERİ
    # ======================================================

    APP_BACKGROUND = theme["APP_BACKGROUND"]
    APP_TEXT = theme["APP_TEXT"]
    SECONDARY_TEXT = theme["SECONDARY_TEXT"]
    BORDER = theme["BORDER"]

    CARD_BACKGROUND = theme["CARD_BACKGROUND"]
    SIDEBAR_BACKGROUND = theme["SIDEBAR_BACKGROUND"]

    BUTTON_BACKGROUND = theme["BUTTON_BACKGROUND"]
    BUTTON_HOVER = theme["BUTTON_HOVER"]

    INPUT_BACKGROUND = theme["INPUT_BACKGROUND"]
    INPUT_TEXT = theme["INPUT_TEXT"]

    ACCENT = theme["ACCENT"]
    ACCENT_TEXT = theme["ACCENT_TEXT"]

    GLOW = theme["GLOW"]
    RADIAL_1 = theme["RADIAL_1"]
    RADIAL_2 = theme["RADIAL_2"]

    USER_BUBBLE = theme["USER_BUBBLE"]
    USER_BUBBLE_TEXT = theme["USER_BUBBLE_TEXT"]

    ASSISTANT_BUBBLE = theme["ASSISTANT_BUBBLE"]
    ASSISTANT_BUBBLE_TEXT = theme["ASSISTANT_BUBBLE_TEXT"]

    BUBBLE_BORDER = theme["BUBBLE_BORDER"]

    # ======================================================
    # COMPACT MODE
    # ======================================================

    compact_css = ""

    if compact_mode:
        compact_css = f"""
        .main .block-container {{
            max-width: 900px !important;
        }}

        div[data-testid="stChatMessage"] {{
            margin-top: 4px !important;
            margin-bottom: 4px !important;
        }}

        div[data-testid="stChatMessageContent"] {{
            padding-top: 10px !important;
            padding-bottom: 10px !important;
        }}
        """

    # ======================================================
    # CSS
    # ======================================================

    st.markdown(
        f"""
        <style>

        /* ==================================================
           GENEL
           ================================================== */

        .stApp {{
            background:
                radial-gradient(
                    circle at 15% 10%,
                    {RADIAL_1},
                    transparent 30%
                ),
                radial-gradient(
                    circle at 85% 90%,
                    {RADIAL_2},
                    transparent 35%
                ),
                {APP_BACKGROUND};

            color: {APP_TEXT};

            background-attachment: fixed;

            overflow-x: hidden;
        }}


        .main .block-container {{
            max-width: 1100px;

            padding-top: 2rem;
            padding-bottom: 5rem;

            margin-left: auto;
            margin-right: auto;
        }}


        .stApp p,
        .stApp label {{
            color: {APP_TEXT};
        }}


        [data-testid="stCaptionContainer"] {{
            color: {SECONDARY_TEXT} !important;
        }}


        /* ==================================================
           SIDEBAR
           
           MASAÜSTÜ:
           Sidebar sürekli açık kalır.

           MOBİL:
           Sidebar Streamlit tarafından açılıp kapatılabilir.
           ================================================== */

        section[data-testid="stSidebar"] {{

            background:
                radial-gradient(
                    circle at 50% 0%,
                    {GLOW},
                    transparent 35%
                ),
                {SIDEBAR_BACKGROUND};

            border-right: 1px solid {BORDER};

            min-width: 280px;
            max-width: 340px;
        }}


        section[data-testid="stSidebar"] > div {{
            background: transparent !important;
        }}


        section[data-testid="stSidebar"] button {{

            border-radius: 10px;

            border: 1px solid {BORDER};

            background-color: {BUTTON_BACKGROUND};

            color: {APP_TEXT};

            transition:
                background-color 0.15s ease,
                border-color 0.15s ease,
                transform 0.1s ease;
        }}


        section[data-testid="stSidebar"] button:hover {{

            background-color: {BUTTON_HOVER};

            border-color: {ACCENT};

            color: {APP_TEXT};

            transform: translateY(-1px);
        }}


        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {{
            color: {APP_TEXT} !important;
        }}


        section[data-testid="stSidebar"] p {{
            color: {APP_TEXT};
        }}


        /* ==================================================
           SIDEBAR KAPATMA BUTONU
           
           MASAÜSTÜNDE GİZLİ.
           Mobilde tekrar görünür.
           ================================================== */

        section[data-testid="stSidebar"]
        button[kind="headerNoPadding"] {{

            border: none !important;

            background: transparent !important;

            box-shadow: none !important;

            color: {SECONDARY_TEXT} !important;
        }}


        /* ==================================================
           SIDEBAR AÇMA BUTONU
           
           MASAÜSTÜNDE GİZLİ.
           
           Mobilde sidebar kapalıysa görünür.
           ================================================== */

        button[data-testid="stSidebarCollapsedControl"] {{

            display: none !important;
        }}


        /* ==================================================
           LOGO
           ================================================== */

        div[data-testid="stImage"] img {{
            border-radius: 18px;
        }}


        .logo-title {{
            font-size: 32px;

            font-weight: 800;

            letter-spacing: -1.5px;

            margin-top: 4px;

            color: {APP_TEXT} !important;
        }}


        .logo-subtitle {{
            color: {SECONDARY_TEXT} !important;

            font-size: 14px;

            margin-top: -5px;
        }}


        /* ==================================================
           BAŞLIK
           ================================================== */

        .obeyy-title {{
            font-size: 42px;

            font-weight: 800;

            letter-spacing: -2px;

            margin-bottom: 0;

            color: {APP_TEXT} !important;
        }}


        .obeyy-subtitle {{
            color: {SECONDARY_TEXT} !important;

            font-size: 15px;

            margin-top: -5px;
        }}


        /* ==================================================
           CHAT
           ================================================== */

        div[data-testid="stChatMessage"] {{

            background: transparent !important;

            border: none !important;

            width: 100%;

            display: flex !important;

            align-items: flex-start;

            margin-top: 12px;
            margin-bottom: 12px;

            padding: 0 !important;
        }}


        /* ==================================================
           ASSISTANT
           ================================================== */

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-assistant"]
        ) {{

            flex-direction: row !important;

            justify-content: flex-start !important;
        }}


        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-assistant"]
        )
        [data-testid="stChatMessageContent"] {{

            background: {ASSISTANT_BUBBLE} !important;

            color: {ASSISTANT_BUBBLE_TEXT} !important;

            border: 1px solid {BUBBLE_BORDER};

            border-radius: 18px;

            padding: 13px 17px;

            max-width: min(78%, 780px);

            margin-left: 10px !important;
            margin-right: 0 !important;

            box-shadow:
                0 3px 16px rgba(0, 0, 0, 0.08);

            overflow-wrap: anywhere;
        }}


        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-assistant"]
        )
        [data-testid="stChatMessageContent"] p,

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-assistant"]
        )
        [data-testid="stChatMessageContent"] li,

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-assistant"]
        )
        [data-testid="stChatMessageContent"] strong,

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-assistant"]
        )
        [data-testid="stChatMessageContent"] em {{

            color: {ASSISTANT_BUBBLE_TEXT} !important;
        }}


        /* ==================================================
           USER
           ================================================== */

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        ) {{

            flex-direction: row-reverse !important;

            justify-content: flex-start !important;
        }}


        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        )
        [data-testid="stChatMessageContent"] {{

            background: {USER_BUBBLE} !important;

            color: {USER_BUBBLE_TEXT} !important;

            border: 1px solid {BUBBLE_BORDER};

            border-radius: 18px;

            padding: 13px 17px;

            max-width: min(78%, 780px);

            margin-right: 10px !important;
            margin-left: 0 !important;

            box-shadow:
                0 3px 16px rgba(0, 0, 0, 0.08);

            overflow-wrap: anywhere;
        }}


        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        )
        [data-testid="stChatMessageContent"] p,

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        )
        [data-testid="stChatMessageContent"] li,

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        )
        [data-testid="stChatMessageContent"] strong,

        div[data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        )
        [data-testid="stChatMessageContent"] em {{

            color: {USER_BUBBLE_TEXT} !important;
        }}


        /* ==================================================
           AVATAR
           ================================================== */

        div[data-testid="stChatMessage"]
        [data-testid="chatAvatarIcon-user"],

        div[data-testid="stChatMessage"]
        [data-testid="chatAvatarIcon-assistant"] {{

            flex-shrink: 0;
        }}


        /* ==================================================
           CODE
           ================================================== */

        div[data-testid="stChatMessageContent"] pre {{

            border-radius: 10px;

            overflow-x: auto;

            max-width: 100%;
        }}


        div[data-testid="stChatMessageContent"] code {{
            border-radius: 5px;
        }}


        /* ==================================================
           CHAT INPUT
           ================================================== */

        div[data-testid="stChatInput"] {{

            border-radius: 15px;

            border: 1px solid {BORDER};

            background-color: {INPUT_BACKGROUND};
        }}


        div[data-testid="stChatInput"] textarea {{

            color: {INPUT_TEXT} !important;

            background-color: {INPUT_BACKGROUND} !important;
        }}


        div[data-testid="stChatInput"] textarea::placeholder {{
            color: {SECONDARY_TEXT} !important;
        }}


        /* ==================================================
           INPUTLAR
           ================================================== */

        input,
        textarea {{

            color: {INPUT_TEXT} !important;

            background-color: {INPUT_BACKGROUND} !important;

            border-color: {BORDER} !important;
        }}


        input::placeholder,
        textarea::placeholder {{
            color: {SECONDARY_TEXT} !important;
        }}


        /* ==================================================
           SELECTBOX
           ================================================== */

        div[data-baseweb="select"] > div {{

            background-color: {INPUT_BACKGROUND} !important;

            border-color: {BORDER} !important;

            color: {INPUT_TEXT} !important;
        }}


        div[data-baseweb="select"] span {{
            color: {INPUT_TEXT} !important;
        }}


        /* ==================================================
           BUTONLAR
           ================================================== */

        .stButton > button {{

            border-radius: 10px;

            border: 1px solid {BORDER};

            background-color: {BUTTON_BACKGROUND};

            color: {APP_TEXT};

            transition:
                background-color 0.15s ease,
                border-color 0.15s ease,
                transform 0.1s ease;

            min-height: 42px;
        }}


        .stButton > button:hover {{

            background-color: {BUTTON_HOVER};

            border-color: {ACCENT};

            color: {APP_TEXT};

            transform: translateY(-1px);
        }}


        /* ==================================================
           TOGGLE
           ================================================== */

        div[data-testid="stToggle"] label {{
            color: {APP_TEXT} !important;
        }}


        /* ==================================================
           SLIDER
           ================================================== */

        div[data-testid="stSlider"] label {{
            color: {APP_TEXT} !important;
        }}


        /* ==================================================
           KARTLAR
           ================================================== */

        .memory-card {{

            padding: 18px;

            margin-bottom: 14px;

            border: 1px solid {BORDER};

            border-radius: 14px;

            background: {CARD_BACKGROUND};
        }}


        .settings-card {{

            padding: 20px;

            border: 1px solid {BORDER};

            border-radius: 16px;

            background: {CARD_BACKGROUND};

            margin-bottom: 16px;
        }}


        .settings-card b {{
            color: {APP_TEXT} !important;
        }}


        /* ==================================================
           ALERT
           ================================================== */

        [data-testid="stAlert"] {{
            border-radius: 12px;
        }}


        /* ==================================================
           DIVIDER
           ================================================== */

        hr {{
            border-color: {BORDER} !important;
        }}


        /* ==================================================
           LINK
           ================================================== */

        a {{
            color: {ACCENT} !important;
        }}


        /* ==================================================
           COMPACT
           ================================================== */

        {compact_css}


        /* ==================================================
           MOBİL
           
           Sidebar burada tekrar açılıp kapanabilir.
           ================================================== */

        @media only screen and (max-width: 768px) {{

            /* --------------------------------------------------
               ANA KONTEYNER
               -------------------------------------------------- */

            .main .block-container {{

                max-width: 100% !important;

                width: 100% !important;

                padding-top: 0.8rem !important;

                padding-left: 0.55rem !important;

                padding-right: 0.55rem !important;

                padding-bottom: 2rem !important;

                overflow-x: hidden !important;
            }}


            .stApp {{
                overflow-x: hidden !important;
            }}


            /* --------------------------------------------------
               MOBİL SIDEBAR
               
               Mobilde sidebar açılıp kapanabilir.
               -------------------------------------------------- */

            section[data-testid="stSidebar"] {{

                width: min(86vw, 340px) !important;

                max-width: 340px !important;

                min-width: 280px !important;

                z-index: 999999 !important;
            }}


            section[data-testid="stSidebar"] > div {{

                width: 100% !important;

                max-width: 100% !important;
            }}


            /* --------------------------------------------------
               MOBİL SIDEBAR KAPATMA BUTONU
               -------------------------------------------------- */

            section[data-testid="stSidebar"]
            button[kind="headerNoPadding"] {{

                display: flex !important;

                border: none !important;

                background: transparent !important;

                box-shadow: none !important;

                color: {SECONDARY_TEXT} !important;
            }}


            /* --------------------------------------------------
               MOBİL SIDEBAR AÇMA BUTONU
               
               Sidebar kapalıyken Streamlit bunu gösterir.
               -------------------------------------------------- */

            button[data-testid="stSidebarCollapsedControl"] {{

                display: flex !important;

                position: fixed !important;

                top: 8px !important;

                left: 8px !important;

                width: 42px !important;

                height: 42px !important;

                min-width: 42px !important;

                z-index: 999999 !important;

                border-radius: 11px !important;

                border: 1px solid {BORDER} !important;

                background: {CARD_BACKGROUND} !important;

                color: {APP_TEXT} !important;

                box-shadow:
                    0 4px 18px rgba(0, 0, 0, 0.12) !important;
            }}


            button[data-testid="stSidebarCollapsedControl"]:hover {{

                border-color: {ACCENT} !important;

                background: {BUTTON_HOVER} !important;
            }}


            /* --------------------------------------------------
               BAŞLIK
               -------------------------------------------------- */

            .obeyy-title {{

                font-size: 29px !important;

                letter-spacing: -1.2px !important;

                word-break: normal !important;
            }}


            .obeyy-subtitle {{
                font-size: 12px !important;
            }}


            /* --------------------------------------------------
               LOGO
               -------------------------------------------------- */

            div[data-testid="stImage"] img {{

                max-width: 100% !important;

                height: auto !important;
            }}


            /* --------------------------------------------------
               CHAT MESAJI
               -------------------------------------------------- */

            div[data-testid="stChatMessage"] {{

                width: 100% !important;

                max-width: 100% !important;

                margin-top: 7px !important;

                margin-bottom: 7px !important;

                padding: 0 !important;

                overflow: hidden !important;
            }}


            div[data-testid="stChatMessage"] > div {{

                min-width: 0 !important;

                max-width: 100% !important;
            }}


            /* --------------------------------------------------
               ASİSTAN BALONU
               -------------------------------------------------- */

            div[data-testid="stChatMessage"]:has(
                [data-testid="chatAvatarIcon-assistant"]
            )
            [data-testid="stChatMessageContent"] {{

                width: auto !important;

                max-width: calc(100vw - 65px) !important;

                min-width: 0 !important;

                margin-left: 6px !important;

                margin-right: 0 !important;

                padding: 10px 12px !important;

                border-radius: 15px !important;

                font-size: 14px !important;

                line-height: 1.5 !important;

                overflow: hidden !important;

                overflow-wrap: anywhere !important;

                word-wrap: break-word !important;

                word-break: break-word !important;
            }}


            /* --------------------------------------------------
               KULLANICI BALONU
               -------------------------------------------------- */

            div[data-testid="stChatMessage"]:has(
                [data-testid="chatAvatarIcon-user"]
            )
            [data-testid="stChatMessageContent"] {{

                width: auto !important;

                max-width: calc(100vw - 65px) !important;

                min-width: 0 !important;

                margin-right: 6px !important;

                margin-left: 0 !important;

                padding: 10px 12px !important;

                border-radius: 15px !important;

                font-size: 14px !important;

                line-height: 1.5 !important;

                overflow: hidden !important;

                overflow-wrap: anywhere !important;

                word-wrap: break-word !important;

                word-break: break-word !important;
            }}


            /* --------------------------------------------------
               AVATAR
               -------------------------------------------------- */

            div[data-testid="stChatMessage"] > div:first-child {{

                width: 30px !important;

                min-width: 30px !important;

                max-width: 30px !important;
            }}


            /* --------------------------------------------------
               NORMAL METİN
               -------------------------------------------------- */

            div[data-testid="stChatMessageContent"] p,
            div[data-testid="stChatMessageContent"] li,
            div[data-testid="stChatMessageContent"] span {{

                max-width: 100% !important;

                overflow-wrap: anywhere !important;

                word-wrap: break-word !important;
            }}


            /* --------------------------------------------------
               KOD BLOKLARI
               -------------------------------------------------- */

            div[data-testid="stChatMessageContent"] pre {{

                display: block !important;

                width: 100% !important;

                max-width: 100% !important;

                box-sizing: border-box !important;

                overflow-x: auto !important;

                overflow-y: hidden !important;

                white-space: pre !important;

                font-size: 11px !important;

                line-height: 1.45 !important;

                padding: 10px !important;

                border-radius: 9px !important;

                margin-left: 0 !important;

                margin-right: 0 !important;
            }}


            /* --------------------------------------------------
               INLINE CODE
               -------------------------------------------------- */

            div[data-testid="stChatMessageContent"] code {{

                max-width: 100% !important;

                font-size: 11px !important;

                overflow-wrap: anywhere !important;

                word-break: break-word !important;
            }}


            /* --------------------------------------------------
               MARKDOWN
               -------------------------------------------------- */

            div[data-testid="stChatMessageContent"] > div {{

                max-width: 100% !important;

                min-width: 0 !important;
            }}


            /* --------------------------------------------------
               TABLOLAR
               -------------------------------------------------- */

            div[data-testid="stChatMessageContent"] table {{

                display: block !important;

                width: 100% !important;

                max-width: 100% !important;

                overflow-x: auto !important;

                white-space: nowrap !important;
            }}


            /* --------------------------------------------------
               CHAT INPUT
               -------------------------------------------------- */

            div[data-testid="stChatInput"] {{

                width: calc(100% - 0.6rem) !important;

                margin-left: 0.3rem !important;

                margin-right: 0.3rem !important;

                border-radius: 17px !important;

                box-sizing: border-box !important;
            }}


            div[data-testid="stChatInput"] textarea {{

                font-size: 15px !important;

                min-height: 46px !important;

                max-width: 100% !important;
            }}


            /* --------------------------------------------------
               BUTONLAR
               -------------------------------------------------- */

            .stButton > button {{

                min-height: 44px !important;

                font-size: 14px !important;

                border-radius: 11px !important;

                max-width: 100% !important;
            }}


            /* --------------------------------------------------
               SELECTBOX
               -------------------------------------------------- */

            div[data-baseweb="select"] {{

                min-height: 44px !important;

                max-width: 100% !important;
            }}


            /* --------------------------------------------------
               SETTINGS
               -------------------------------------------------- */

            .settings-card {{

                padding: 14px !important;

                border-radius: 13px !important;

                max-width: 100% !important;

                box-sizing: border-box !important;
            }}


            /* --------------------------------------------------
               MEMORY
               -------------------------------------------------- */

            .memory-card {{

                padding: 13px !important;

                max-width: 100% !important;

                box-sizing: border-box !important;
            }}


            /* --------------------------------------------------
               COLUMNS
               -------------------------------------------------- */

            div[data-testid="stHorizontalBlock"] {{

                width: 100% !important;

                max-width: 100% !important;

                gap: 0.4rem !important;

                overflow: hidden !important;
            }}
        }}


        /* ==================================================
           MOBİLDE YATAY TAŞMAYI ENGELLE
           ================================================== */

        @media only screen and (max-width: 768px) {{

            html,
            body {{

                max-width: 100% !important;

                overflow-x: hidden !important;
            }}


            iframe,
            video,
            img,
            svg {{

                max-width: 100% !important;
            }}


            pre,
            code {{

                max-width: 100% !important;
            }}
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )