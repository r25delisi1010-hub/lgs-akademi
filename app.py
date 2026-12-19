import html
import random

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
# ---------------- GÖRSELLER ----------------
# Bir sorunun 5. elemanı olarak eklenir.
# HTML ise "<" ile başlar, resim ise dosya yolu ya da https adresi yazılır.
# Örnek: ("Soru?", ["a", "b", "c", "d"], 1, "Açıklama", "assets/sekil1.png")

GORSEL_DE = """<div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3"><b>Cümle:</b><br><br><span style="font-size:20px;color:#1555b5">Annem de babam da bugün gelecek.</span><hr><small>Cümledeki bağlaçları incele.</small></div>"""

GORSEL_KI = """<div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3"><b>Örnekler:</b><table style="width:100%;border-collapse:collapse"><tr><th style="padding:8px;border:1px solid #ddd">Sözcük</th><th style="padding:8px;border:1px solid #ddd">Yazım</th></tr><tr><td style="padding:8px;border:1px solid #ddd">Evdeki</td><td style="padding:8px;border:1px solid #ddd">Bitişik</td></tr><tr><td style="padding:8px;border:1px solid #ddd">Duydum ki</td><td style="padding:8px;border:1px solid #ddd">Ayrı</td></tr><tr><td style="padding:8px;border:1px solid #ddd">Seninki</td><td style="padding:8px;border:1px solid #ddd">Bitişik</td></tr></table></div>"""

GORSEL_BUYUK = """<div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3"><b>Tarih bilgisi</b><div style="font-size:24px;color:#1555b5;text-align:center;padding:15px">29 Ekim 1923</div><p style="text-align:center">Cumhuriyet'in ilan edildiği tarih</p></div>"""

GORSEL_SAYI = """<div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3"><b>Sıra sayıları</b><table style="width:100%;border-collapse:collapse"><tr><th style="padding:8px;border:1px solid #ddd">Sayı</th><th style="padding:8px;border:1px solid #ddd">Yazılışı</th></tr><tr><td style="padding:8px;border:1px solid #ddd">1</td><td style="padding:8px;border:1px solid #ddd">1'inci</td></tr><tr><td style="padding:8px;border:1px solid #ddd">2</td><td style="padding:8px;border:1px solid #ddd">2'nci</td></tr><tr><td style="padding:8px;border:1px solid #ddd">3</td><td style="padding:8px;border:1px solid #ddd">3'üncü</td></tr></table></div>"""


# ---------------- SORU BANKASI ----------------
# SORULAR[ders][konu] = [ (soru, [4 şık], doğru_şık_numarası, açıklama), ... ]
# Doğru şık numarası 0'dan başlar: 0 = ilk şık, 1 = ikinci şık...
# Yeni ders eklemek için "Matematik": {...} satırını SORULAR'a eklemen yeterli.

