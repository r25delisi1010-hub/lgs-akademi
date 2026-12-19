
import streamlit as st

st.set_page_config(
    page_title="LGS Akademi by Mert",
    page_icon="🎓",
    layout="centered"
)

# ---------------- SORU BANKASI ----------------

soru_bankasi = {
    "De / Da'nın Yazımı": [
        {
            "soru": "Aşağıdaki cümlelerin hangisinde 'de' doğru yazılmıştır?",
            "secenekler": [
                "A) Bende seninle geleceğim.",
                "B) Ben de seninle geleceğim.",
                "C) Ev de kimse yok.",
                "D) Kitap ta masada duruyor."
            ],
            "cevap": "B) Ben de seninle geleceğim.",
            "aciklama": "Bağlaç olan 'de' ayrı yazılır."
        },
        {
            "soru": "Hangi cümlede 'de' bitişik yazılmalıdır?",
            "secenekler": [
                "A) Ben de geldim.",
                "B) Sen de biliyorsun.",
                "C) Evde kimse yok.",
                "D) O da bizimle gelecek."
            ],
            "cevap": "C) Evde kimse yok.",
            "aciklama": "Bulunma hâl eki olan -de bitişik yazılır."
        }
    ],
    "Ki'nin Yazımı": [
        {
            "soru": "Aşağıdakilerden hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) Duydumki gelmişsin.",
                "B) Evde ki kitap benim.",
                "C) Biliyorum ki başaracaksın.",
                "D) Halbuki çok kolaydı."
            ],
            "cevap": "C) Biliyorum ki başaracaksın.",
            "aciklama": "Bağlaç olan 'ki' ayrı yazılır."
        },
        {
            "soru": "Hangisinde 'ki' bitişik yazılmalıdır?",
            "secenekler": [
                "A) Öyle ki şaşırdım.",
                "B) Yarınki sınav zor.",
                "C) Dedi ki gelmeyecek.",
                "D) İnanıyorum ki başarır."
            ],
            "cevap": "B) Yarınki sınav zor.",
            "aciklama": "Sıfat yapan -ki eki bitişik yazılır."
        }
    ],
    "Mi Soru Ekinin Yazımı": [
        {
            "soru": "Hangisinde soru eki doğru yazılmıştır?",
            "secenekler": [
                "A) Geldinmi?",
                "B) Geliyor musun?",
                "C) Yaparmısın?",
                "D) Güzelmi?"
            ],
            "cevap": "B) Geliyor musun?",
            "aciklama": "'Mi' soru eki ayrı yazılır."
        },
        {
            "soru": "Aşağıdakilerden hangisi yanlıştır?",
            "secenekler": [
                "A) Biliyor musun?",
                "B) Güzel mi?",
                "C) Gelecek misin?",
                "D) Geldinmi?"
            ],
            "cevap": "D) Geldinmi?",
            "aciklama": "Soru eki kendinden önceki kelimeden ayrı yazılır."
        }
    ],
    "Birleşik Kelimeler": [
        {
            "soru": "Hangisi bitişik yazılır?",
            "secenekler": [
                "A) Her şey",
                "B) Bir şey",
                "C) Kahvaltı",
                "D) Hiç bir"
            ],
            "cevap": "C) Kahvaltı",
            "aciklama": "'Kahvaltı' bitişik yazılır. 'Her şey' ve 'bir şey' ayrı yazılır."
        },
        {
            "soru": "Hangisinin yazımı doğrudur?",
            "secenekler": [
                "A) Baş ucu",
                "B) Bilinç altı",
                "C) Hanımeli",
                "D) Ön söz"
            ],
            "cevap": "C) Hanımeli",
            "aciklama": "'Hanımeli' bitişik yazılır."
        }
    ],
    "Büyük Harflerin Kullanımı": [
        {
            "soru": "Hangisinde büyük harf kullanımı doğrudur?",
            "secenekler": [
                "A) ankara'ya gittim.",
                "B) Türkçe dersini seviyorum.",
                "C) pazartesi günü geldim.",
                "D) türkiye çok güzel."
            ],
            "cevap": "B) Türkçe dersini seviyorum.",
            "aciklama": "Dil ve millet adları büyük harfle başlar."
        },
        {
            "soru": "Hangisi yanlış yazılmıştır?",
            "secenekler": [
                "A) Mustafa Kemal Atatürk",
                "B) Akdeniz Bölgesi",
                "C) istanbul Boğazı",
                "D) Türk Dil Kurumu"
            ],
            "cevap": "C) istanbul Boğazı",
            "aciklama": "Özel ad olan İstanbul büyük harfle başlamalıdır."
        }
    ],
    "Sayıların Yazımı": [
        {
            "soru": "Hangisinin yazımı doğrudur?",
            "secenekler": [
                "A) 3'er",
                "B) 3'er",
                "C) 3'te",
                "D) 3'üncü"
            ],
            "cevap": "D) 3'üncü",
            "aciklama": "Sıra sayıları rakamla yazıldığında kesme işareti kullanılır."
        },
        {
            "soru": "Hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) 5 inci",
                "B) beşinci",
                "C) 5'inci",
                "D) 5 ci"
            ],
            "cevap": "C) 5'inci",
            "aciklama": "Sıra sayıları rakamla yazıldığında kesme işareti kullanılır."
        }
    ],
    "Kısaltmaların Yazımı": [
        {
            "soru": "Hangisinin yazımı doğrudur?",
            "secenekler": [
                "A) T.D.K.",
                "B) TDK",
                "C) T-D-K",
                "D) T d k"
            ],
            "cevap": "B) TDK",
            "aciklama": "Kurum ve kuruluş kısaltmaları genellikle noktasız yazılır."
        },
        {
            "soru": "Hangisi doğrudur?",
            "secenekler": [
                "A) TBMM'ye",
                "B) TBMM ye",
                "C) T.B.M.M.'ye",
                "D) Tbmm'ye"
            ],
            "cevap": "A) TBMM'ye",
            "aciklama": "Büyük harfli kısaltmalara gelen ekler kesme işaretiyle ayrılır."
        }
    ],
    "Sık Karıştırılan Sözcükler": [
        {
            "soru": "Hangisinin yazımı doğrudur?",
            "secenekler": [
                "A) Yanlız",
                "B) Yalnız",
                "C) Herkez",
                "D) Kirbit"
            ],
            "cevap": "B) Yalnız",
            "aciklama": "Doğru yazım 'yalnız' şeklindedir."
        },
        {
            "soru": "Hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) Şöför",
                "B) Eşortman",
                "C) Orijinal",
                "D) Traş"
            ],
            "cevap": "C) Orijinal",
            "aciklama": "Doğru yazım 'orijinal' şeklindedir."
        }
    ]
}

