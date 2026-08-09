# ui/pages/memory_page.py

import streamlit as st


# ==========================================================
# HAFIZA SAYFASI
# ==========================================================


def render_memory_page(database):
    """
    Obeyy hafıza sayfasını oluşturur.

    Args:
        database: Obeyy Database instance.
    """

    # ------------------------------------------------------
    # BAŞLIK
    # ------------------------------------------------------

    st.markdown(
        """
        <div class="obeyy-title">
            🧠 Hafıza
        </div>

        <div class="obeyy-subtitle">
            Obeyy'nin hatırladığı bilgiler
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    # ------------------------------------------------------
    # HAFIZALARI AL
    # ------------------------------------------------------

    memories = database.get_memories()

    # ------------------------------------------------------
    # HAFIZA YOK
    # ------------------------------------------------------

    if not memories:

        st.info(
            "Obeyy'nin henüz kayıtlı bir hafızası yok."
        )

        st.caption(
            "İleride Obeyy'nin önemli bilgileri "
            "otomatik olarak hatırlamasını sağlayacağız."
        )

        return

    # ------------------------------------------------------
    # ÖZET
    # ------------------------------------------------------

    st.write(
        f"Toplam **{len(memories)}** hafıza kaydı"
    )

    st.divider()

    # ------------------------------------------------------
    # HAFIZA KARTLARI
    # ------------------------------------------------------

    for memory in memories:

        memory_id = memory["id"]
        key = memory["key"]
        value = memory["value"]
        memory_type = memory["memory_type"]
        importance = memory["importance"]

        editing_key = (
            f"editing_memory_{memory_id}"
        )

        # --------------------------------------------------
        # KART
        # --------------------------------------------------

        with st.container(border=True):

            # ----------------------------------------------
            # BAŞLIK
            # ----------------------------------------------

            st.markdown(
                f"### 🧠 {key}"
            )

            # ----------------------------------------------
            # DEĞER
            # ----------------------------------------------

            st.write(
                value
            )

            # ----------------------------------------------
            # METADATA
            # ----------------------------------------------

            st.caption(
                f"Tür: {memory_type}  •  "
                f"Önem: {importance:.1f}"
            )

            # ----------------------------------------------
            # BUTONLAR
            # ----------------------------------------------

            col_edit, col_delete = st.columns(
                [1, 1],
                gap="small",
            )

            with col_edit:

                if st.button(
                    "✏️ Düzenle",
                    key=f"edit_memory_{memory_id}",
                    use_container_width=True,
                ):

                    st.session_state[
                        editing_key
                    ] = True

                    st.rerun()

            with col_delete:

                if st.button(
                    "🗑️ Sil",
                    key=f"delete_memory_{memory_id}",
                    use_container_width=True,
                ):

                    database.delete_memory(
                        memory_id
                    )

                    st.rerun()

            # ----------------------------------------------
            # DÜZENLEME FORMU
            # ----------------------------------------------

            if st.session_state.get(
                editing_key,
                False,
            ):

                st.divider()

                st.markdown(
                    "#### Hafızayı düzenle"
                )

                # ------------------------------------------
                # ANAHTAR
                # ------------------------------------------

                new_key = st.text_input(
                    "Anahtar",
                    value=key,
                    key=f"memory_key_{memory_id}",
                )

                # ------------------------------------------
                # DEĞER
                # ------------------------------------------

                new_value = st.text_area(
                    "Değer",
                    value=value,
                    key=f"memory_value_{memory_id}",
                    height=120,
                )

                # ------------------------------------------
                # TÜR
                # ------------------------------------------

                new_type = st.text_input(
                    "Tür",
                    value=memory_type,
                    key=f"memory_type_{memory_id}",
                )

                # ------------------------------------------
                # ÖNEM
                # ------------------------------------------

                new_importance = st.slider(
                    "Önem",
                    min_value=0.0,
                    max_value=1.0,
                    value=float(importance),
                    step=0.1,
                    key=f"memory_importance_{memory_id}",
                )

                # ------------------------------------------
                # KAYDET / İPTAL
                # ------------------------------------------

                col_save, col_cancel = st.columns(
                    [1, 1],
                    gap="small",
                )

                with col_save:

                    if st.button(
                        "💾 Kaydet",
                        key=f"save_memory_{memory_id}",
                        use_container_width=True,
                    ):

                        cleaned_key = new_key.strip()
                        cleaned_value = new_value.strip()
                        cleaned_type = new_type.strip()

                        # Boş anahtar veya değer
                        # kaydetmeyi engelle.
                        if not cleaned_key:

                            st.warning(
                                "Anahtar boş bırakılamaz."
                            )

                        elif not cleaned_value:

                            st.warning(
                                "Değer boş bırakılamaz."
                            )

                        else:

                            database.update_memory(
                                memory_id=memory_id,
                                key=cleaned_key,
                                value=cleaned_value,
                                memory_type=(
                                    cleaned_type
                                    or "general"
                                ),
                                importance=new_importance,
                            )

                            st.session_state[
                                editing_key
                            ] = False

                            st.rerun()

                with col_cancel:

                    if st.button(
                        "İptal",
                        key=f"cancel_memory_{memory_id}",
                        use_container_width=True,
                    ):

                        st.session_state[
                            editing_key
                        ] = False

                        st.rerun()