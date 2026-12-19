
import streamlit as st
import html
from supabase import create_client
from datetime import datetime

# =========================================================
# SAYFA AYARLARI
# =========================================================

st.set_page_config(
    page_title="LGS Akademi by Mert",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# TASARIM
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F7FC;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #102B50, #1765B5);
    padding: 32px;
    border-radius: 22px;
    color: white;
    margin-bottom: 24px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
}

.hero p {
    color: #D6E7FF;
    font-size: 15px;
}

.stat-card {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #E5ECF5;
    min-height: 115px;
}

.stat-label {
    color: #718096;
    font-size: 13px;
}

.stat-value {
    color: #102B50;
    font-size: 27px;
    font-weight: 800;
    margin-top: 7px;
}

.quote-card {
    background: #102B50;
    color: white;
    padding: 25px;
    border-radius: 18px;
    margin: 20px 0;
}

.quote-card h3 {
    color: white;
    font-size: 21px;
}

.quote-card p {
    color: #BCD4F2;
}

.section-title {
    color: #102B50;
    font-weight: 800;
    font-size: 23px;
    margin-top: 25px;
}

.question-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #E5ECF5;
    margin: 15px 0;
}

div.stButton > button {
    border-radius: 11px;
    font-weight: 700;
    min-height: 44px;
}

.stProgress > div > div > div > div {
    background-color: #1765B5;
}

[data-testid="stMetric"] {
    background: white;
    padding: 16px;
    border-radius: 15px;
    border: 1px solid #E5ECF5;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# SUPABASE BAĞLANTISI
# =========================================================

@st.cache_resource
def get_supabase():
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)

try:
    supabase = get_supabase()
except Exception:
    st.error(
        "Supabase bağlantısı kurulamadı. "
        "Streamlit Secrets ayarlarını kontrol et."
    )
    st.stop()

# =========================================================
# SORU BANKASI
# İlk sürümde örnek sorular bulunur.
# Doğrulanmış 160 soruluk banka sonraki aşamada eklenecek.
# =========================================================

def soru(metin, secenekler, cevap, aciklama,
         tur="Klasik", gorsel=None):
    return {
        "metin": metin,
        "secenekler": secenekler,
        "cevap": cevap,
        "aciklama": aciklama,
        "tur": tur,
        "gorsel": gorsel
    }