# ---------------- TASARIM ----------------

st.markdown("""
<style>
.stApp {
    background: #F1F5FF;
}
.main-title {
    background: linear-gradient(120deg, #123B8B, #3979EA);
    padding: 30px 15px;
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
}
.stButton > button {
    background: #2864D7;
    color: white;
    border: 0;
    border-radius: 12px;
    font-weight: bold;
    min-height: 45px;
}
.stButton > button:hover {
    background: #1746A2;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- OTURUM BİLGİLERİ ----------------

if "sayfa" not in st.session_state:
    st.session_state.sayfa = "ana"

if "puan" not in st.session_state:
    st.session_state.puan = 0

if "cevaplanan" not in st.session_state:
    st.session_state.cevaplanan = []

# ---------------- ANA MENÜ ----------------

if st.session_state.sayfa == "ana":

    st.markdown("""
    <div class="main-title">
        <h1>🎓 LGS AKADEMİ</h1>
        <h3>BY MERT</h3>
        <p>LGS yolculuğuna hoş geldin!</p>
        <p>Başarıya giden yol bugün başlar.</p>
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

    st.info(f"🏆 Toplam puanın: {st.session_state.puan}")

    if st.button("🚀 Derse Başla", use_container_width=True):
        if ders == "Türkçe":
            st.session_state.sayfa = "turkce"
            st.rerun()
        else:
            st.warning("Bu ders çok yakında eklenecek!")

# ---------------- TÜRKÇE SAYFASI ----------------

elif st.session_state.sayfa == "turkce":

    if st.button("⬅ Ana Menüye Dön"):
        st.session_state.sayfa = "ana"
        st.rerun()

    st.title("📘 Türkçe")
    st.subheader("8. Sınıf - Yazım Kuralları")

    konular = list(soru_bankasi.keys())

    konu = st.selectbox("📚 Konu seç:", konular)

    sorular = soru_bankasi[konu]

    st.progress(1 / len(konular))
    st.header("📝 " + konu)

    soru_no = st.selectbox(
        "Soru numarası:",
        range(len(sorular)),
        format_func=lambda x: f"Soru {x + 1}",
        key="soru_secimi"
    )

    soru = sorular[soru_no]

    st.write("### " + soru["soru"])

    cevap = st.radio(
        "Cevabın:",
        soru["secenekler"],
        index=None,
        key=f"{konu}_{soru_no}"
    )

    soru_id = f"{konu}_{soru_no}"

    if st.button("✅ Cevabımı Kontrol Et", use_container_width=True):

        if cevap is None:
            st.warning("Önce bir seçenek işaretlemelisin!")

        elif soru_id in st.session_state.cevaplanan:
            st.info("Bu soruyu daha önce cevapladın.")

        elif cevap == soru["cevap"]:
            st.success("🎉 Harika! Doğru cevap!")
            st.info(soru["aciklama"])
            st.session_state.puan += 10
            st.session_state.cevaplanan.append(soru_id)
            st.rerun()

        else:
            st.error("❌ Bu kez yanlış cevap.")
            st.write("Doğru cevap: " + soru["cevap"])
            st.info(soru["aciklama"])
            st.session_state.cevaplanan.append(soru_id)
            st.rerun()

    st.divider()
    st.caption(
        f"LGS Akademi by Mert | {konu} | "
        f"{len(sorular)} soru"
    )

    st.metric("🏆 Puanın", st.session_state.puan)
