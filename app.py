
import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="LGS Akademi by Mert",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- SUPABASE ----------------

try:
    supabase = create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )
except Exception as e:
    st.error("Supabase bağlantısı kurulamadı.")
    st.code(f"{type(e).__name__}: {str(e)[:400]}")
    st.stop()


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
                "A) 8 inci",
                "B) 8'inci",
                "C) 8.'inci",
                "D) 8 inci."
            ],
            "cevap": "B) 8'inci",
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


# ---------------- DERSLER ----------------

dersler = [
    "Türkçe",
    "Matematik",
    "Fen Bilimleri",
    "T.C. İnkılap Tarihi",
    "Din Kültürü",
    "İngilizce"
]

toplam_soru = sum(len(sorular) for sorular in soru_bankasi.values())


# ---------------- TASARIM ----------------

st.markdown("""
<style>
.stApp {
    background: #F4F7FD;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #102B65, #2869D8);
    padding: 34px;
    border-radius: 22px;
    color: white;
    margin-bottom: 22px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 5px;
}

.hero p {
    color: #DCE8FF;
    font-size: 16px;
}

.section-title {
    color: #142B55;
    font-size: 25px;
    font-weight: 800;
    margin-top: 15px;
    margin-bottom: 15px;
}

.info-card {
    background: white;
    border: 1px solid #E2EAF7;
    border-radius: 17px;
    padding: 21px;
    min-height: 130px;
    box-shadow: 0 4px 15px rgba(25, 55, 100, 0.04);
}

.info-card h2 {
    color: #1E5AC0;
    font-size: 28px;
    margin: 8px 0;
}

.info-card p {
    color: #62718A;
    margin: 0;
}

.stButton > button {
    background: #2864D7;
    color: white;
    border: none;
    border-radius: 11px;
    min-height: 43px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #1746A2;
    color: white;
    border: none;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E2EAF7;
    padding: 16px;
    border-radius: 15px;
}

div[role="radiogroup"] label {
    background: white;
    border-radius: 10px;
    padding: 8px;
}

hr {
    border-color: #E2EAF7;
}
</style>
""", unsafe_allow_html=True)


# ---------------- OTURUM ----------------

for key in ["access_token", "refresh_token", "user_id"]:
    if key not in st.session_state:
        st.session_state[key] = None

if "sayfa" not in st.session_state:
    st.session_state.sayfa = "🏠 Ana Sayfa"

if st.session_state.access_token and st.session_state.refresh_token:
    try:
        supabase.auth.set_session(
            st.session_state.access_token,
            st.session_state.refresh_token
        )
    except Exception:
        st.session_state.access_token = None
        st.session_state.refresh_token = None
        st.session_state.user_id = None


# ---------------- FONKSİYONLAR ----------------

def giris_yap(session):
    if session is None:
        st.error("Oturum oluşturulamadı. E-postanı doğrulaman gerekebilir.")
        return

    st.session_state.access_token = session.access_token
    st.session_state.refresh_token = session.refresh_token
    st.session_state.user_id = session.user.id
    st.session_state.sayfa = "🏠 Ana Sayfa"
    st.rerun()


def profil_getir():
    sonuc = (
        supabase.table("profiles")
        .select("*")
        .eq("id", st.session_state.user_id)
        .execute()
    )

    if sonuc.data:
        return sonuc.data[0]

    return None


def cikis_yap():
    try:
        supabase.auth.sign_out()
    except Exception:
        pass

    for key in ["access_token", "refresh_token", "user_id"]:
        st.session_state[key] = None

    st.session_state.sayfa = "🏠 Ana Sayfa"
    st.rerun()