soru_bankasi = {
    "De / Da'nın Yazımı": [
        soru(
            "Aşağıdaki cümlelerin hangisinde bağlaç olan 'de' doğru yazılmıştır?",
            ["Bende yarın geleceğim.", "Ben de yarın geleceğim.",
             "Ben'de yarın geleceğim.", "Ben deki yarın geleceğim."],
            "Ben de yarın geleceğim.",
            "Bağlaç olan de ayrı yazılır ve cümleden çıkarıldığında anlam bozulmaz."
        ),
        soru(
            "Hangi cümlede bulunma hâl eki olan -de doğru kullanılmıştır?",
            ["Ev de kimse yok.", "Kitap ta masada.",
             "Defter çantada duruyor.", "Okul da ders var."],
            "Defter çantada duruyor.",
            "Bulunma hâl eki olan -da/-de kelimeye bitişik yazılır."
        ),
        soru(
            "I. Ben de geliyorum. II. Evde oturuyorum. "
            "III. Sen de mi geldin? ifadelerinden hangileri doğrudur?",
            ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
            "I, II ve III",
            "Bağlaç olan de ayrı, bulunma hâl eki olan -de bitişik yazılır.",
            "Numaralandırılmış ifadeler"
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde de'nin yazımı yanlıştır?",
            ["Sen de haklısın.", "Bahçede oynuyoruz.",
             "Kitap da çok güzelmiş.", "Evde kimse kalmadı."],
            "Kitap da çok güzelmiş.",
            "Burada kitapta anlamı amaçlanıyorsa ek bitişik yazılmalıdır. "
            "Bağlaç anlamı amaçlanıyorsa cümlenin bağlamı bunu belirlemelidir."
        ),
    ],

    "Ki'nin Yazımı": [
        soru(
            "Aşağıdaki cümlelerin hangisinde bağlaç olan ki doğru yazılmıştır?",
            ["Biliyorumki başaracaksın.", "Duydum ki sınav ertelenmiş.",
             "Evdeki kitap benim.", "Yarınki maç iptal."],
            "Duydum ki sınav ertelenmiş.",
            "Bağlaç olan ki ayrı yazılır."
        ),
        soru(
            "Aşağıdakilerden hangisinde -ki eki doğru yazılmıştır?",
            ["Dün ki maç", "Yarın ki sınav", "Evdeki çanta", "Bugün ki ders"],
            "Evdeki çanta",
            "İlgi zamiri ve sıfat yapan -ki eki kendisinden önceki kelimeye bitişik yazılır."
        ),
        soru(
            "I. Evdeki kitap II. Biliyorum ki III. Dünkü maç "
            "ifadelerinden hangilerinde yazım doğrudur?",
            ["Yalnız II", "I ve II", "II ve III", "I, II ve III"],
            "I, II ve III",
            "Evdeki ve dünkü bitişik, bağlaç olan ki ayrı yazılır.",
            "Numaralandırılmış ifadeler"
        ),
        soru(
            "Aşağıdaki cümlelerden hangisinde 'ki' yanlış yazılmıştır?",
            ["Öyle güzel ki anlatamam.", "Bahçedeki ağaç büyümüş.",
             "Dünkü ödevimi bitirdim.", "Anladımki konu zormuş."],
            "Anladımki konu zormuş.",
            "Bağlaç olan ki ayrı yazılmalıdır: Anladım ki."
        ),
    ],

    "Mi Soru Ekinin Yazımı": [
        soru(
            "Aşağıdaki cümlelerin hangisinde soru eki doğru yazılmıştır?",
            ["Geldinmi?", "Beni duydun mu?", "Gidiyormusun?",
             "Güzelmi?"],
            "Beni duydun mu?",
            "Soru eki mı/mi/mu/mü ayrı yazılır."
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde soru eki yanlış yazılmıştır?",
            ["Sen de gelecek misin?", "Beni gördün mü?",
             "Hazırmısın?", "Okula gidiyor mu?"],
            "Hazırmısın?",
            "Doğru yazım 'Hazır mısın?' şeklindedir."
        ),
        soru(
            "I. Güzel mi? II. Geldi mi? III. Biliyor musun? "
            "ifadelerinden hangileri doğru yazılmıştır?",
            ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
            "I, II ve III",
            "Soru eki ayrı yazılır; kendisinden sonra gelen ekler ona bitişir.",
            "Numaralandırılmış ifadeler"
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde soru eki doğru kullanılmıştır?",
            ["Bakar mısın?", "Bakar mısınn?", "Bakarmısın?",
             "Bakar mı sın?"],
            "Bakar mısın?",
            "Soru eki ayrı yazılır; kişi eki soru ekine bitişir."
        ),
    ],

    "Birleşik Kelimeler": [
        soru(
            "Aşağıdaki kelimelerden hangisi bitişik yazılır?",
            ["Her şey", "Birçok", "Hiç bir", "Ön söz"],
            "Birçok",
            "Birçok kelimesi bitişik yazılır."
        ),
        soru(
            "Aşağıdaki kelimelerden hangisinin yazımı doğrudur?",
            ["Herkez", "Yanlız", "Hanımeli", "Bir kaç"],
            "Hanımeli",
            "Hanımeli birleşik kelimesi bitişik yazılır."
        ),
        soru(
            "Aşağıdakilerden hangisi ayrı yazılır?",
            ["Kahvaltı", "Bilgisayar", "Ön söz", "Hanımeli"],
            "Ön söz",
            "Ön söz kelimesi ayrı yazılır."
        ),
        soru(
            "Hangi seçenekte bütün kelimeler doğru yazılmıştır?",
            ["Birçok - herhangi", "Herkez - bir şey",
             "Hiçbir - yanlız", "Bir kaç - pekçok"],
            "Birçok - herhangi",
            "Birçok ve herhangi bitişik yazılır."
        ),
    ],

    "Büyük Harflerin Kullanımı": [
        soru(
            "Aşağıdaki cümlelerin hangisinde büyük harf kullanımı doğrudur?",
            ["ankara'ya yarın gideceğiz.", "Türkiye'nin başkenti Ankara'dır.",
             "türkçe dersini seviyorum.", "pazartesi günü geleceğim."],
            "Türkiye'nin başkenti Ankara'dır.",
            "Özel adlar ve cümle başları büyük harfle başlar."
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde yazım yanlışı vardır?",
            ["Mustafa Kemal Atatürk'ü seviyoruz.",
             "Van Gölü çok büyüktür.", "Türkçe öğreniyorum.",
             "yarın İzmir'e gideceğim."],
            "yarın İzmir'e gideceğim.",
            "Cümleler büyük harfle başlar."
        ),
        soru(
            "I. Türk Dil Kurumu II. Karadeniz III. Türk milleti "
            "ifadelerinden hangilerinde büyük harf kullanımı doğrudur?",
            ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
            "I, II ve III",
            "Kurum adları, coğrafi özel adlar ve millet adları büyük harfle başlar.",
            "Numaralandırılmış ifadeler"
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde bayram adı doğru yazılmıştır?",
            ["ramazan bayramı", "Ramazan Bayramı",
             "Ramazan bayramı", "ramazan Bayramı"],
            "Ramazan Bayramı",
            "Özel gün ve bayram adlarının her kelimesi büyük harfle başlar."
        ),
    ],

    "Sayıların Yazımı": [
        soru(
            "Aşağıdakilerden hangisinin yazımı doğrudur?",
            ["5 inci", "beşinci", "8.'inci", "3 cü"],
            "beşinci",
            "Sıra sayıları yazıyla veya rakamla gösterilebilir. "
            "Beşinci yazımı doğrudur."
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde sayı doğru yazılmıştır?",
            ["Saat 14.30'da buluşalım.", "Saat 14,30'da buluşalım.",
             "Saat 14:30'da buluşalım.", "Saat 14-30'da buluşalım."],
            "Saat 14.30'da buluşalım.",
            "Saat ve dakika arasına nokta konur."
        ),
        soru(
            "Aşağıdakilerden hangisinde sıra sayısı doğru yazılmıştır?",
            ["2'inci", "2'nci", "2. inci", "2'inci."],
            "2'nci",
            "Rakamla yazılan sıra sayılarında ek kesme işaretiyle ayrılır."
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde sayıların yazımı yanlıştır?",
            ["Üç gün sonra geleceğim.", "Saat 09.15'te başladı.",
             "5'inci sınıfa gidiyor.", "Yüzelli kişi katıldı."],
            "Yüzelli kişi katıldı.",
            "Yüz elli ayrı yazılır."
        ),
    ],

    "Kısaltmaların Yazımı": [
        soru(
            "Aşağıdaki kısaltmalardan hangisi doğru yazılmıştır?",
            ["T.D.K.", "TDK", "T-D-K", "T/D/K"],
            "TDK",
            "Kurum adlarının kısaltmaları genellikle büyük harflerle ve noktasız yazılır."
        ),
        soru(
            "Aşağıdakilerden hangisinin yazımı doğrudur?",
            ["TBMM'ye", "TBMM ye", "T.B.M.M.'ye", "TBMMye"],
            "TBMM'ye",
            "Büyük harflerle yapılan kısaltmalara gelen ekler kesme işaretiyle ayrılır."
        ),
        soru(
            "Aşağıdakilerden hangisinde kısaltmaya gelen ek doğru yazılmıştır?",
            ["TRT'nin", "TRT nin", "T.R.T'nin", "TRTnin"],
            "TRT'nin",
            "Kurum ve kuruluş kısaltmalarına gelen ekler kesme işaretiyle ayrılır."
        ),
        soru(
            "Hangi kısaltma noktasız yazılır?",
            ["Dr.", "Prof.", "Av.", "TBMM"],
            "TBMM",
            "Kurum adlarının büyük harfli kısaltmaları noktasız yazılır."
        ),
    ],

    "Sık Karıştırılan Sözcükler": [
        soru(
            "Aşağıdaki kelimelerden hangisi doğru yazılmıştır?",
            ["Yanlız", "Yalnız", "Yanlızz", "Yalnış"],
            "Yalnız",
            "Doğru yazım 'yalnız' şeklindedir."
        ),
        soru(
            "Aşağıdakilerden hangisinin yazımı doğrudur?",
            ["Şöför", "Eşortman", "Orijinal", "Tıraşş"],
            "Orijinal",
            "Orijinal kelimesinin doğru yazımı bu şekildedir."
        ),
        soru(
            "Aşağıdaki cümlelerin hangisinde kelime doğru kullanılmıştır?",
            ["Bu olay beni etkiledi.", "Bu olayı fark ettimki.",
             "Yanlız kalmayı seviyorum.", "Herkez buradaydı."],
            "Bu olay beni etkiledi.",
            "Etkilemek kelimesi doğru yazılmıştır."
        ),
        soru(
            "Aşağıdakilerden hangisi doğru yazılmıştır?",
            ["Şoför", "Şöför", "Şöför", "Şofer"],
            "Şoför",
            "Kelimenin doğru yazımı şofördür."
        ),
    ],
}

