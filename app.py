
import streamlit as st
from supabase import create_client
import html

st.set_page_config(
    page_title="LGS Akademi by Mert",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- SUPABASE BAĞLANTISI ----------------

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

ders_ikonlari = {
    "Türkçe": "📘",
    "Matematik": "📐",
    "Fen Bilimleri": "🔬",
    "T.C. İnkılap Tarihi": "🏛️",
    "Din Kültürü": "📖",
    "İngilizce": "🌍"
}

toplam_soru = sum(len(sorular) for sorular in soru_bankasi.values())


# ---------------- PREMIUM TASARIM ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

.stApp {
    background: #F3F6FC;
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

#MainMenu, footer {
    visibility: hidden;
}

.hero {
    background: linear-gradient(115deg, #07183F 0%, #103C88 55%, #1765C5 100%);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 24px;
    padding: 34px;
    color: white;
    margin-bottom: 24px;
    box-shadow: 0 12px 30px rgba(10, 40, 100, 0.18);
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "🎓";
    position: absolute;
    right: 55px;
    top: 12px;
    font-size: 105px;
    opacity: 0.85;
}

.hero h1 {
    color: white !important;
    font-size: 36px;
    font-weight: 900;
    margin: 0;
    letter-spacing: -1px;
}

.hero p {
    color: #DCE8FF !important;
    font-size: 16px;
    margin-top: 10px;
    margin-bottom: 0;
}

.gold {
    color: #FFC83D;
}

.welcome {
    color: #102B5C;
    font-size: 27px;
    font-weight: 900;
    margin: 10px 0 5px 0;
}

.subtitle {
    color: #71809A;
    font-size: 15px;
    margin-bottom: 20px;
}

.section-title {
    color: #102B5C;
    font-size: 23px;
    font-weight: 900;
    margin-top: 26px;
    margin-bottom: 14px;
}

.stat-card {
    background: white;
    border: 1px solid #E2E9F5;
    border-radius: 20px;
    padding: 21px;
    min-height: 145px;
    box-shadow: 0 7px 22px rgba(20, 50, 100, 0.055);
}

.stat-icon {
    font-size: 30px;
    margin-bottom: 7px;
}

.stat-label {
    color: #71809A;
    font-size: 14px;
    font-weight: 700;
}

.stat-number {
    color: #102B5C;
    font-size: 34px;
    font-weight: 900;
    margin-top: 4px;
}

.stat-note {
    color: #8794A9;
    font-size: 12px;
}

.quick-card {
    background: linear-gradient(135deg, #1765D1, #103E99);
    border-radius: 18px;
    padding: 21px;
    color: white;
    min-height: 115px;
    box-shadow: 0 8px 20px rgba(20, 70, 160, 0.17);
}

.quick-card h3 {
    color: white !important;
    font-size: 18px;
    font-weight: 800;
    margin: 0 0 7px 0;
}

.quick-card p {
    color: #E2ECFF !important;
    font-size: 13px;
    margin: 0;
}

.quick-icon {
    font-size: 32px;
    margin-bottom: 7px;
}

.message-card {
    background: linear-gradient(120deg, #0A2255, #174C9E);
    color: white;
    border-radius: 20px;
    padding: 24px;
    min-height: 160px;
    box-shadow: 0 8px 20px rgba(10, 40, 100, 0.12);
}

.message-card h3 {
    color: #FFD45C !important;
    font-size: 19px;
    margin-top: 0;
}

.message-card p {
    color: white !important;
    font-size: 16px;
    line-height: 1.7;
}

.reminder-card {
    background: white;
    border: 1px solid #E1E9F6;
    border-radius: 20px;
    padding: 24px;
    min-height: 160px;
}

.reminder-card h3 {
    color: #12336D !important;
    font-size: 19px;
}

.reminder-card p {
    color: #61718D !important;
    line-height: 1.7;
}

.course-card {
    background: white;
    border: 1px solid #E1E9F6;
    border-radius: 18px;
    padding: 20px;
    min-height: 145px;
    box-shadow: 0 5px 18px rgba(20, 50, 100, 0.05);
}

.course-icon {
    font-size: 32px;
}

.course-card h3 {
    color: #14336B !important;
    font-size: 17px;
    margin: 10px 0 5px 0;
}

.course-card p {
    color: #71809A !important;
    font-size: 13px;
}

.gold-line {
    height: 4px;
    background: linear-gradient(90deg, #F6B91C, #FFE18A);
    border-radius: 10px;
    margin-top: 12px;
}

.stButton > button {
    background: linear-gradient(110deg, #1765D1, #1045A5);
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 45px;
    font-weight: 800;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(110deg, #0E4BAA, #092F78);
    color: white;
    border: none;
    transform: translateY(-1px);
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E1E9F6;
    padding: 17px;
    border-radius: 16px;
}

div[role="radiogroup"] {
    background: white;
    border: 1px solid #E1E9F6;
    border-radius: 14px;
    padding: 8px;
}

div[role="radiogroup"] label {
    font-weight: 700;
}

.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #F5B91B, #FFD967);
}

hr {
    border-color: #E2E9F5;
}

[data-testid="stForm"] {
    background: white;
    border: 1px solid #E2E9F5;
    border-radius: 18px;
    padding: 22px;
}

.stTextInput input, .stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

@media (max-width: 700px) {
    .hero {
        padding: 24px;
    }
    .hero h1 {
        font-size: 27px;
    }
    .hero:after {
        right: 15px;
        top: 20px;
        font-size: 55px;
    }
    .welcome {
        font-size: 23px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- OTURUM ----------------

for key in ["access_token", "refresh_token", "user_id"]:
    if key not in st.session_state:
        st.session_state[key] = None

if "ana_menu" not in st.session_state:
    st.session_state.ana_menu = "🏠 Ana Sayfa"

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
    st.session_state.ana_menu = "🏠 Ana Sayfa"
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

    st.session_state.ana_menu = "🏠 Ana Sayfa"
    st.rerun()


def sayfa_basligi(baslik, aciklama):
    st.markdown(f"""
    <div class="hero">
        <h1>{baslik}</h1>
        <p>{aciklama}</p>
    </div>
    """, unsafe_allow_html=True)


def sayfaya_git(sayfa):
    st.session_state.ana_menu = sayfa


# ---------------- GİRİŞ VE KAYIT ----------------

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero">
        <h1>🎓 LGS <span class="gold">AKADEMİ</span></h1>
        <p>BY MERT</p>
        <p>Başarıya giden yol burada başlar. Kendine inan, hedefine ulaş!</p>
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

        username = html.escape(str(profil.get("username", "Öğrenci")))
        puan = int(profil.get("points", 0) or 0)
        cozulen = int(profil.get("solved_count", 0) or 0)

        # ÜST BANNER

        st.markdown("""
        <div class="hero">
            <h1>🎓 LGS <span class="gold">AKADEMİ</span></h1>
            <p>Kendine inan, çalış ve hedefine ulaş!</p>
        </div>
        """, unsafe_allow_html=True)

        # MENÜ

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

        st.divider()

        # ---------------- ANA SAYFA ----------------

        if secilen_sayfa == "🏠 Ana Sayfa":

            st.markdown(
                f'<div class="welcome">👋 Merhaba, {username}!</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="subtitle">Bugün LGS hedefin için bir adım daha atmaya hazır mısın?</div>',
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-icon">🏆</div>
                    <div class="stat-label">TOPLAM PUANIN</div>
                    <div class="stat-number">{puan}</div>
                    <div class="stat-note">Başarı puanın</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-icon">📝</div>
                    <div class="stat-label">ÇÖZÜLEN SORU</div>
                    <div class="stat-number">{cozulen}</div>
                    <div class="stat-note">Cevapladığın toplam soru</div>
                </div>
                """, unsafe_allow_html=True)

            with col3:
                st.markdown("""
                <div class="stat-card">
                    <div class="stat-icon">📚</div>
                    <div class="stat-label">DERS SAYISI</div>
                    <div class="stat-number">6</div>
                    <div class="stat-note">LGS dersleri</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(
                '<div class="section-title">⚡ Hızlı Başlangıç</div>',
                unsafe_allow_html=True
            )

            q1, q2, q3, q4 = st.columns(4)

            with q1:
                st.markdown("""
                <div class="quick-card">
                    <div class="quick-icon">📚</div>
                    <h3>Dersleri Gör</h3>
                    <p>Tüm derslere göz at.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button(
                    "Derslere Git",
                    key="hizli_ders",
                    use_container_width=True,
                    on_click=sayfaya_git,
                    args=("📚 Dersler",)
                )

            with q2:
                st.markdown("""
                <div class="quick-card" style="background:linear-gradient(120deg,#7041D8,#4924A8)">
                    <div class="quick-icon">✏️</div>
                    <h3>Hemen Soru Çöz</h3>
                    <p>Bilgini test et.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button(
                    "Soru Çöz",
                    key="hizli_soru",
                    use_container_width=True,
                    on_click=sayfaya_git,
                    args=("✏️ Soru Çöz",)
                )

            with q3:
                st.markdown("""
                <div class="quick-card" style="background:linear-gradient(120deg,#0AAE91,#087D70)">
                    <div class="quick-icon">📊</div>
                    <h3>İstatistikler</h3>
                    <p>Gelişimini takip et.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button(
                    "İstatistiklere Git",
                    key="hizli_istatistik",
                    use_container_width=True,
                    on_click=sayfaya_git,
                    args=("📊 İstatistikler",)
                )

            with q4:
                st.markdown("""
                <div class="quick-card" style="background:linear-gradient(120deg,#F0A21A,#D8750C)">
                    <div class="quick-icon">👤</div>
                    <h3>Profilim</h3>
                    <p>Hesabını görüntüle.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button(
                    "Profilime Git",
                    key="hizli_profil",
                    use_container_width=True,
                    on_click=sayfaya_git,
                    args=("👤 Profilim",)
                )

            st.markdown("<br>", unsafe_allow_html=True)

            ilerleme = min(cozulen / toplam_soru, 1.0)

            st.markdown(f"""
            <div class="message-card">
                <h3>💡 Günün Mesajı</h3>
                <p><i>“Başarı bir günde gelmez. Her gün attığın küçük adımlar seni hedefine yaklaştırır.”</i></p>
                <p><b>Hayallerine bir adım daha yakınsın!</b> 🚀</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="section-title">🎯 Soru Bankası İlerlemen</div>',
                        unsafe_allow_html=True)

            st.progress(ilerleme)
            st.write(f"Toplam {toplam_soru} Türkçe sorusundan {min(cozulen, toplam_soru)} tanesini çözdün.")

            st.markdown("""
            <div class="reminder-card">
                <h3>⭐ Unutma!</h3>
                <p>LGS'de başarılı olmak için düzenli çalışmak en önemli adımdır.</p>
                <h3 style="color:#1555B5 !important;">Sen başarabilirsin! 💙</h3>
            </div>
            """, unsafe_allow_html=True)

        # ---------------- DERSLER ----------------

        elif secilen_sayfa == "📚 Dersler":

            sayfa_basligi(
                "📚 LGS Dersleri",
                "Çalışmak istediğin dersi seç ve hedeflerine yaklaş."
            )

            for i in range(0, len(dersler), 2):
                cols = st.columns(2)

                for j, col in enumerate(cols):
                    index = i + j

                    if index >= len(dersler):
                        continue

                    ders = dersler[index]
                    ikon = ders_ikonlari[ders]

                    with col:
                        st.markdown(f"""
                        <div class="course-card">
                            <div class="course-icon">{ikon}</div>
                            <h3>{ders}</h3>
                            <p>{"Yazım kuralları ve Türkçe konularını çalış." if ders == "Türkçe" else "Bu dersin içerikleri yakında eklenecek."}</p>
                            <div class="gold-line"></div>
                        </div>
                        """, unsafe_allow_html=True)

                        if ders == "Türkçe":
                            st.button(
                                "Türkçe Sorularına Git",
                                key="ders_turkce",
                                use_container_width=True,
                                on_click=sayfaya_git,
                                args=("✏️ Soru Çöz",)
                            )
                        else:
                            st.button(
                                "Yakında Eklenecek",
                                key=f"ders_{index}",
                                disabled=True,
                                use_container_width=True
                            )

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

                st.markdown(f"""
                <div class="course-card">
                    <div class="stat-label">{konu.upper()}</div>
                    <h3>{soru['soru']}</h3>
                </div>
                """, unsafe_allow_html=True)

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

            st.markdown(f"""
            <div class="course-card">
                <div class="course-icon">👤</div>
                <h3>{username}</h3>
                <p>LGS Akademi öğrencisi</p>
                <div class="gold-line"></div>
            </div>
            """, unsafe_allow_html=True)

            st.metric("🏆 Toplam Puan", puan)
            st.metric("📝 Çözülen Soru", cozulen)

            st.divider()

            st.markdown("### ⚙️ Hesap İşlemleri")

            if st.button("🚪 Güvenli Çıkış Yap", use_container_width=True):
                cikis_yap()

        st.divider()

        st.markdown(
            '<p style="text-align:center;color:#8492A8;font-size:13px;">🎓 LGS Akademi by Mert | Başarıya birlikte!</p>',
            unsafe_allow_html=True
        )

    except Exception as e:
        st.error("Uygulama yüklenirken bir hata oluştu.")
        st.code(f"{type(e).__name__}: {str(e)[:400]}")
