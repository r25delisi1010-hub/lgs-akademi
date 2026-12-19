# YENİ LGS AKADEMİ BY MERT ARAYÜZÜ

st.markdown("""
<style>
.stApp {
    background-color: #F2F6FF;
}

.main-title {
    background: linear-gradient(120deg, #1746A2, #477BEB);
    padding: 30px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.main-title h1 {
    color: white;
    font-size: 36px;
}

.main-title p {
    color: #E5EDFF;
    font-size: 16px;
}

.stButton > button {
    background-color: #2864D7;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #1746A2;
    color: white;
}
</style>
""", unsafe_allow_html=True)


if "sayfa" not in st.session_state:
    st.session_state.sayfa = "ana"


if st.session_state.sayfa == "ana":

    st.markdown("""
    <div class="main-title">
        <h1>🎓 LGS AKADEMİ</h1>
        <h3>BY MERT</h3>
        <p>LGS yolculuğuna hoş geldin!</p>
        <p>Hedefine ulaşmak için bugün çalışmaya başla.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📚 Dersini seç")

    ders = st.selectbox(
        "Hangi derste çalışmak istiyorsun?",
        [
            "Türkçe",
            "Matematik (Yakında)",
            "Fen Bilimleri (Yakında)",
            "İnkılap Tarihi (Yakında)",
            "İngilizce (Yakında)",
            "Din Kültürü (Yakında)"
        ]
    )

    st.divider()

    st.subheader("🚀 Çalışmaya hazır mısın?")

    if st.button("Derse Başla", use_container_width=True):

        if ders == "Türkçe":
            st.session_state.sayfa = "turkce"
            st.rerun()
        else:
            st.info("Bu ders çok yakında LGS Akademi'ye eklenecek!")


elif st.session_state.sayfa == "turkce":

    if st.button("⬅ Ana Menüye Dön"):
        st.session_state.sayfa = "ana"
        st.rerun()

    st.title("📘 Türkçe")
    st.subheader("8. Sınıf Yazım Kuralları")

    konular = list(soru_bankasi.keys())

    konu = st.selectbox(
        "📚 Konu seç:",
        konular
    )

    sorular = soru_bankasi[konu]

    st.progress(1 / len(konular))

    st.header("📝 " + konu)

    soru_no = st.selectbox(
        "Soru numarası:",
        range(len(sorular)),
        format_func=lambda x: f"Soru {x + 1}"
    )

    soru = sorular[soru_no]

    st.write("### " + soru["soru"])

    cevap = st.radio(
        "Cevabın:",
        soru["secenekler"],
        index=None,
        key=f"{konu}_{soru_no}"
    )

    if st.button("Cevabımı Kontrol Et"):

        if cevap is None:
            st.warning("Önce bir seçenek işaretlemelisin!")

        elif cevap == soru["cevap"]:
            st.success("🎉 Harika! Doğru cevap!")
            st.info(soru["aciklama"])

        else:
            st.error("Bu kez yanlış cevap.")
            st.write("Doğru cevap: " + soru["cevap"])
            st.info(soru["aciklama"])

    st.divider()

    st.caption(
        f"LGS Akademi by Mert | {konu} | "
        f"Toplam {len(sorular)} soru"
    )