# =========================================================
# SORU BANKASI KONTROLÜ
# =========================================================

for konu, sorular in soru_bankasi.items():
    for s in sorular:
        assert len(s["secenekler"]) == 4
        assert s["cevap"] in s["secenekler"]
        assert s["metin"] and s["aciklama"]

# =========================================================
# OTURUM
# =========================================================

varsayilanlar = {
    "access_token": None,
    "refresh_token": None,
    "user_id": None,
    "sayfa": "Ana Sayfa",
    "konu": None,
    "soru_index": 0,
    "cevaplar": {},
    "sonuclar": {},
    "mesajlar": {},
}

for key, value in varsayilanlar.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =========================================================
# OTURUM YENİLEME
# =========================================================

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

# =========================================================
# YARDIMCI FONKSİYONLAR
# =========================================================

def oturum_kaydet(session):
    st.session_state.access_token = session.access_token
    st.session_state.refresh_token = session.refresh_token
    st.session_state.user_id = session.user.id


def cikis_yap():
    try:
        supabase.auth.sign_out()
    except Exception:
        pass

    for key, value in varsayilanlar.items():
        st.session_state[key] = value

    st.rerun()


def profil_getir():
    if not st.session_state.user_id:
        return {}

    try:
        sonuc = (
            supabase.table("profiles")
            .select("*")
            .eq("id", st.session_state.user_id)
            .single()
            .execute()
        )
        return sonuc.data or {}
    except Exception:
        return {}


