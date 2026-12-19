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

HARFLER = "ABCDEFGH"

toplam_soru = sum(
    len(sorular)
    for konular in SORULAR.values()
    for sorular in konular.values()
)


def ders_soru_sayisi(ders):
    return sum(len(s) for s in SORULAR.get(ders, {}).values())


# ---------------- TASARIM ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

.stApp {
    background:#F3F6FC;
    font-family:'Inter',sans-serif;
}
header[data-testid="stHeader"] {background:transparent;}
.block-container {
    max-width:1250px;
    padding-top:1.5rem;
    padding-bottom:3rem;
}
#MainMenu,footer {visibility:hidden;}

.hero {
    background:linear-gradient(115deg,#07183F 0%,#103C88 55%,#1765C5 100%);
    border:1px solid rgba(255,255,255,.15);
    border-radius:24px;
    padding:34px;
    color:white;
    margin-bottom:24px;
    box-shadow:0 12px 30px rgba(10,40,100,.18);
    position:relative;
    overflow:hidden;
}
.hero:after {
    content:"🎓";
    position:absolute;
    right:55px;
    top:12px;
    font-size:105px;
}
.hero h1 {
    color:white!important;
    font-size:36px;
    font-weight:900;
    margin:0;
}
.hero p {
    color:#DCE8FF!important;
    font-size:16px;
    margin-top:10px;
}
.gold {color:#FFC83D;}
.welcome {
    color:#102B5C;
    font-size:27px;
    font-weight:900;
    margin:10px 0 5px;
}
.subtitle {color:#71809A;font-size:15px;margin-bottom:20px;}
.section-title {
    color:#102B5C;
    font-size:23px;
    font-weight:900;
    margin-top:26px;
    margin-bottom:14px;
}
.stat-card {
    background:white;
    border:1px solid #E2E9F5;
    border-radius:20px;
    padding:21px;
    min-height:145px;
    box-shadow:0 7px 22px rgba(20,50,100,.055);
}
.stat-icon {font-size:30px;margin-bottom:7px;}
.stat-label {color:#71809A;font-size:14px;font-weight:700;}
.stat-number {color:#102B5C;font-size:34px;font-weight:900;margin-top:4px;}
.stat-note {color:#8794A9;font-size:12px;}
.quick-card {
    background:linear-gradient(135deg,#1765D1,#103E99);
    border-radius:18px;
    padding:21px;
    color:white;
    min-height:115px;
}
.quick-card h3 {color:white!important;font-size:18px;font-weight:800;}
.quick-card p {color:#E2ECFF!important;font-size:13px;}
.quick-icon {font-size:32px;}
.message-card {
    background:linear-gradient(120deg,#0A2255,#174C9E);
    color:white;
    border-radius:20px;
    padding:24px;
    min-height:160px;
}
.message-card h3 {color:#FFD45C!important;}
.message-card p {color:white!important;line-height:1.7;}
.reminder-card {
    background:white;
    border:1px solid #E1E9F6;
    border-radius:20px;
    padding:24px;
}
.reminder-card h3 {color:#12336D!important;}
.reminder-card p {color:#61718D!important;line-height:1.7;}
.course-card {
    background:white;
    border:1px solid #E1E9F6;
    border-radius:18px;
    padding:20px;
    min-height:145px;
    box-shadow:0 5px 18px rgba(20,50,100,.05);
}
.course-icon {font-size:32px;}
.course-card h3 {color:#14336B!important;font-size:17px;}
.course-card p {color:#71809A!important;font-size:13px;}
.gold-line {
    height:4px;
    background:linear-gradient(90deg,#F6B91C,#FFE18A);
    border-radius:10px;
    margin-top:12px;
}
.stButton>button {
    background:linear-gradient(110deg,#1765D1,#1045A5);
    color:white;
    border:none;
    border-radius:12px;
    min-height:45px;
    font-weight:800;
}
.stButton>button:hover {
    background:linear-gradient(110deg,#0E4BAA,#092F78);
    color:white;
    border:none;
}
div[data-testid="stMetric"] {
    background:white;
    border:1px solid #E1E9F6;
    padding:17px;
    border-radius:16px;
}
div[role="radiogroup"] {
    background:white;
    border:1px solid #E1E9F6;
    border-radius:14px;
    padding:8px;
}
hr {border-color:#E2E9F5;}
[data-testid="stForm"] {
    background:white;
    border:1px solid #E2E9F5;
    border-radius:18px;
    padding:22px;
}
.question-card {
    background:white;
    border:1px solid #DCE6F5;
    border-radius:18px;
    padding:25px;
    box-shadow:0 5px 18px rgba(20,50,100,.05);
}
@media(max-width:700px) {
    .hero {padding:24px;}
    .hero h1 {font-size:27px;}
    .hero:after {right:15px;top:20px;font-size:55px;}
    .welcome {font-size:23px;}
}
</style>
""", unsafe_allow_html=True)


# ---------------- OTURUM ----------------

for key in ["access_token", "refresh_token", "user_id"]:
    if key not in st.session_state:
        st.session_state[key] = None

if "ana_menu" not in st.session_state:
    st.session_state.ana_menu = "🏠 Ana Sayfa"

if "soru_index" not in st.session_state:
    st.session_state.soru_index = 0

if "soru_konu_secimi" not in st.session_state:
    st.session_state.soru_konu_secimi = None

if "cevaplar" not in st.session_state:
    st.session_state.cevaplar = {}

if "kontrol_edilenler" not in st.session_state:
    st.session_state.kontrol_edilenler = {}

if "soru_sonuc" not in st.session_state:
    st.session_state.soru_sonuc = {}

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
    return sonuc.data[0] if sonuc.data else None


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


def derse_git(ders):
    st.session_state.soru_ders = ders
    st.session_state.ana_menu = "✏️ Soru Çöz"


def soru_degistir(yeni_index):
    st.session_state.soru_index = yeni_index


def soru_kimligi(ders, konu, index):
    # Türkçe için eski kimlik biçimi korunur; öğrencilerin ilerlemesi bozulmaz.
    konu_sirasi = list(SORULAR[ders].keys()).index(konu)
    onek = "lgs_v2" if ders == "Türkçe" else f"lgs_{ders}"
    return f"{onek}_{konu_sirasi}_{index + 1}"


def secenek_sirasi(qid):
    # Şıkları her öğrenci için karışık ama sabit sıraya koyar.
    # sira[g] = g. görünen şıkkın, listedeki gerçek numarası
    sira = list(range(4))
    random.Random(f"{qid}:{st.session_state.user_id}").shuffle(sira)
    return sira


def gorsel_goster(gorsel):
    if not gorsel:
        return

    if gorsel.lstrip().startswith("<"):
        st.markdown(gorsel, unsafe_allow_html=True)
    else:
        try:
            st.image(gorsel)
        except Exception:
            st.warning(f"Görsel yüklenemedi: {gorsel}")


def soru_goster(ders, konu, index):
    sorular = SORULAR[ders][konu]
    soru = sorular[index]
    metin, secenekler, dogru_index, aciklama = soru[:4]
    gorsel = soru[4] if len(soru) > 4 else None
    qid = soru_kimligi(ders, konu, index)
    sira = secenek_sirasi(qid)

    kontrol_edildi = st.session_state.kontrol_edilenler.get(qid, False)

    st.progress((index + 1) / len(sorular))

    st.markdown(f"""
    <div class="question-card">
        <div class="stat-label">{html.escape(konu.upper())}</div>
        <h3 style="color:#14336B">Soru {index + 1} / {len(sorular)}</h3>
        <p style="color:#243B63;font-size:19px;font-weight:700">
            {html.escape(metin)}
        </p>
    </div>
    """, unsafe_allow_html=True)

    gorsel_goster(gorsel)

    onceki = st.session_state.cevaplar.get(qid)
    onceki_pozisyon = sira.index(onceki) if onceki is not None else None

    secilen = st.radio(
        "Cevabını seç:",
        list(range(len(sira))),
        format_func=lambda g: f"{HARFLER[g]}) {secenekler[sira[g]]}",
        index=onceki_pozisyon,
        key=f"cevap_radio_{qid}",
        disabled=kontrol_edildi
    )

    if secilen is not None:
        st.session_state.cevaplar[qid] = sira[secilen]

    if not kontrol_edildi:
        if st.button(
            "✅ Cevabımı Kontrol Et",
            key=f"kontrol_{qid}",
            use_container_width=True
        ):
            if secilen is None:
                st.warning("Önce bir seçenek işaretlemelisin.")
            else:
                dogru_mu = sira[secilen] == dogru_index

                try:
                    sonuc = supabase.rpc(
                        "record_answer",
                        {
                            "p_question_id": qid,
                            "p_is_correct": dogru_mu
                        }
                    ).execute()

                    st.session_state.kontrol_edilenler[qid] = True
                    st.session_state.soru_sonuc[qid] = {
                        "dogru": dogru_mu,
                        "yeni_kayit": sonuc.data is True
                    }
                    st.rerun()

                except Exception as e:
                    st.error("Cevap kaydedilemedi.")
                    st.code(f"{type(e).__name__}: {str(e)[:400]}")

    else:
        sonuc = st.session_state.soru_sonuc.get(qid, {})

        st.divider()

        if sonuc.get("dogru"):
            if sonuc.get("yeni_kayit"):
                st.success("🎉 Harika! Doğru cevap! +10 puan")
            else:
                st.success("🎉 Doğru cevap!")
                st.info("Bu soruyu daha önce çözdüğün için tekrar puan kazanmadın.")
        else:
            g = sira.index(dogru_index)
            st.error(f"❌ Yanlış cevap. Doğru cevap: {HARFLER[g]}) {secenekler[dogru_index]}")

        st.info(aciklama)

    st.divider()

    onceki_kol, bosluk, sonraki_kol = st.columns([1, 1, 1])

    with onceki_kol:
        st.button(
            "⬅️ Önceki Soru",
            key=f"onceki_{qid}",
            disabled=index == 0,
            use_container_width=True,
            on_click=soru_degistir,
            args=(index - 1,)
        )

    with sonraki_kol:
        st.button(
            "Sonraki Soru ➡️",
            key=f"sonraki_{qid}",
            disabled=index == len(sorular) - 1,
            use_container_width=True,
            on_click=soru_degistir,
            args=(index + 1,)
        )
