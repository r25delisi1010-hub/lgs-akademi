        st.session_state.current_question = None
        st.session_state.feedback = None
        st.session_state.answered = False
    filtered = [x for x in QUESTIONS if x["topic"] == selected_topic and (selected_difficulty == "Tümü" or x["difficulty"] == selected_difficulty)]
    st.caption(f"Bu seçimde {len(filtered)} soru var. Her soru hesabında yalnızca bir kez puan kazandırır.")
    if st.session_state.current_question is None:
        available = filtered[:]
        random.shuffle(available)
        st.session_state.current_question = available[0]
        st.session_state.answered = False
        st.session_state.feedback = None
    show_question(st.session_state.current_question)
    st.caption("Not: Aynı soruyu tekrar çözebilirsin; sistem aynı soru için ikinci kez puan eklemez.")

elif st.session_state.page == "📊 İstatistikler":
    st.subheader("📊 İstatistiklerin")
    profile = refresh_profile()
    points = int(profile.get("points") or 0)
    solved_count = int(profile.get("solved_count") or 0)
    c1, c2 = st.columns(2)
    c1.metric("Toplam puan", points)
    c2.metric("Çözülen soru", solved_count)
    st.progress(min(solved_count / len(QUESTIONS), 1.0), text=f"Soru bankası ilerlemesi: {min(solved_count, len(QUESTIONS))} / {len(QUESTIONS)}")
    st.caption("Bu çubuk doğru cevap yüzdesini değil, soru bankasında kaydedilmiş benzersiz soru sayısını gösterir.")
    st.markdown('<div class="panel"><b>Çalışma önerisi</b><p>Önce kolay sorularla konuyu pekiştir, ardından orta ve zor sorulara geç.</p></div>', unsafe_allow_html=True)

elif st.session_state.page == "👤 Profilim":
    st.subheader("👤 Profilim")
    st.markdown(f'<div class="panel"><h3>{html.escape(username)}</h3><p>{html.escape(user.email or "")}</p><p>⭐ {points} puan · ✏️ {solved_count} çözülen soru</p></div>', unsafe_allow_html=True)
    if st.button("Güvenli çıkış yap", use_container_width=True):
        try:
            supabase.auth.sign_out()
        finally:
            st.session_state.user = None
            st.rerun()

st.markdown("---")
st.caption("LGS Akademi by Mert · Düzenli çalış, gelişimini takip et. 🎯")