SORULAR = {
    "Türkçe": {

        "De / Da'nın Yazımı": [
            ("Aşağıdaki cümlelerin hangisinde de bağlacı doğru yazılmıştır?", ["Bende seninle geleceğim.", "Ben de seninle geleceğim.", "Ev de kimse yok.", "Kitap ta masada."], 1, "Bağlaç olan de ayrı yazılır."),
            ("Hangi cümlede -de bulunma eki kullanılmıştır?", ["Ben de geldim.", "Sen de biliyorsun.", "Evde kimse yok.", "O da gelecek."], 2, "Evde sözcüğündeki -de bulunma hâl ekidir ve bitişik yazılır."),
            ("Hangi cümlede yazım yanlışı vardır?", ["Bahçede oyun oynadık.", "Ben de kitap aldım.", "Sende bizimle gel.", "Okulda tören vardı."], 2, "Buradaki de bağlaçtır: Sen de şeklinde ayrı yazılmalıdır."),
            ("Hangi cümlede de'nin yazımı doğrudur?", ["Kitap da masada duruyor.", "Sınıf ta kimse yok.", "Ayşe'de bizimle geldi.", "Benimde kalemim var."], 0, "Kitap da ifadesindeki de bağlaçtır ve ayrı yazılır."),
            ("Aşağıdaki cümlelerin hangisinde de ayrı yazılmalıdır?", ["Çantada kalem var.", "Sokakta yürüdük.", "Sen de haklısın.", "Masada defter var."], 2, "Sen de ifadesinde de bağlaçtır."),
            ("'Evdeki hesap çarşıya uymaz.' cümlesindeki de nasıl yazılmıştır?", ["Bağlaç olarak ayrı", "Bulunma eki olarak bitişik", "Yanlış yazılmış", "Soru eki olarak"], 1, "Evdeki sözcüğünde bulunma eki vardır ve bitişik yazılır."),
            ("Hangi seçenekte de bağlaç olarak kullanılmıştır?", ["Okulda bekledim.", "Bahçede oynadık.", "Ben de geleceğim.", "Evde oturuyorum."], 2, "Ben de ifadesinde de, cümleye ekleme anlamı katan bağlaçtır."),
            ("Hangi cümlede yazım yanlışı yoktur?", ["Sende bunu biliyorsun.", "Kitap ta çok güzeldi.", "Bahçede çiçekler açmış.", "Bizimde evimiz var."], 2, "Bahçede sözcüğündeki -de bulunma ekidir ve bitişik yazılmıştır."),
            ("'Ben de sınava hazırlanıyorum.' cümlesinde de'nin görevi nedir?", ["Bulunma eki", "Bağlaç", "Yapım eki", "Çoğul eki"], 1, "Ben de ifadesinde de bağlaçtır ve ayrı yazılır."),
            ("Hangi cümlede de bitişik yazılmalıdır?", ["O da gelecek.", "Sen de oku.", "Sınıfta öğrenciler var.", "Ben de gördüm."], 2, "Sınıfta sözcüğündeki -ta bulunma hâl ekidir."),
            ("Aşağıdaki cümlelerden hangisi doğrudur?", ["Bende seni bekledim.", "Ben de seni bekledim.", "Ben'de seni bekledim.", "Ben de' seni bekledim."], 1, "Bağlaç olan de ayrı yazılır."),
            ("Hangi cümlede de'nin yazımı yanlıştır?", ["Evde yemek yaptık.", "Ben de katıldım.", "Okul da tören var.", "Parkta yürüdük."], 2, "Okulda bulunma anlamındadır; bitişik yazılmalıdır."),
            ("'Annem de babam da geldi.' cümlesinde kaç tane de bağlacı vardır?", ["1", "2", "3", "4"], 1, "Annem de ve babam da ifadelerinde iki ayrı bağlaç vardır.", GORSEL_DE),
            ("Hangi cümlede de çıkarıldığında cümlenin anlamı bozulmaz?", ["Evde oturuyorum.", "Bahçede oynadım.", "Ben de geldim.", "Okulda kaldım."], 2, "Bağlaç olan de çıkarıldığında cümlenin temel anlamı korunur."),
            ("Hangi seçenekte bağlaç olan de yanlış yazılmıştır?", ["Sen de gel.", "O da biliyor.", "Bizde katılacağız.", "Ben de gördüm."], 2, "Biz de şeklinde ayrı yazılmalıdır."),
            ("Aşağıdaki cümlelerin hangisinde bulunma eki vardır?", ["Ali de geldi.", "Kitap da güzeldi.", "Masada telefon var.", "Ben de okudum."], 2, "Masada sözcüğündeki -da bulunma ekidir."),
            ("Hangi cümlede de'nin yazımı doğrudur?", ["Arkadaşımda gelecek.", "Arkadaşım da gelecek.", "Arkadaşım da' gelecek.", "Arkadaşım-da gelecek."], 1, "Burada de bağlaçtır ve ayrı yazılır."),
            ("'Çocuklar okulda bekliyor.' cümlesindeki -da hangi anlamı verir?", ["Ayrılma", "Bulunma", "Yönelme", "Belirtme"], 1, "Okulda sözcüğü bulunma anlamı taşır."),
            ("Hangi cümlede de ayrı yazılması gerekir?", ["Dolapta kıyafet var.", "Yolda araba gördüm.", "Kardeşim de gelecek.", "Bahçede top oynadık."], 2, "Kardeşim de ifadesinde de bağlaçtır."),
            ("Aşağıdaki cümlelerin hangisinde yazım yanlışı yoktur?", ["Bende kitap okuyacağım.", "Sınıf da sessizdi.", "O da bizimle gelecek.", "Ev de kimse yok."], 2, "O da ifadesindeki de bağlaç olduğu için ayrı yazılır."),
        ],

        "Ki'nin Yazımı": [
            ("Aşağıdakilerden hangisi doğru yazılmıştır?", ["Duydumki gelmişsin.", "Evde ki kitap benim.", "Biliyorum ki başaracaksın.", "Hal buki çok kolaydı."], 2, "Bağlaç olan ki ayrı yazılır."),
            ("Hangisinde ki bitişik yazılmalıdır?", ["Öyle ki şaşırdım.", "Yarınki sınav zor.", "Dedi ki gelmeyecek.", "İnanıyorum ki başarır."], 1, "Sıfat yapan -ki eki bitişik yazılır."),
            ("Hangi cümlede yazım yanlışı vardır?", ["Dünkü maç güzeldi.", "Belli ki yorulmuşsun.", "Evdeki hesap tutmadı.", "Anladımki haklısın."], 3, "Anladım ki şeklinde ayrı yazılmalıdır."),
            ("Hangi sözcükte ki eki bitişik yazılmıştır?", ["Demek ki", "Öyle ki", "Sınıftaki", "Bilirim ki"], 2, "Sınıftaki sözcüğünde -ki ektir ve bitişik yazılır."),
            ("Hangi cümlede ki ayrı yazılmalıdır?", ["Masadaki kalem", "Duvardaki saat", "Öyle güzel ki", "Bugünkü ders"], 2, "Öyle ki ifadesinde ki bağlaçtır."),
            ("'Benimki daha yeni.' cümlesindeki ki nedir?", ["Bağlaç", "İlgi zamiri", "Soru eki", "Bulunma eki"], 1, "Benimki sözcüğündeki -ki ilgi zamiridir ve bitişik yazılır."),
            ("Hangisinin yazımı doğrudur?", ["Oysaki", "Oysa ki", "Madem ki", "Halbuki değil"], 0, "Oysaki kalıplaşmış bağlaçtır ve bitişik yazılır."),
            ("Hangi cümlede ki yanlış yazılmıştır?", ["Sanki beni gördü.", "Evdeki eşyalar eski.", "Duydum ki taşınmışsın.", "Öyleki çok şaşırdım."], 3, "Öyle ki şeklinde ayrı yazılmalıdır."),
            ("Aşağıdakilerden hangisi bitişik yazılır?", ["Ne var ki", "İyi ki", "Mademki", "O kadar ki"], 2, "Mademki bitişik yazılır."),
            ("'Sokaktaki çocuklar oynuyor.' cümlesinde ki'nin görevi nedir?", ["Bağlaç", "Sıfat yapan ek", "Soru eki", "Zamir"], 1, "Sokaktaki sözcüğünde -ki, çocukları belirten sıfat yapar.", GORSEL_KI),
            ("Hangi seçenekte ki ayrı yazılmıştır?", ["Dünkü", "Evdeki", "Seninki", "Demek ki"], 3, "Demek ki ifadesinde ki bağlaçtır."),
            ("Hangi cümle doğrudur?", ["Baktımki gelmiş.", "Öyle ki herkes şaşırdı.", "Yarın ki gezi iptal.", "Evde ki kitap kayıp."], 1, "Öyle ki bağlacı ayrı yazılır."),
            ("'Bahçedeki ağaç büyümüş.' cümlesinde ki neden bitişiktir?", ["Bağlaç olduğu için", "Sıfat yapan ek olduğu için", "Soru anlamı kattığı için", "Ünlem olduğu için"], 1, "Bahçedeki sözcüğünde -ki ektir."),
            ("Hangi sözcük yanlış yazılmıştır?", ["Bugünkü", "Dünkü", "Yarınki", "Ev deki"], 3, "Evdeki şeklinde bitişik yazılır."),
            ("Hangi cümlede bağlaç olan ki vardır?", ["Bahçedeki çiçek", "Sıradaki öğrenci", "Biliyorum ki gelecek", "Benimki kırıldı"], 2, "Biliyorum ki ifadesindeki ki bağlaçtır."),
            ("Aşağıdaki ifadelerden hangisi yanlış yazılmıştır?", ["İyi ki geldin.", "Sanki biliyor.", "Halbuki kolaydı.", "Madem ki geldin."], 3, "Mademki bitişik yazılır."),
            ("'Duvardaki tablo çok güzel.' cümlesinde 'duvardaki' sözcüğü hangi sözcüğü niteler?", ["Tablo", "Güzel", "Duvar", "Çok"], 0, "Duvardaki sözcüğündeki -ki eki sıfat yapar ve tabloyu niteler."),
            ("Hangi cümlede yazım yanlışı yoktur?", ["Anladımki doğruymuş.", "Sınıftaki öğrenciler geldi.", "Ev deki ışık açık.", "Öyleki şaşırdım."], 1, "Sınıftaki sözcüğünde -ki doğru biçimde bitişik yazılmıştır."),
            ("'Ne yazık ki geç kaldık.' cümlesinde ki nasıl yazılır?", ["Bitişik", "Ayrı", "Kesme işaretiyle", "Tireyle"], 1, "Ne yazık ki ifadesinde ki bağlaçtır."),
            ("Hangi seçenekte ki'nin yazımı doğrudur?", ["Duydumki", "Evde ki", "Seninki", "Yarın ki"], 2, "Seninki sözcüğündeki -ki bitişik yazılır."),
        ],

        "Mi Soru Ekinin Yazımı": [
            ("Hangisinde soru eki doğru yazılmıştır?", ["Geldinmi?", "Geliyor musun?", "Yaparmısın?", "Güzelmi?"], 1, "Mi soru eki ayrı yazılır."),
            ("Aşağıdakilerden hangisi yanlıştır?", ["Biliyor musun?", "Güzel mi?", "Gelecek misin?", "Geldinmi?"], 3, "Geldin mi şeklinde ayrı yazılmalıdır."),
            ("Bu kitabı okudun ____?", ["mu", "mü", "mi", "mı"], 0, "Okudun sözcüğünün son ünlüsü u olduğu için mu kullanılır."),
            ("Hangi cümlede soru eki yanlış yazılmıştır?", ["Sen de gelecek misin?", "Hazır mısın?", "Bunu gördün mü?", "Evdemisin?"], 3, "Evde misin şeklinde ayrı yazılmalıdır."),
            ("'Güzelmiş' sözcüğündeki 'miş' nedir?", ["Soru eki", "Ek-fiilin duyulan geçmiş zaman eki", "Bağlaç", "Çoğul eki"], 1, "-miş, ek-fiilin duyulan geçmiş zaman biçimidir; soru eki değildir ve bitişik yazılır."),
            ("Hangi cümlede mi doğru kullanılmıştır?", ["Geliyormusun?", "Beni duydun mu?", "Güzelmi?", "Okudunmu?"], 1, "Soru eki kendinden önceki kelimeden ayrı yazılır."),
            ("Çocuklar dışarı çıkacak ____?", ["mi", "mı", "mu", "mü"], 1, "Çıkacak sözcüğünün son ünlüsü a (kalın, düz) olduğu için mı kullanılır."),
            ("Hangi cümlede soru eki doğru yazılmıştır?", ["Seninle gelirmisin?", "Bunu yapabilir mi?", "Güzelmi acaba?", "Geldinmi?"], 1, "Yapabilir mi ifadesinde soru eki ayrı yazılmıştır."),
            ("'Yarın bizimle gelecek misin?' cümlesinde mi'nin görevi nedir?", ["Soru anlamı katmak", "Zaman bildirmek", "Çoğul yapmak", "İsim türetmek"], 0, "Mi soru eki cümleye soru anlamı katar."),
            ("Hangi seçenekte yazım yanlışı vardır?", ["Biliyor musun?", "Sen de mi geldin?", "Güzel mi güzel bir gün.", "Hazırmısın?"], 3, "Hazır mısın şeklinde ayrı yazılmalıdır."),
            ("'Okula gidecek miyiz?' cümlesinde soru eki nasıl yazılmıştır?", ["Bitişik", "Ayrı", "Kesme işaretiyle", "Yanlış"], 1, "Mi soru eki ayrı yazılmıştır."),
            ("Hangi cümlede mi yanlış kullanılmıştır?", ["Sen de mi geldin?", "Bunu alır mısın?", "Evdemi kaldın?", "Biliyor musun?"], 2, "Evde mi şeklinde ayrı yazılmalıdır."),
            ("Bu kalem senin ____?", ["mi", "mı", "mu", "mü"], 0, "Senin sözcüğünün son ünlüsü i olduğu için mi kullanılır."),
            ("Hangi cümle doğru yazılmıştır?", ["Neden gelmedinmi?", "Beni anladın mı?", "Güzelmi güzel.", "Senmisin?"], 1, "Anladın mı ifadesinde soru eki ayrı yazılmıştır."),
            ("'Çalışıyor muydu?' ifadesinde mu nasıl yazılmıştır?", ["Ayrı", "Bitişik", "Yanlış", "Kesme işaretiyle"], 0, "Soru eki ayrı yazılır; ardından gelen ekler soru ekine bitişebilir."),
            ("Hangisinde mi soru eki yoktur?", ["Geldin mi?", "Güzel mi?", "Bir mi iki mi?", "Mimik"], 3, "Mimik sözcüğündeki mi, soru eki değildir."),
            ("Hangi cümlede yazım yanlışı yoktur?", ["Bunu biliyormusun?", "Senin mi?", "Hazırmı?", "Okudunmu?"], 1, "Senin mi ifadesinde soru eki ayrı yazılmıştır."),
            ("'Gelecek miydin?' sözcüğünde mi'den sonra gelen ek nasıl yazılır?", ["Ayrı", "Mi'ye bitişik", "Kesme işaretiyle", "Tireyle"], 1, "Soru ekinden sonra gelen ekler soru ekine bitişik yazılır."),
            ("Hangi cümlede soru eki doğru kullanılmıştır?", ["Bakar mısın?", "Bakarmısın?", "Bakar mı sın?", "Bakarmı sın?"], 0, "Bakar mısın şeklinde yazılır."),
            ("Aşağıdakilerden hangisi doğru yazılmıştır?", ["Geldimi?", "Gelmişmi?", "Gelmiş mi?", "Gelmişmı?"], 2, "Gelmiş mi şeklinde ayrı yazılır."),
        ],

        "Birleşik Kelimeler": [
            ("Hangisi bitişik yazılır?", ["Her şey", "Bir şey", "Kahvaltı", "Hiç bir"], 2, "Kahvaltı bitişik yazılır."),
            ("Hangisinin yazımı doğrudur?", ["Baş ucu", "Bilinç altı", "Hanımeli", "Gök delen"], 2, "Hanımeli bitişik yazılır."),
            ("Aşağıdakilerden hangisi ayrı yazılır?", ["Bilgisayar", "Gecekondu", "Her şey", "Kahvaltı"], 2, "Her şey ayrı yazılır."),
            ("Hangi sözcüğün yazımı yanlıştır?", ["Birçok", "Birkaç", "Hiçbir", "Herkez"], 3, "Herkez değil herkes yazılır."),
            ("Hangisi bitişik yazılan birleşik kelimedir?", ["Pek çok", "İş birliği", "Bilgisayar", "Her gün"], 2, "Bilgisayar bitişik yazılır."),
            ("Hangi ifade doğru yazılmıştır?", ["Bir çok insan", "Birçok insan", "Bir-çok insan", "Bir çokinsan"], 1, "Birçok bitişik yazılır."),
            ("Hangisi ayrı yazılır?", ["Akşamüstü", "Olağanüstü", "Pek çok", "Çekyat"], 2, "Pek çok ayrı yazılır."),
            ("Hangi sözcük bitişik yazılır?", ["Baş öğretmen", "Akşam üzeri", "Aslanağzı", "Yan yana"], 2, "Aslanağzı bitişik yazılır."),
            ("Aşağıdakilerden hangisi doğru yazılmıştır?", ["Hiç bir", "Hiçbir", "Hiç-bir", "Hiç,bir"], 1, "Hiçbir bitişik yazılır."),
            ("Hangi kelime ayrı yazılır?", ["Kaptıkaçtı", "Hanımeli", "Ayaküstü", "Yan yana"], 3, "Yan yana ayrı yazılır."),
            ("Hangisi bitişik yazılır?", ["İş adamı", "Su böreği", "Bilinçaltı", "Hava durumu"], 2, "Bilinçaltı bitişik yazılır."),
            ("Hangi seçenekte yazım yanlışı vardır?", ["Birkaç kişi", "Her gün", "Hiçbir şey", "Bir kaç kişi"], 3, "Birkaç bitişik yazılır."),
            ("Hangisi ayrı yazılması gereken bir ifadedir?", ["Çekyat", "Gökdelen", "Pek çok", "Kahvaltı"], 2, "Pek çok ayrı yazılır."),
            ("Aşağıdaki kelimelerden hangisi bitişik yazılır?", ["Pek çok", "Art arda", "Olağanüstü", "Yanı sıra"], 2, "Olağanüstü bitişik yazılır."),
            ("Hangi cümlede yazım yanlışı vardır?", ["Birçok öğrenci katıldı.", "Her şey hazır.", "Hiç bir şey bilmiyorum.", "Pek çok kitap okudum."], 2, "Hiçbir şey şeklinde yazılmalıdır."),
            ("Hangisi bitişik yazılır?", ["Göz yaşı", "Gözyaşı", "Göz-yaşı", "Göz,yaşı"], 1, "Gözyaşı bitişik yazılır."),
            ("Hangi ifade doğru yazılmıştır?", ["Artarda", "Ardı sıra", "Art arda", "Ard arda"], 2, "Art arda ayrı yazılır."),
            ("Hangisi bitişik yazılır?", ["Baş başa", "Yanı sıra", "Birdenbire", "Peş peşe"], 2, "Birdenbire bitişik yazılır."),
            ("Hangi kelime ayrı yazılır?", ["Sütlaç", "Hanımeli", "Su böreği", "Gecekondu"], 2, "Su böreği ayrı yazılır."),
            ("Hangi seçenekte tüm kelimeler doğru yazılmıştır?", ["Herşey - bir kaç", "Birçok - hiçbir", "Pekçok - birkaç", "Herkez - birşey"], 1, "Birçok ve hiçbir doğru yazılmıştır."),
        ],

        "Büyük Harflerin Kullanımı": [
            ("Hangisinde büyük harf kullanımı doğrudur?", ["ankara'ya gittim.", "Türkçe dersini seviyorum.", "pazartesi günü geldim.", "türkiye çok güzel."], 1, "Dil adları büyük harfle başlar."),
            ("Hangisi yanlış yazılmıştır?", ["Mustafa Kemal Atatürk", "Akdeniz Bölgesi", "istanbul Boğazı", "Türk Dil Kurumu"], 2, "İstanbul özel adı büyük harfle başlamalıdır."),
            ("Hangi cümlede özel ad doğru yazılmıştır?", ["ayşe kitap okuyor.", "Mehmet Ankara'ya gitti.", "türkiye büyüktür.", "ali geldi."], 1, "Mehmet ve Ankara özel adları büyük harfle başlar."),
            ("Hangi seçenekte cümle başı büyük harfle doğru yazılmıştır?", ["kitabımı unuttum.", "Kitabımı unuttum.", "kITabımı unuttum.", "kitabımı Unuttum."], 1, "Cümleler büyük harfle başlar; cümle içindeki sözcükler özel ad değilse küçük harfle yazılır."),
            ("Hangi seçenekte bayram adı doğru yazılmıştır?", ["cumhuriyet bayramı", "Cumhuriyet Bayramı", "cumhuriyet Bayramı", "Cumhuriyet bayramı"], 1, "Ulusal bayram adlarının her kelimesi büyük harfle başlar."),
            ("Hangi cümlede büyük harf yanlışı vardır?", ["Türkçe konuşuyoruz.", "Van Gölü büyüktür.", "yaz tatili başladı.", "Türkiye'yi seviyorum."], 2, "Cümle başındaki Yaz sözcüğü büyük harfle başlamalıdır."),
            ("Hangi seçenekte kurum adı doğru yazılmıştır?", ["türk dil kurumu", "Türk Dil Kurumu", "Türk dil kurumu", "türk Dil Kurumu"], 1, "Kurum ve kuruluş adlarının kelimeleri büyük harfle başlar."),
            ("Hangi cümlede yön adı büyük harfle yazılmalıdır?", ["Türkiye'nin batısı", "Kuzey Anadolu", "evin güneyi", "şehrin doğusu"], 1, "Bölge ve özel coğrafi adlarda yön adları büyük harfle başlar."),
            ("Hangi cümle doğru yazılmıştır?", ["29 ekim Cumhuriyet Bayramı", "29 Ekim Cumhuriyet Bayramı", "29 Ekim cumhuriyet bayramı", "29 ekim cumhuriyet bayramı"], 1, "Ay adı ve bayram adı doğru biçimde büyük harfle yazılmıştır.", GORSEL_BUYUK),
            ("Hangi sözcük özel ad değildir?", ["İzmir", "Türkiye", "kalem", "Atatürk"], 2, "Kalem tür adıdır, özel ad değildir."),
            ("Hangi cümlede kitap adı doğru yazılmıştır?", ["küçük prens'i okudum.", "Küçük Prens'i okudum.", "Küçük prens'i okudum.", "küçük Prens'i okudum."], 1, "Kitap adının kelimeleri büyük harfle başlar."),
            ("Hangi cümlede büyük harf kullanımı yanlıştır?", ["Ege Denizi", "Sakarya Nehri", "kızılırmak Nehri", "Marmara Denizi"], 2, "Kızılırmak özel adı büyük harfle başlamalıdır."),
            ("Hangi seçenekte millet adı doğru yazılmıştır?", ["türk", "Türk", "TÜrk", "tüRK"], 1, "Millet adları büyük harfle başlar."),
            ("Hangi cümle doğrudur?", ["Dün pazartesi günüydü.", "Dün Pazartesi günüydü.", "Dün PAZARTESİ günüydü.", "dün pazartesi günüydü."], 0, "Gün adları özel bir tarih belirtmiyorsa küçük harfle başlar; cümle başındaki Dün büyük yazılır."),
            ("Hangi cümlede büyük harf yanlışı yoktur?", ["ankara Kalesi", "Ankara Kalesi", "Ankara kalesi", "ankara kalesi"], 1, "Ankara Kalesi özel ad olarak büyük yazılır."),
            ("Hangi seçenekte bayram adı doğru yazılmıştır?", ["kurban bayramı", "Kurban bayramı", "Kurban Bayramı", "kurban Bayramı"], 2, "Dinî bayram adlarının her kelimesi büyük harfle başlar."),
            ("Hangi cümlede kişi adı doğru yazılmıştır?", ["zeynep bugün geldi.", "Zeynep bugün geldi.", "zeynep Bugün geldi.", "ZEynep bugün geldi."], 1, "Kişi adları büyük harfle başlar."),
            ("Hangi cümlede büyük harf kullanımı doğrudur?", ["Atatürk 1881'de doğdu.", "atatürk 1881'de doğdu.", "Atatürk 1881'de Doğdu.", "atatürk 1881'de Doğdu."], 0, "Atatürk özel addır; cümle ortasındaki doğdu küçük yazılır."),
            ("Hangi seçenekte coğrafi ad doğru yazılmıştır?", ["karadeniz", "Karadeniz", "karaDeniz", "KARAd eniz"], 1, "Karadeniz özel coğrafi addır."),
            ("Aşağıdakilerden hangisi doğru yazılmıştır?", ["Türkçe Öğretmeni", "türkçe öğretmeni", "Türkçe öğretmeni", "TÜRKÇE öğretmeni"], 2, "Dil adı büyük, meslek adı küçük harfle yazılır."),
        ],

        "Sayıların Yazımı": [
            ("Hangisinin yazımı doğrudur?", ["8 inci", "8'inci", "8.'inci", "8 inci."], 1, "Sıra sayıları rakamla yazıldığında kesme işareti kullanılır.", GORSEL_SAYI),
            ("Hangisi doğru yazılmıştır?", ["5 inci", "beş'inci", "5'inci", "5 ci"], 2, "Rakamla yazılan sıra sayılarında kesme işareti kullanılır: 5'inci."),
            ("Hangisinde sayı yanlış yazılmıştır?", ["3'üncü", "2'nci", "1'inci", "4'cü"], 3, "4'üncü şeklinde yazılmalıdır."),
            ("Aşağıdakilerden hangisi yazıyla doğru yazılmıştır?", ["Yirmi,üç", "Yirmi üç", "Yirmiüç", "Yirmi-üç"], 1, "Yirmi üç ayrı yazılır."),
            ("Saat hangi seçenekte doğru yazılmıştır?", ["14.30'da", "14,30 da", "14:30 da", "14-30'da"], 0, "Saat bildiren sayılara gelen ekler kesme işaretiyle ayrılır."),
            ("Hangi sayı doğru yazılmıştır?", ["2'nci", "2 inci", "2.'nci", "2 ci"], 0, "İkinci, rakamla 2'nci biçiminde yazılır."),
            ("Hangisi doğru yazılmıştır?", ["10'ar", "10'şar", "10 ar", "10-ar"], 0, "Üleştirme sayıları rakamla yazıldığında ek kesme işaretiyle ayrılır: 10'ar."),
            ("Hangi seçenekte sayı yazımı yanlıştır?", ["15'inci", "20'nci", "3'üncü", "5.'inci"], 3, "Sıra sayısında noktadan sonra ek getirilmez."),
            ("Hangi cümlede sayı doğru yazılmıştır?", ["2026'da mezun olacağım.", "2026 da mezun olacağım.", "2026-da mezun olacağım.", "2026da mezun olacağım."], 0, "Rakamla yazılan tarihe gelen ek kesme işaretiyle ayrılır."),
            ("Hangisi doğru yazılmıştır?", ["üç yüz elli", "üçyüzelli", "üç yüzelli", "üçyüz elli"], 0, "Sayılar sözcüklerle yazıldığında ayrı yazılır."),
            ("Hangi seçenekte sıra sayısı doğru gösterilmiştir?", ["1.'inci", "1'inci", "1 inci", "1-inci"], 1, "Birinci, 1'inci biçiminde yazılabilir."),
            ("Hangisinde saat yazımı doğrudur?", ["Saat 09.15'te buluşalım.", "Saat 09.15 te buluşalım.", "Saat 09:15 te buluşalım.", "Saat 09,15'te buluşalım."], 0, "Saat ve dakika arasına nokta konur; ek kesme işaretiyle ayrılır."),
            ("Hangi cümlede sayıların yazımı doğrudur?", ["5'er kişi geldi.", "5-er tane aldım.", "5 er kişi geldi.", "5'şer kişi geldi."], 0, "Beşer, rakamla 5'er biçiminde yazılır."),
            ("Hangisi doğru yazılmıştır?", ["1 milyon", "1milyon", "1-milyon", "1,milyon"], 0, "Sayı ile milyon sözcüğü ayrı yazılır."),
            ("Hangi seçenekte tarih doğru yazılmıştır?", ["19 Mayıs 1919", "19mayıs1919", "19 Mayıs, 1919", "19-Mayıs-1919"], 0, "Tarih bildiren gün, ay ve yıl bu biçimde yazılabilir."),
            ("Hangi sayı yazıyla doğru yazılmıştır?", ["kırkbeş", "kırk beş", "kırk-beş", "kırk,beş"], 1, "Sayılar ayrı yazılır."),
            ("Hangisinde yazım yanlışı vardır?", ["7'nci sınıf", "8'inci sınıf", "6'ıncı sınıf", "5'inci sınıf"], 2, "Altıncı, 6'ncı biçiminde yazılır."),
            ("Hangi seçenekte yüzde ifadesi doğru yazılmıştır?", ["%25", "% 25", "25%", "yüzde%25"], 0, "Yüzde işareti sayının önüne bitişik yazılır."),
            ("Hangisi doğru yazılmıştır?", ["3 kat", "3kat", "3-kat", "3,kat"], 0, "Sayı ile ölçü veya miktar bildiren sözcükler ayrı yazılır."),
            ("Hangi cümlede sayı yazımı doğrudur?", ["Sınav 12.00'de başlayacak.", "Sınav 12,00'de başlayacak.", "Sınav 12:00 de başlayacak.", "Sınav 12.00 de başlayacak."], 0, "Saat yazımında nokta kullanılır ve ek kesmeyle ayrılır."),
        ],

        "Kısaltmaların Yazımı": [
            ("Hangisinin yazımı doğrudur?", ["T.D.K.", "TDK", "T-D-K", "T d k"], 1, "Kurum ve kuruluş kısaltmaları genellikle noktasız yazılır."),
            ("Hangisi doğrudur?", ["TBMM'ye", "TBMM ye", "T.B.M.M.'ye", "Tbmm'ye"], 0, "Büyük harfli kısaltmalara gelen ekler kesme işaretiyle ayrılır."),
            ("Hangisinin kısaltması yanlıştır?", ["Türk Dil Kurumu - TDK", "Türkiye Büyük Millet Meclisi - TBMM", "Millî Eğitim Bakanlığı - MEB", "Amerika Birleşik Devletleri - ABB"], 3, "Amerika Birleşik Devletleri'nin kısaltması ABD'dir."),
            ("Hangi kısaltmaya gelen ek doğru yazılmıştır?", ["TDK nin", "TDK'nin", "T.D.K'nin", "TDK-nin"], 1, "K harfi 'ke' diye okunduğu için ek ince ünlüyle gelir ve kesme işaretiyle ayrılır: TDK'nin."),
            ("Hangisi ölçü biriminin doğru kısaltmasıdır?", ["kg.", "kg", "Kğ", "k.g."], 1, "Kilogramın kısaltması kg şeklindedir ve nokta kullanılmaz."),
            ("Hangisinin kısaltması doğru yazılmıştır?", ["Dr", "Dr.", "D.R.", "d.r"], 1, "Doktor unvanının kısaltması Dr. biçimindedir."),
            ("Hangi kısaltma noktasız yazılır?", ["Cad.", "Sok.", "Prof.", "TBMM"], 3, "Büyük harflerden oluşan kurum kısaltmaları genellikle noktasızdır."),
            ("Hangi kullanım doğrudur?", ["ABD'ye", "ABD ye", "A.B.D.'ye", "AbD'ye"], 0, "ABD kısaltmasına gelen ek kesme işaretiyle ayrılır."),
            ("Hangisi doğru yazılmıştır?", ["cm", "Cm.", "c.m.", "CM."], 0, "Santimetrenin kısaltması cm şeklindedir."),
            ("Hangi seçenekte kısaltma yanlıştır?", ["T.C.", "TDK", "TBMM", "T.D.K."], 3, "TDK genellikle noktasız yazılır."),
            ("'Prof. Dr. Ahmet Yılmaz' ifadesinde kısaltmalar neyi belirtir?", ["Kurum adını", "Unvanları", "Ölçüleri", "Ülkeleri"], 1, "Prof. ve Dr. unvan kısaltmalarıdır."),
            ("Hangi kullanım doğrudur?", ["MEB'de", "MEB de", "M.E.B.'de", "meb'de"], 0, "MEB kısaltmasına gelen ek kesme işaretiyle ayrılır."),
            ("Hangisi uzunluk ölçüsünün kısaltmasıdır?", ["km", "Km.", "k.m.", "KM."], 0, "Kilometrenin kısaltması km'dir."),
            ("Hangi cümlede kısaltma doğru kullanılmıştır?", ["TDK'ye başvurdum.", "TDK ye başvurdum.", "T.D.K'ye başvurdum.", "Tdk'ye başvurdum."], 0, "Kısaltmaya gelen ek kesme işaretiyle ayrılır."),
            ("Hangi kısaltma bir kurum adını karşılar?", ["cm", "kg", "TBMM", "km"], 2, "TBMM, Türkiye Büyük Millet Meclisi'nin kısaltmasıdır."),
            ("Hangi kısaltmanın sonunda nokta bulunur?", ["TDK", "TBMM", "Prof.", "MEB"], 2, "Profesör unvanının kısaltması Prof. şeklindedir."),
            ("Hangi kullanım yanlıştır?", ["ABD'den", "TDK'nin", "TBMM'nin", "MEB nin"], 3, "Kısaltmaya gelen ek kesme işaretiyle ayrılır: MEB'nin."),
            ("Hangisi doğru yazılmıştır?", ["Litre - lt", "Litre - L", "Litre - ltr.", "Litre - Lt."], 1, "Litre için L veya l simgesi kullanılır."),
            ("Hangi kısaltma ülke adını belirtir?", ["TDK", "TBMM", "ABD", "MEB"], 2, "ABD, Amerika Birleşik Devletleri'nin kısaltmasıdır."),
            ("Aşağıdakilerden hangisi doğru yazılmıştır?", ["T.C. vatandaşı", "T.C vatandaşı", "T.C.. vatandaşı", "Tc vatandaşı"], 0, "Türkiye Cumhuriyeti kısaltması T.C. şeklindedir."),
        ],

        "Sık Karıştırılan Sözcükler": [
            ("Hangisinin yazımı doğrudur?", ["Yanlız", "Yalnız", "Herkez", "Kirbit"], 1, "Doğru yazım yalnız şeklindedir."),
            ("Hangisi doğru yazılmıştır?", ["Şöför", "Eşortman", "Orijinal", "Traş"], 2, "Doğru yazım orijinal şeklindedir."),
            ("Hangi sözcük yanlış yazılmıştır?", ["Yanlış", "Eşofman", "Herkes", "Yanlız"], 3, "Yalnız sözcüğü y-a-l-n-ı-z şeklinde yazılır."),
            ("Hangisinin yazımı doğrudur?", ["Kirpik", "Kiprik", "Kirbik", "Kirpek"], 0, "Doğru yazım kirpik şeklindedir."),
            ("Hangi sözcük doğru yazılmıştır?", ["Laboratuvar", "Labaratuvar", "Laboratuar", "Labaratuar"], 0, "Doğru yazım laboratuvar şeklindedir."),
            ("Hangisinin yazımı yanlıştır?", ["Egzoz", "Egsoz", "Orijinal", "Şemsiye"], 1, "Doğru yazım egzoz şeklindedir."),
            ("Hangi sözcük doğru yazılmıştır?", ["Şoför", "Şöför", "Şofor", "Şöfor"], 0, "Doğru yazım şoför şeklindedir."),
            ("Hangisi doğru yazılmıştır?", ["Tıraş", "Traş", "Tıraşş", "Tiraş"], 0, "Doğru yazım tıraş şeklindedir."),
            ("Hangi sözcük yanlış yazılmıştır?", ["Mütevazı", "Sürpriz", "Kirbit", "Şemsiye"], 2, "Doğru yazım kibrit şeklindedir."),
            ("Hangisi doğru yazılmıştır?", ["Herkez", "Herkes", "Herkesler", "Herkezler"], 1, "Doğru yazım herkes şeklindedir."),
            ("Hangi sözcüğün yazımı doğrudur?", ["İddaa", "İddia", "İdia", "İddea"], 1, "Doğru yazım iddia şeklindedir."),
            ("Hangisinin yazımı yanlıştır?", ["Şemsiye", "Makine", "Meyva", "Kılavuz"], 2, "Doğru yazım meyve şeklindedir."),
            ("Hangi sözcük doğru yazılmıştır?", ["Kılavuz", "Klavuz", "Kılavız", "Klavız"], 0, "Doğru yazım kılavuz şeklindedir."),
            ("Hangisinin yazımı doğrudur?", ["Süpriz", "Sürpriz", "Sürpiz", "Sürbriz"], 1, "Doğru yazım sürpriz şeklindedir."),
            ("Hangi sözcük yanlış yazılmıştır?", ["Makine", "Eşofman", "Meyve", "Müsade"], 3, "Doğru yazım müsaade şeklindedir."),
            ("Hangisi doğru yazılmıştır?", ["Şarz", "Şarj", "Şarş", "Şarç"], 1, "Doğru yazım şarj şeklindedir."),
            ("Hangi sözcük doğru yazılmıştır?", ["Antreman", "Antrenman", "Antıreman", "Antraman"], 1, "Doğru yazım antrenman şeklindedir."),
            ("Hangisinin yazımı yanlıştır?", ["İnisiyatif", "Orijinal", "Eşofman", "İnsiyatif"], 3, "Doğru yazım inisiyatif şeklindedir."),
            ("Hangi sözcük doğru yazılmıştır?", ["Poğaça", "Poğaçağ", "Poğaçha", "Poğaca"], 0, "Doğru yazım poğaça şeklindedir."),
            ("Hangi seçenekte tüm sözcükler doğru yazılmıştır?", ["Yalnız - herkes - şoför", "Yanlız - herkez - şöför", "Yalnız - herkez - şoför", "Yanlış - herkes - şöför"], 0, "Yalnız, herkes ve şoför doğru yazımlardır."),
        ],

    },
}
# ---------------- GİRİŞ VE KAYIT ----------------

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero">
        <h1>🎓 LGS <span class="gold">AKADEMİ</span></h1>
        <p>BY MERT</p>
        <p>Başarıya giden yol burada başlar. Kendine inan, hedefine ulaş!</p>
    </div>
    """, unsafe_allow_html=True)

    giris_tab, kayit_tab = st.tabs(["🔐 Giriş Yap", "📝 Hesap Oluştur"])

    with giris_tab:
        st.subheader("Hesabına giriş yap")

        with st.form("giris_formu"):
            email = st.text_input("E-posta adresin")
            sifre = st.text_input("Şifren", type="password")
            giris_buton = st.form_submit_button("Giriş Yap", use_container_width=True)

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
            sifre_tekrar = st.text_input("Şifreni tekrar yaz", type="password")
            kayit_buton = st.form_submit_button("Hesap Oluştur", use_container_width=True)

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
                            "data": {"username": username.strip()}
                        }
                    })

                    if cevap.session:
                        giris_yap(cevap.session)
                    else:
                        st.success(
                            "Hesabın oluşturuldu! E-postana gelen doğrulama bağlantısına tıkla. "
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

        st.markdown("""
        <div class="hero">
            <h1>🎓 LGS <span class="gold">AKADEMİ</span></h1>
            <p>Kendine inan, çalış ve hedefine ulaş!</p>
        </div>
        """, unsafe_allow_html=True)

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

            st.markdown('<div class="section-title">⚡ Hızlı Başlangıç</div>', unsafe_allow_html=True)

            q1, q2, q3, q4 = st.columns(4)

            with q1:
                st.markdown("""
                <div class="quick-card">
                    <div class="quick-icon">📚</div>
                    <h3>Dersleri Gör</h3>
                    <p>Tüm derslere göz at.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button("Derslere Git", key="hizli_ders", use_container_width=True,
                          on_click=sayfaya_git, args=("📚 Dersler",))

            with q2:
                st.markdown("""
                <div class="quick-card" style="background:linear-gradient(120deg,#7041D8,#4924A8)">
                    <div class="quick-icon">✏️</div>
                    <h3>Hemen Soru Çöz</h3>
                    <p>Bilgini test et.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button("Soru Çöz", key="hizli_soru", use_container_width=True,
                          on_click=sayfaya_git, args=("✏️ Soru Çöz",))

            with q3:
                st.markdown("""
                <div class="quick-card" style="background:linear-gradient(120deg,#0AAE91,#087D70)">
                    <div class="quick-icon">📊</div>
                    <h3>İstatistikler</h3>
                    <p>Gelişimini takip et.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button("İstatistiklere Git", key="hizli_istatistik", use_container_width=True,
                          on_click=sayfaya_git, args=("📊 İstatistikler",))

            with q4:
                st.markdown("""
                <div class="quick-card" style="background:linear-gradient(120deg,#F0A21A,#D8750C)">
                    <div class="quick-icon">👤</div>
                    <h3>Profilim</h3>
                    <p>Hesabını görüntüle.</p>
                </div>
                """, unsafe_allow_html=True)
                st.button("Profilime Git", key="hizli_profil", use_container_width=True,
                          on_click=sayfaya_git, args=("👤 Profilim",))

            st.markdown("<br>", unsafe_allow_html=True)

            ilerleme = min(cozulen / toplam_soru, 1.0) if toplam_soru else 0.0

            st.markdown("""
            <div class="message-card">
                <h3>💡 Günün Mesajı</h3>
                <p><i>“Başarı bir günde gelmez. Her gün attığın küçük adımlar seni hedefine yaklaştırır.”</i></p>
                <p><b>Hayallerine bir adım daha yakınsın!</b> 🚀</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="section-title">🎯 Soru Bankası İlerlemen</div>', unsafe_allow_html=True)
            st.progress(ilerleme)
            st.write(f"Soru bankasındaki {toplam_soru} sorudan {min(cozulen, toplam_soru)} tanesini çözdün.")

            st.markdown("""
            <div class="reminder-card">
                <h3>⭐ Unutma!</h3>
                <p>LGS'de başarılı olmak için düzenli çalışmak en önemli adımdır.</p>
                <h3 style="color:#1555B5!important;">Sen başarabilirsin! 💙</h3>
            </div>
            """, unsafe_allow_html=True)

        # ---------------- DERSLER ----------------

        elif secilen_sayfa == "📚 Dersler":

            sayfa_basligi("📚 LGS Dersleri", "Çalışmak istediğin dersi seç ve hedeflerine yaklaş.")

            for i in range(0, len(dersler), 2):
                cols = st.columns(2)

                for j, col in enumerate(cols):
                    index = i + j
                    if index >= len(dersler):
                        continue

                    ders = dersler[index]
                    ikon = ders_ikonlari[ders]
                    n_soru = ders_soru_sayisi(ders)
                    n_konu = len(SORULAR.get(ders, {}))

                    if n_soru:
                        aciklama = f"{n_konu} konu • {n_soru} soru"
                    else:
                        aciklama = "Bu dersin içerikleri yakında eklenecek."

                    with col:
                        st.markdown(f"""
                        <div class="course-card">
                            <div class="course-icon">{ikon}</div>
                            <h3>{ders}</h3>
                            <p>{aciklama}</p>
                            <div class="gold-line"></div>
                        </div>
                        """, unsafe_allow_html=True)

                        if n_soru:
                            st.button(f"{ders} Sorularına Git", key=f"ders_{index}",
                                      use_container_width=True, on_click=derse_git,
                                      args=(ders,))
                        else:
                            st.button("Yakında Eklenecek", key=f"ders_{index}",
                                      disabled=True, use_container_width=True)

        # ---------------- SORU ÇÖZ ----------------

        elif secilen_sayfa == "✏️ Soru Çöz":

            sayfa_basligi("✏️ Soru Çöz", "Bilgini test et, doğru cevaplarla puan kazan!")

            ders = st.selectbox("Ders seç:", dersler, key="soru_ders")
            konular = list(SORULAR.get(ders, {}).keys())

            if not konular:
                st.info("Bu dersin soruları çok yakında eklenecek.")

            else:
                st.markdown(f"### {ders_ikonlari[ders]} {ders}")

                konu = st.selectbox(
                    "Konu seç:",
                    konular,
                    key=f"soru_konu_{ders}"
                )

                secim = (ders, konu)
                if secim != st.session_state.soru_konu_secimi:
                    st.session_state.soru_konu_secimi = secim
                    st.session_state.soru_index = 0
                    st.rerun()

                sorular = SORULAR[ders][konu]
                soru_index = st.session_state.soru_index

                if soru_index >= len(sorular):
                    soru_index = 0
                    st.session_state.soru_index = 0

                st.caption(f"Bu konuda {len(sorular)} soru bulunuyor.")

                soru_goster(ders, konu, soru_index)

                st.caption(
                    "Not: Önceki sorularına döndüğünde cevapların korunur. "
                    "Aynı sorudan ikinci kez puan kazanamazsın."
                )

                if soru_index == len(sorular) - 1:
                    st.success("🎉 Bu konunun son sorusundasın!")

        # ---------------- İSTATİSTİKLER ----------------

        elif secilen_sayfa == "📊 İstatistikler":

            sayfa_basligi("📊 İstatistiklerim", "Çalışma durumunu ve gelişimini takip et.")

            col1, col2 = st.columns(2)
            col1.metric("🏆 Toplam Puan", puan)
            col2.metric("📝 Çözülen Soru", cozulen)

            st.markdown("### 📈 Soru İlerlemem")

            ilerleme = min(cozulen / toplam_soru, 1.0) if toplam_soru else 0.0
            st.progress(ilerleme)

            st.write(f"Soru bankasında toplam {toplam_soru} soru bulunuyor.")
            st.write(f"Profilinde kayıtlı çözülen soru sayısı: {cozulen}")

            st.caption(
                "Bu gösterge toplam çözülen soru sayısını esas alır; "
                "doğru cevap yüzdesi değildir."
            )

        # ---------------- PROFİL ----------------

        elif secilen_sayfa == "👤 Profilim":

            sayfa_basligi("👤 Öğrenci Profilim", "Hesap bilgilerini ve başarı durumunu görüntüle.")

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