def sayfaya_git(sayfa):
    st.session_state.sayfa = sayfa
    st.rerun()


def giris_yap(email, sifre):
    try:
        sonuc = supabase.auth.sign_in_with_password({
            "email": email,
            "password": sifre
        })

        if sonuc.session:
            oturum_kaydet(sonuc.session)
            st.rerun()
        else:
            st.error("Giriş oturumu oluşturulamadı.")

    except Exception:
        st.error("Giriş başarısız. E-posta ve şifreni kontrol et.")


def kayit_ol(kullanici, email, sifre):
    try:
        sonuc = supabase.auth.sign_up({
            "email": email,
            "password": sifre,
            "options": {
                "data": {
                    "username": kullanici
                }
            }
        })

        if sonuc.session:
            oturum_kaydet(sonuc.session)
            st.success("Hesabın oluşturuldu!")
            st.rerun()
        else:
            st.success(
                "Kayıt başarılı! E-posta adresine gelen doğrulama "
                "bağlantısına tıkla."
            )

    except Exception:
        st.error("Kayıt başarısız. Bilgilerini kontrol et.")


# =========================================================
# GİRİŞ EKRANI
# =========================================================

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero">
        <h1>🎓 LGS Akademi</h1>
        <p>Hedefine doğru emin adımlarla ilerle.</p>
        <p>Bilgi, emek ve başarı burada buluşuyor.</p>
    </div>
    """, unsafe_allow_html=True)

    giris_tab, kayit_tab = st.tabs(["Giriş Yap", "Hesap Oluştur"])

    with giris_tab:
        st.subheader("Tekrar hoş geldin!")
        email = st.text_input("E-posta", key="giris_email")
        sifre = st.text_input(
            "Şifre",
            type="password",
            key="giris_sifre"
        )

        if st.button("Giriş Yap", use_container_width=True):
            if email and sifre:
                giris_yap(email, sifre)
            else:
                st.warning("E-posta ve şifreni gir.")

    with kayit_tab:
        st.subheader("Yeni hesap oluştur")
        kullanici = st.text_input("Kullanıcı adı", key="kayit_kullanici")
        email2 = st.text_input("E-posta adresi", key="kayit_email")
        sifre2 = st.text_input(
            "Şifre",
            type="password",
            key="kayit_sifre"
        )

        if st.button("Hesap Oluştur", use_container_width=True):
            if not kullanici or not email2 or not sifre2:
                st.warning("Tüm alanları doldur.")
            elif len(sifre2) < 6:
                st.warning("Şifre en az 6 karakter olmalı.")
            else:
                kayit_ol(kullanici, email2, sifre2)

    st.stop()

# =========================================================
# PROFİL
# =========================================================

profil = profil_getir()

kullanici_adi = html.escape(
    str(profil.get("username") or "Öğrenci")
)

puan = int(profil.get("points") or 0)
cozulen = int(profil.get("solved_count") or 0)

# =========================================================
# GEÇMİŞ SORU KAYITLARI
# =========================================================

@st.cache_data(ttl=20)
def kayitlari_getir(user_id):
    try:
        sonuc = (
            supabase.table("question_attempts")
            .select("question_id,is_correct")
            .eq("user_id", user_id)
            .execute()
        )
        return sonuc.data or []
    except Exception:
        return []


kayitlar = kayitlari_getir(st.session_state.user_id)

dogru_sayisi = sum(
    1 for x in kayitlar if x.get("is_correct") is True
)

yanlis_sayisi = sum(
    1 for x in kayitlar if x.get("is_correct") is False
)

toplam_kayit = len(kayitlar)

basari = (
    round(dogru_sayisi / toplam_kayit * 100)
    if toplam_kayit else 0
)

# =========================================================
# ÜST MENÜ
# =========================================================

st.markdown(f"""
<div class="hero">
    <h1>Merhaba, {kullanici_adi}! 👋</h1>
    <p>LGS yolculuğunda bugün de bir adım ileri.</p>