def sayfa_basligi(baslik, aciklama):
    st.markdown(
        f"""
        <div class="hero">
            <h1>{baslik}</h1>
            <p>{aciklama}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------- GİRİŞ VE KAYIT ----------------

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero">
        <h1>🎓 LGS AKADEMİ</h1>
        <h3>BY MERT</h3>
        <p>Başarıya giden yol burada başlar!</p>
    </div>
    """, unsafe_allow_html=True)

    giris_tab, kayit_tab = st.tabs(
        ["🔐 Giriş Yap", "📝 Hesap Oluştur"]
    )

    with giris_tab:
        st.subheader("Hesabına giriş yap")

        with st.form("giris_formu"):
            email = st.text_input("E-posta adresin")
            sifre = st.text_input("Şifren", type="password")

            giris_buton = st.form_submit_button(
                "Giriş Yap",
                use_container_width=True
            )

        if giris_buton:
            if not email or not sifre:
                st.warning("E-posta ve şifreni doldur.")
            else:
                try:
                    cevap = supabase.auth.sign_in_with_password({
                        "email": email.strip(),
                        "password": sifre
                    })
                    giris_yap(cevap.session)

                except Exception as e:
                    st.error("Giriş başarısız.")
                    st.code(f"{type(e).__name__}: {str(e)[:400]}")

    with kayit_tab:
        st.subheader("Yeni hesap oluştur")

        with st.form("kayit_formu"):
            username = st.text_input("Kullanıcı adı")
            yeni_email = st.text_input("E-posta adresin")
            yeni_sifre = st.text_input("Şifren", type="password")
            sifre_tekrar = st.text_input(
                "Şifreni tekrar yaz",
                type="password"
            )

            kayit_buton = st.form_submit_button(
                "Hesap Oluştur",
                use_container_width=True
            )

        if kayit_buton:
            if not username.strip() or not yeni_email.strip() or not yeni_sifre:
                st.warning("Bütün alanları doldur.")
            elif yeni_sifre != sifre_tekrar:
                st.error("Şifreler aynı değil.")
            elif len(yeni_sifre) < 6:
                st.error("Şifren en az 6 karakter olmalı.")
            else:
                try:
                    cevap = supabase.auth.sign_up({
                        "email": yeni_email.strip(),
                        "password": yeni_sifre,
                        "options": {
                            "data": {
                                "username": username.strip()
                            }
                        }
                    })

                    if cevap.session:
                        giris_yap(cevap.session)
                    else:
                        st.success(
                            "Hesabın oluşturuldu! E-postana gelen "
                            "doğrulama bağlantısına tıkla. "
                            "Sonra giriş yapabilirsin."
                        )

                except Exception as e:
                    st.error("Kayıt işlemi başarısız oldu.")
                    st.code(f"{type(e).__name__}: {str(e)[:400]}")


# ---------------- ÖĞRENCİ UYGULAMASI ----------------