</div>
""", unsafe_allow_html=True)

sayfalar = [
    "Ana Sayfa",
    "Dersler",
    "Soru Çöz",
    "İstatistikler",
    "Yanlışlarım",
    "Profil"
]

secili_sayfa = st.radio(
    "Menü",
    sayfalar,
    horizontal=True,
    key="ana_menu"
)

st.session_state.sayfa = secili_sayfa

# =========================================================
# ANA SAYFA
# =========================================================

if secili_sayfa == "Ana Sayfa":

    st.markdown("""
    <div class="quote-card">
        <h3>🇹🇷 Günün Atatürk Sözü</h3>
        <h3>“Hayatta en hakiki mürşit ilimdir.”</h3>
        <p>— Mustafa Kemal Atatürk</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Genel Durumun</div>',
                unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Toplam Puan</div>'
            f'<div class="stat-value">{puan}</div></div>',
            unsafe_allow_html=True
        )

    with b:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Çözülen Soru</div>'
            f'<div class="stat-value">{cozulen}</div></div>',
            unsafe_allow_html=True
        )

    with c:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Başarı</div>'
            f'<div class="stat-value">%{basari}</div></div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-title">Hızlı Başlangıç</div>',
                unsafe_allow_html=True)

    if st.button("📚 Dersleri Gör", use_container_width=True):
        sayfaya_git("Dersler")

    if st.button("✏️ Soru Çözmeye Başla", use_container_width=True):
        sayfaya_git("Soru Çöz")

    st.info(
        "Düzenli soru çöz, yanlışlarını incele ve gelişimini takip et."
    )

# =========================================================
# DERSLER
# =========================================================

elif secili_sayfa == "Dersler":

    st.title("📚 Dersler")

    dersler = [
        "Türkçe",
        "Matematik",
        "Fen Bilimleri",
        "T.C. İnkılap Tarihi",
        "Din Kültürü",
        "İngilizce"
    ]

    for ders in dersler:
        with st.container(border=True):
            st.subheader(ders)

            if ders == "Türkçe":
                st.write("Yazım kuralları ve dil bilgisi soru bankası.")

                if st.button(
                    "Türkçe Konularını Aç",
                    key="ders_turkce"
                ):
                    sayfaya_git("Soru Çöz")
            else:
                st.caption("Bu dersin soru bankası hazırlanıyor.")

# =========================================================
# SORU ÇÖZME
# =========================================================

elif secili_sayfa == "Soru Çöz":

    st.title("✏️ Soru Çöz")

    konular = list(soru_bankasi.keys())

    if not st.session_state.konu:
        st.session_state.konu = konular[0]

    secilen_konu = st.selectbox(
        "Konu seç",
        konular,
        index=konular.index(st.session_state.konu)
    )

    if secilen_konu != st.session_state.konu:
        st.session_state.konu = secilen_konu
        st.session_state.soru_index = 0
        st.rerun()

    sorular = soru_bankasi[secilen_konu]
    toplam = len(sorular)

    if st.session_state.soru_index >= toplam:
        st.session_state.soru_index = toplam - 1

    no = st.session_state.soru_index
    secilen_soru = sorular[no]

    soru_id = f"lgs_v2_{secilen_konu}_{no + 1}"

    st.progress((no + 1) / toplam)

    st.caption(f"Soru {no + 1} / {toplam}  •  {secilen_soru['tur']}")

    st.markdown('<div class="question-card">',
                unsafe_allow_html=True)

    st.subheader(secilen_konu)
    st.markdown(f"### {secilen_soru['metin']}")

    if secilen_soru.get("gorsel"):
        st.markdown(secilen_soru["gorsel"])

    st.markdown('</div>', unsafe_allow_html=True)

    onceki_cevap = st.session_state.cevaplar.get(soru_id)

    cevap = st.radio(
        "Cevabını seç:",
        secilen_soru["secenekler"],
        index=(
            secilen_soru["secenekler"].index(onceki_cevap)
            if onceki_cevap in secilen_soru["secenekler"]
            else None
        ),
        key=f"cevap_widget_{soru_id}"
    )

    if cevap:
        st.session_state.cevaplar[soru_id] = cevap

    if soru_id in st.session_state.sonuclar:
        sonuc = st.session_state.sonuclar[soru_id]

        if sonuc["dogru"]:
            st.success("🎉 Doğru cevap!")
        else:
            st.error("❌ Yanlış cevap!")

        st.info(f"Doğru cevap: {secilen_soru['cevap']}")
        st.write(secilen_soru["aciklama"])

    elif st.button("✅ Cevabımı Kontrol Et",
                   use_container_width=True):

        if not cevap:
            st.warning("Önce bir seçenek işaretle.")
        else:
            dogru_mu = cevap == secilen_soru["cevap"]

            try:
                sonuc = supabase.rpc("record_answer", {
                    "p_question_id": soru_id,
                    "p_is_correct": dogru_mu
                }).execute()

                if sonuc.data is True:
                    st.session_state.sonuclar[soru_id] = {
                        "dogru": dogru_mu
                    }

                    kayitlari_getir.clear()
                    st.rerun()

                elif sonuc.data is False:
                    st.session_state.sonuclar[soru_id] = {
                        "dogru": dogru_mu
                    }

                    st.warning(
                        "Bu soruyu daha önce çözmüşsün. "
                        "Tekrar puan kazanamazsın."
                    )
                    st.rerun()

                else:
                    st.error(
                        "Cevap kaydedilemedi. Sonucu kontrol et."
                    )

            except Exception as e:
                st.error(f"Kayıt hatası: {e}")

    st.divider()

    onceki, bosluk, sonraki = st.columns([1, 2, 1])

    with onceki:
        if st.button(
            "⬅️ Önceki",
            disabled=no == 0,
            use_container_width=True
        ):
            st.session_state.soru_index -= 1
            st.rerun()

    with sonraki:
        if st.button(
            "Sonraki ➡️",
            disabled=no == toplam - 1,
            use_container_width=True
        ):
            st.session_state.soru_index += 1
            st.rerun()