else:
    try:
        profil = profil_getir()

        if profil is None:
            st.error("Profilin bulunamadı. Çıkış yapıp tekrar giriş yap.")
            st.stop()

        username = str(profil.get("username", "Öğrenci"))
        puan = int(profil.get("points", 0) or 0)
        cozulen = int(profil.get("solved_count", 0) or 0)

        # ÜST BAŞLIK
        st.markdown("""
        <div class="hero">
            <h1>🎓 LGS AKADEMİ</h1>
            <p>Kendine inan, çalış ve hedefine ulaş!</p>
        </div>
        """, unsafe_allow_html=True)

        # ANA MENÜ
        sayfalar = [
            "🏠 Ana Sayfa",
            "📚 Dersler",
            "✏️ Soru Çöz",
            "📊 İstatistikler",
            "👤 Profilim"
        ]

        secilen_sayfa = st.radio(
            "Ana Menü",
            sayfalar,
            horizontal=True,
            key="ana_menu",
            label_visibility="collapsed"
        )

        st.session_state.sayfa = secilen_sayfa
        st.divider()

        # ---------------- ANA SAYFA ----------------

        if secilen_sayfa == "🏠 Ana Sayfa":

            st.markdown(
                f'<div class="section-title">Merhaba, {username}! 👋</div>',
                unsafe_allow_html=True
            )

            st.write("Bugün LGS hedefin için bir adım daha atmaya hazır mısın?")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown(f"""
                <div class="info-card">
                    <div>🏆 Toplam Puan</div>
                    <h2>{puan}</h2>
                    <p>Başarı puanın</p>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="info-card">
                    <div>📝 Çözülen Soru</div>
                    <h2>{cozulen}</h2>
                    <p>Toplam cevapladığın soru</p>
                </div>
                """, unsafe_allow_html=True)

            with col3:
                st.markdown(f"""
                <div class="info-card">
                    <div>📚 Ders Sayısı</div>
                    <h2>6</h2>
                    <p>LGS dersleri</p>
                </div>
                """, unsafe_allow_html=True)

            st.markdown('<div class="section-title">🚀 Hızlı Başlangıç</div>',
                        unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:
                if st.button("✏️ Hemen Soru Çöz", use_container_width=True):
                    st.session_state.sayfa = "✏️ Soru Çöz"
                    st.rerun()

            with col2:
                if st.button("📚 Dersleri Gör", use_container_width=True):
                    st.session_state.sayfa = "📚 Dersler"
                    st.rerun()

            st.markdown('<div class="section-title">💡 Günün Mesajı</div>',
                        unsafe_allow_html=True)

            st.info(
                "Başarı bir günde gelmez. Her gün attığın küçük adımlar "
                "seni hedefine yaklaştırır. 💙"
            )

        # ---------------- DERSLER ----------------

        elif secilen_sayfa == "📚 Dersler":

            sayfa_basligi("📚 LGS Dersleri", "Çalışmak istediğin dersi seç.")

            for ders in dersler:
                if ders == "Türkçe":
                    st.markdown("### 📘 Türkçe")
                    st.write("Yazım kuralları ve Türkçe konularını çalış.")
                    if st.button("Türkçe Sorularına Git", key="turkce_git"):
                        st.session_state.sayfa = "✏️ Soru Çöz"
                        st.rerun()
                else:
                    st.markdown(f"### 📗 {ders}")
                    st.info("Bu ders yakında eklenecek.")

        # ---------------- SORU ÇÖZ ----------------

        elif secilen_sayfa == "✏️ Soru Çöz":

            sayfa_basligi(
                "✏️ Soru Çöz",
                "Bilgini test et, doğru cevaplarla puan kazan!"
            )

            ders = st.selectbox(
                "Ders seç:",
                dersler,
                key="soru_ders"
            )

            if ders != "Türkçe":
                st.info("Bu dersin soruları çok yakında eklenecek.")

            else:
                st.markdown("### 📘 Türkçe - Yazım Kuralları")

                konu = st.selectbox(
                    "Konu seç:",
                    list(soru_bankasi.keys()),
                    key="soru_konu"
                )

                sorular = soru_bankasi[konu]

                soru_no = st.selectbox(
                    "Soru numarası:",
                    range(len(sorular)),
                    format_func=lambda x: f"Soru {x + 1}",
                    key="soru_numarasi"
                )

                soru = sorular[soru_no]

                st.progress((soru_no + 1) / len(sorular))

                st.markdown("### " + soru["soru"])

                cevap = st.radio(
                    "Cevabını seç:",
                    soru["secenekler"],
                    index=None,
                    key=f"cevap_{konu}_{soru_no}"
                )

                if st.button(
                    "✅ Cevabımı Kontrol Et",
                    use_container_width=True
                ):
                    if cevap is None:
                        st.warning("Önce bir seçenek işaretlemelisin.")
                    else:
                        dogru_mu = cevap == soru["cevap"]
                        soru_id = f"{konu}_{soru_no}"

                        try:
                            sonuc = supabase.rpc(
                                "record_answer",
                                {
                                    "p_question_id": soru_id,
                                    "p_is_correct": dogru_mu
                                }
                            ).execute()

                            if sonuc.data is True:
                                if dogru_mu:
                                    st.success(
                                        "🎉 Harika! Doğru cevap! +10 puan"
                                    )
                                else:
                                    st.error("❌ Yanlış cevap.")

                                st.info(soru["aciklama"])
                            else:
                                st.warning(
                                    "Bu soruyu daha önce cevaplamışsın. "
                                    "Tekrar puan kazanamazsın."
                                )

                            profil = profil_getir()

                            if profil:
                                st.metric(
                                    "🏆 Güncel Puanın",
                                    profil["points"]
                                )

                        except Exception as e:
                            st.error("Cevap kaydedilemedi.")
                            st.code(
                                f"{type(e).__name__}: {str(e)[:400]}"
                            )

        # ---------------- İSTATİSTİKLER ----------------

        elif secilen_sayfa == "📊 İstatistikler":

            sayfa_basligi(
                "📊 İstatistiklerim",
                "Çalışma durumunu ve gelişimini takip et."
            )

            col1, col2 = st.columns(2)

            col1.metric("🏆 Toplam Puan", puan)
            col2.metric("📝 Çözülen Soru", cozulen)

            st.markdown("### 📈 Soru İlerlemem")

            ilerleme = min(cozulen / toplam_soru, 1.0)

            st.progress(ilerleme)

            st.write(
                f"Mevcut Türkçe soru bankasında {toplam_soru} soru bulunuyor."
            )
            st.write(
                f"Profilinde kayıtlı çözülen soru sayısı: {cozulen}"
            )

            st.caption(
                "Bu gösterge toplam çözülen soru sayısını esas alır; "
                "doğru cevap yüzdesi değildir."
            )

        # ---------------- PROFİL ----------------

        elif secilen_sayfa == "👤 Profilim":

            sayfa_basligi(
                "👤 Öğrenci Profilim",
                "Hesap bilgilerini ve başarı durumunu görüntüle."
            )

            st.markdown("### 👋 " + username)

            st.metric("🏆 Toplam Puan", puan)
            st.metric("📝 Çözülen Soru", cozulen)

            st.divider()

            st.markdown("### ⚙️ Hesap İşlemleri")

            if st.button("🚪 Güvenli Çıkış Yap", use_container_width=True):
                cikis_yap()

        st.divider()

        st.caption("🎓 LGS Akademi by Mert | Başarıya birlikte!")

    except Exception as e:
        st.error("Uygulama yüklenirken bir hata oluştu.")
        st.code(f"{type(e).__name__}: {str(e)[:400]}")