# =========================================================
# İSTATİSTİKLER
# =========================================================

elif secili_sayfa == "İstatistikler":

    st.title("📊 İstatistikler")

    a, b, c = st.columns(3)

    a.metric("Toplam Çözülen", cozulen)
    b.metric("Doğru", dogru_sayisi)
    c.metric("Yanlış", yanlis_sayisi)

    st.subheader("Genel Başarı")
    st.progress(basari / 100)
    st.write(f"Başarı oranı: %{basari}")

    st.subheader("Puan")
    st.metric("Toplam puanın", puan)

    st.info(
        "İstatistikler, veritabanındaki kayıtlı soru denemelerinden "
        "hesaplanır."
    )

# =========================================================
# YANLIŞLARIM
# =========================================================

elif secili_sayfa == "Yanlışlarım":

    st.title("❌ Yanlışlarım")

    yanlis_kayitlar = [
        x for x in kayitlar
        if x.get("is_correct") is False
    ]

    if not yanlis_kayitlar:
        st.success("Henüz kayıtlı yanlış cevabın yok.")
    else:
        st.write(f"Toplam yanlış: {len(yanlis_kayitlar)}")

        for kayit in yanlis_kayitlar:
            st.write(kayit.get("question_id", "Soru"))

    st.caption(
        "Yanlış soruların tam metni ve tekrar çözme özelliği, "
        "soru bankası tamamlandığında eklenecek."
    )

# =========================================================
# PROFİL
# =========================================================

elif secili_sayfa == "Profil":

    st.title("👤 Profilim")

    st.write(f"**Kullanıcı adı:** {kullanici_adi}")
    st.write(f"**Toplam puan:** {puan}")
    st.write(f"**Çözülen soru:** {cozulen}")
    st.write(f"**Başarı:** %{basari}")

    st.divider()

    if st.button("🚪 Çıkış Yap", use_container_width=True):
        cikis_yap()

# =========================================================
# ALT BİLGİ
# =========================================================

st.divider()

st.caption(
    "LGS Akademi by Mert • Öğren, çöz, geliş. 🇹🇷"
)
