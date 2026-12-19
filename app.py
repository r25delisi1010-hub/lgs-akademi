
import streamlit as st
import html
import random
from datetime import date
from supabase import create_client

# =========================================================
# 1. SAYFA AYARLARI
# =========================================================

st.set_page_config(
    page_title="LGS Akademi",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. TASARIM
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: Inter, sans-serif;
}

.stApp {
    background: #F3F6FC;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #102747;
}

[data-testid="stSidebar"] * {
    color: #EAF2FF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px 10px;
    border-radius: 9px;
}

.hero {
    background: linear-gradient(120deg, #102747, #1559A5);
    padding: 34px;
    border-radius: 22px;
    color: white;
    margin-bottom: 22px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
}

.hero p {
    color: #D8E8FF;
}

.quote-card {
    background: linear-gradient(120deg, #102747, #1B4D83);
    border-radius: 18px;
    padding: 25px;
    color: white;
    margin: 18px 0;
}

.quote-card h3 {
    color: white;
}

.quote-card p {
    color: #C6D9F3;
}

.panel {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #E4EAF3;
    margin-bottom: 14px;
}

.panel-title {
    color: #142E50;
    font-size: 21px;
    font-weight: 800;
    margin-bottom: 12px;
}

.metric-label {
    color: #728198;
    font-size: 13px;
}

.metric-number {
    color: #102747;
    font-size: 28px;
    font-weight: 800;
    margin-top: 6px;
}

.small-muted {
    color: #78869A;
    font-size: 13px;
}

.question-panel {
    background: white;
    border: 1px solid #E2EAF4;
    border-radius: 20px;
    padding: 28px;
    margin: 15px 0;
}

.question-number {
    color: #1765B5;
    font-weight: 800;
    font-size: 14px;
}

.question-text {
    color: #172F4D;
    font-size: 21px;
    font-weight: 700;
    line-height: 1.6;
}

div.stButton > button {
    border-radius: 11px;
    min-height: 43px;
    font-weight: 700;
}

.stProgress > div > div > div > div {
    background: #1765B5;
}

hr {
    border-color: #E5EBF3;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. SUPABASE
# =========================================================

@st.cache_resource
def get_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

try:
    supabase = get_supabase()
except Exception:
    st.error("Supabase bağlantısı kurulamadı. Secrets ayarlarını kontrol et.")
    st.stop()

# =========================================================
# 4. SORU BANKASI
# =========================================================

def S(metin, secenekler, cevap, aciklama, tur="Klasik"):
    return {
        "metin": metin,
        "secenekler": secenekler,
        "cevap": cevap,
        "aciklama": aciklama,
        "tur": tur
    }


soru_bankasi = {
    "De / Da'nın Yazımı": [
        S("Aşağıdaki cümlelerin hangisinde bağlaç olan de doğru yazılmıştır?",
          ["Bende yarın geleceğim.", "Ben de yarın geleceğim.",
           "Ben'de yarın geleceğim.", "Ben deki yarın geleceğim."],
          "Ben de yarın geleceğim.",
          "Bağlaç olan de ayrı yazılır."),
        S("Hangi cümlede bulunma hâl eki doğru kullanılmıştır?",
          ["Ev de kimse yok.", "Okul da ders var.",
           "Defter çantada duruyor.", "Kitap ta masada."],
          "Defter çantada duruyor.",
          "Bulunma hâl eki olan -da/-de kelimeye bitişik yazılır."),
        S("I. Ben de geliyorum. II. Evde oturuyorum. III. Sen de mi geldin? Hangileri doğrudur?",
          ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
          "I, II ve III",
          "Bağlaç ayrı, bulunma hâl eki bitişik yazılır.",
          "Numaralandırılmış ifadeler"),
        S("Aşağıdaki cümlelerin hangisinde de'nin yazımı yanlıştır?",
          ["Sen de haklısın.", "Bahçede oynuyoruz.",
           "Kitap da çok güzelmiş.", "Evde kimse kalmadı."],
          "Kitap da çok güzelmiş.",
          "Bu cümlede bulunma anlamı kastediliyorsa doğru yazım 'kitapta' olmalıdır.")
    ],

    "Ki'nin Yazımı": [
        S("Hangi cümlede bağlaç olan ki doğru yazılmıştır?",
          ["Biliyorumki başaracaksın.", "Duydum ki sınav ertelenmiş.",
           "Ev deki kitap benim.", "Yarın ki maç iptal."],
          "Duydum ki sınav ertelenmiş.",
          "Bağlaç olan ki ayrı yazılır."),
        S("Aşağıdakilerden hangisinde -ki eki doğru yazılmıştır?",
          ["Dün ki maç", "Yarın ki sınav", "Evdeki çanta", "Bugün ki ders"],
          "Evdeki çanta",
          "Sıfat yapan -ki eki kelimeye bitişik yazılır."),
        S("I. Evdeki kitap II. Biliyorum ki III. Dünkü maç ifadelerinden hangileri doğrudur?",
          ["Yalnız II", "I ve II", "II ve III", "I, II ve III"],
          "I, II ve III",
          "Evdeki ve dünkü bitişik, bağlaç olan ki ayrı yazılır.",
          "Numaralandırılmış ifadeler"),
        S("Hangi cümlede ki yanlış yazılmıştır?",
          ["Öyle güzel ki anlatamam.", "Bahçedeki ağaç büyümüş.",
           "Dünkü ödevimi bitirdim.", "Anladımki konu zormuş."],
          "Anladımki konu zormuş.",
          "Doğru yazım 'Anladım ki' şeklindedir.")
    ],

    "Mi Soru Ekinin Yazımı": [
        S("Hangi cümlede soru eki doğru yazılmıştır?",
          ["Geldinmi?", "Beni duydun mu?", "Gidiyormusun?", "Güzelmi?"],
          "Beni duydun mu?",
          "Soru eki mı/mi/mu/mü ayrı yazılır."),
        S("Hangi cümlede soru eki yanlış yazılmıştır?",
          ["Sen de gelecek misin?", "Beni gördün mü?",
           "Hazırmısın?", "Okula gidiyor mu?"],
          "Hazırmısın?",
          "Doğru yazım 'Hazır mısın?' şeklindedir."),
        S("I. Güzel mi? II. Geldi mi? III. Biliyor musun? Hangileri doğrudur?",
          ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
          "I, II ve III",
          "Soru eki ayrı yazılır; kendisinden sonra gelen kişi eki bitişir.",
          "Numaralandırılmış ifadeler"),
        S("Hangi cümlede soru eki doğru kullanılmıştır?",
          ["Bakar mısın?", "Bakarmısın?", "Bakar mı sın?", "Bakar mısınn?"],
          "Bakar mısın?",
          "Soru eki ayrı, kişi eki soru ekine bitişik yazılır.")
    ],

    "Birleşik Kelimeler": [
        S("Aşağıdaki kelimelerden hangisi bitişik yazılır?",
          ["Her şey", "Birçok", "Hiç bir", "Ön söz"],
          "Birçok",
          "Birçok kelimesi bitişik yazılır."),
        S("Hangi kelimenin yazımı doğrudur?",
          ["Herkez", "Yanlız", "Hanımeli", "Bir kaç"],
          "Hanımeli",
          "Hanımeli birleşik kelimesi bitişik yazılır."),
        S("Aşağıdakilerden hangisi ayrı yazılır?",
          ["Kahvaltı", "Bilgisayar", "Ön söz", "Hanımeli"],
          "Ön söz",
          "Ön söz ayrı yazılır."),
        S("Hangi seçenekte iki kelime de doğru yazılmıştır?",
          ["Birçok - herhangi", "Herkez - bir şey",
           "Hiç bir - yanlız", "Bir kaç - pekçok"],
          "Birçok - herhangi",
          "Birçok ve herhangi bitişik yazılır.")
    ],

    "Büyük Harflerin Kullanımı": [
        S("Hangi cümlede büyük harf kullanımı doğrudur?",
          ["ankara'ya gideceğiz.", "Türkiye'nin başkenti Ankara'dır.",
           "türkçe dersini seviyorum.", "pazartesi geleceğim."],
          "Türkiye'nin başkenti Ankara'dır.",
          "Özel adlar ve cümle başları büyük harfle başlar."),
        S("Hangi cümlede yazım yanlışı vardır?",
          ["Mustafa Kemal Atatürk'ü seviyoruz.",
           "Van Gölü çok büyüktür.", "Türkçe öğreniyorum.",
           "yarın İzmir'e gideceğim."],
          "yarın İzmir'e gideceğim.",
          "Cümleler büyük harfle başlar."),
        S("I. Türk Dil Kurumu II. Karadeniz III. Türk milleti ifadelerinden hangileri doğrudur?",
          ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
          "I, II ve III",
          "Kurum, coğrafi özel ad ve millet adları büyük harfle başlar.",
          "Numaralandırılmış ifadeler"),
        S("Hangi seçenekte bayram adı doğru yazılmıştır?",
          ["ramazan bayramı", "Ramazan Bayramı",
           "Ramazan bayramı", "ramazan Bayramı"],
          "Ramazan Bayramı",
          "Bayram adlarının her kelimesi büyük harfle başlar.")
    ],

    "Sayıların Yazımı": [
        S("Aşağıdakilerden hangisinin yazımı doğrudur?",
          ["5 inci", "beşinci", "8.'inci", "3 cü"],
          "beşinci",
          "Sıra sayıları yazıyla da gösterilebilir."),
        S("Saatin yazımı hangi seçenekte doğrudur?",
          ["14.30", "14,30", "14-30", "14;30"],
          "14.30",
          "Saat ve dakika arasına nokta konur."),
        S("Aşağıdakilerden hangisinde sıra sayısı doğru yazılmıştır?",
          ["2'inci", "2'nci", "2. inci", "2'inci."],
          "2'nci",
          "Rakamla yazılan sıra sayılarında ek kesme işaretiyle ayrılır."),
        S("Hangi cümlede sayıların yazımı yanlıştır?",
          ["Üç gün sonra geleceğim.", "Saat 09.15'te başladı.",
           "5'inci sınıfa gidiyor.", "Yüzelli kişi katıldı."],
          "Yüzelli kişi katıldı.",
          "Yüz elli ayrı yazılır.")
    ],

    "Kısaltmaların Yazımı": [
        S("Aşağıdaki kısaltmalardan hangisi doğru yazılmıştır?",
          ["T.D.K.", "TDK", "T-D-K", "T/D/K"],
          "TDK",
          "Kurum adlarının kısaltmaları genellikle noktasız yazılır."),
        S("Hangi seçeneğin yazımı doğrudur?",
          ["TBMM'ye", "TBMM ye", "T.B.M.M.'ye", "TBMMye"],
          "TBMM'ye",
          "Büyük harfli kısaltmalara gelen ekler kesme işaretiyle ayrılır."),
        S("Kısaltmaya gelen ek hangi seçenekte doğru yazılmıştır?",
          ["TRT'nin", "TRT nin", "T.R.T'nin", "TRTnin"],
          "TRT'nin",
          "Kısaltmalara gelen ekler kesme işaretiyle ayrılır."),
        S("Hangi kısaltma noktasız yazılır?",
          ["Dr.", "Prof.", "Av.", "TBMM"],
          "TBMM",
          "Kurum adlarının büyük harfli kısaltmaları noktasız yazılır.")
    ],

    "Sık Karıştırılan Sözcükler": [
        S("Hangi kelime doğru yazılmıştır?",
          ["Yanlız", "Yalnız", "Yanlızz", "Yalnış"],
          "Yalnız",
          "Doğru yazım 'yalnız' şeklindedir."),
        S("Aşağıdakilerden hangisinin yazımı doğrudur?",
          ["Şöför", "Eşortman", "Orijinal", "Tıraşş"],
          "Orijinal",
          "Doğru yazım 'orijinal' şeklindedir."),
        S("Hangi cümlede kelime doğru kullanılmıştır?",
          ["Bu olay beni etkiledi.", "Bu olayı fark ettimki.",
           "Yanlız kalmayı seviyorum.", "Herkez buradaydı."],
          "Bu olay beni etkiledi.",
          "Diğer seçeneklerde yazım yanlışları vardır."),
        S("Aşağıdakilerden hangisi doğru yazılmıştır?",
          ["Şoför", "Şöför", "Şofer", "Şöfer"],
          "Şoför",
          "Kelimenin doğru yazımı şofördür.")
    ]
}

# Soru bankasını otomatik doğrula.
for konu, sorular in soru_bankasi.items():
    for s in sorular:
        assert len(s["secenekler"]) == 4
        assert s["cevap"] in s["secenekler"]
        assert s["metin"]
        assert s["aciklama"]

# =========================================================
# 5. OTURUM DURUMLARI
# =========================================================

defaults = {
    "access_token": None,
    "refresh_token": None,
    "user_id": None,
    "page": "Ana Sayfa",
    "topic": list(soru_bankasi.keys())[0],
    "question_index": 0,
    "answers": {},
    "results": {},
    "favorites": set(),
    "marked": set(),
    "daily_goal": 20,
    "daily_count": 0,
    "daily_date": str(date.today()),
    "exam_questions": [],
    "exam_index": 0,
    "exam_answers": {},
    "exam_finished": False,
    "exam_started": False,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

if st.session_state.daily_date != str(date.today()):
    st.session_state.daily_date = str(date.today())
    st.session_state.daily_count = 0

# =========================================================
# 6. HESAP FONKSİYONLARI
# =========================================================

def save_session(session):
    st.session_state.access_token = session.access_token
    st.session_state.refresh_token = session.refresh_token
    st.session_state.user_id = session.user.id


def logout():
    try:
        supabase.auth.sign_out()
    except Exception:
        pass

    for key, value in defaults.items():
        st.session_state[key] = value

    st.rerun()


def get_profile():
    try:
        result = (
            supabase.table("profiles")
            .select("*")
            .eq("id", st.session_state.user_id)
            .single()
            .execute()
        )
        return result.data or {}
    except Exception:
        return {}


def login(email, password):
    try:
        result = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        if result.session:
            save_session(result.session)
            st.rerun()
        else:
            st.error("Giriş oturumu oluşturulamadı.")
    except Exception:
        st.error("E-posta veya şifre hatalı olabilir.")


def signup(username, email, password):
    try:
        result = supabase.auth.sign_up({
            "email": email,
            "password": password,
            "options": {
                "data": {"username": username}
            }
        })

        if result.session:
            save_session(result.session)
            st.success("Hesabın oluşturuldu.")
            st.rerun()
        else:
            st.success(
                "Kayıt başarılı. E-postana gelen doğrulama bağlantısına tıkla."
            )
    except Exception:
        st.error("Kayıt başarısız. Bilgilerini kontrol et.")


# =========================================================
# 7. OTURUMU GERİ YÜKLE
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
# 8. GİRİŞ EKRANI
# =========================================================

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero">
        <h1>🎓 LGS Akademi</h1>
        <p>Hedefine giden yolda her gün bir adım daha ileri.</p>
        <p>Öğren • Çöz • Geliş</p>
    </div>
    """, unsafe_allow_html=True)

    login_tab, signup_tab = st.tabs(["Giriş Yap", "Hesap Oluştur"])

    with login_tab:
        st.subheader("Tekrar hoş geldin!")
        email = st.text_input("E-posta", key="login_email")
        password = st.text_input(
            "Şifre", type="password", key="login_password"
        )

        if st.button("Giriş Yap", use_container_width=True):
            if email and password:
                login(email, password)
            else:
                st.warning("E-posta ve şifreni gir.")

    with signup_tab:
        st.subheader("LGS Akademi'ye katıl")
        username = st.text_input("Kullanıcı adı", key="signup_username")
        email2 = st.text_input("E-posta adresi", key="signup_email")
        password2 = st.text_input(
            "Şifre", type="password", key="signup_password"
        )

        if st.button("Hesap Oluştur", use_container_width=True):
            if not username or not email2 or not password2:
                st.warning("Tüm alanları doldur.")
            elif len(password2) < 6:
                st.warning("Şifre en az 6 karakter olmalı.")
            else:
                signup(username, email2, password2)

    st.stop()

# =========================================================
# 9. PROFİL VE İSTATİSTİK VERİLERİ
# =========================================================

profile = get_profile()
username = html.escape(str(profile.get("username") or "Öğrenci"))
points = int(profile.get("points") or 0)
solved_count = int(profile.get("solved_count") or 0)

try:
    attempts_result = (
        supabase.table("question_attempts")
        .select("question_id,is_correct")
        .eq("user_id", st.session_state.user_id)
        .execute()
    )
    attempts = attempts_result.data or []
except Exception:
    attempts = []

correct_count = sum(
    1 for a in attempts if a.get("is_correct") is True
)
wrong_count = sum(
    1 for a in attempts if a.get("is_correct") is False
)

attempt_count = len(attempts)
success_rate = (
    round(correct_count / attempt_count * 100)
    if attempt_count else 0
)

attempt_map = {
    a.get("question_id"): a.get("is_correct")
    for a in attempts
}

# =========================================================
# 10. SORU KİMLİĞİ
# =========================================================

def question_id(topic, index):
    return f"lgs_v2_{topic}_{index + 1}"


def get_question(topic, index):
    return soru_bankasi[topic][index]


# =========================================================
# 11. SORU CEVAPLAMA
# =========================================================

def answer_question(topic, index, answer):
    q = get_question(topic, index)
    qid = question_id(topic, index)

    if not answer:
        st.warning("Önce bir cevap seç.")
        return

    if qid in attempt_map:
        st.session_state.results[qid] = {
            "correct": attempt_map[qid],
            "already": True
        }
        st.rerun()

    is_correct = answer == q["cevap"]

    try:
        result = supabase.rpc("record_answer", {
            "p_question_id": qid,
            "p_is_correct": is_correct
        }).execute()

        if result.data is True:
            st.session_state.results[qid] = {
                "correct": is_correct,
                "already": False
            }
            st.session_state.daily_count += 1
            st.rerun()

        elif result.data is False:
            st.session_state.results[qid] = {
                "correct": is_correct,
                "already": True
            }
            st.rerun()

        else:
            st.error("Cevap kaydedilemedi. Tekrar dene.")

    except Exception as e:
        st.error(f"Kayıt hatası: {e}")


# =========================================================
# 12. SOL MENÜ
# =========================================================

with st.sidebar:
    st.markdown("# 🎓 LGS Akademi")
    st.caption("Öğrenci paneli")
    st.divider()

    st.write(f"👤 **{username}**")
    st.write(f"🏆 {points} puan")

    st.divider()

    page = st.radio(
        "MENÜ",
        [
            "Ana Sayfa",
            "Dersler",
            "Soru Çöz",
            "Deneme Sınavı",
            "İstatistikler",
            "Yanlışlarım",
            "Favorilerim",
            "Profil"
        ],
        key="main_navigation"
    )

    st.divider()
    st.caption("LGS yolculuğunda başarılar! 🇹🇷")

    if st.button("Çıkış Yap", use_container_width=True):
        logout()

st.session_state.page = page

# =========================================================
# 13. ANA SAYFA
# =========================================================

if page == "Ana Sayfa":

    st.markdown(f"""
    <div class="hero">
        <h1>Merhaba, {username}! 👋</h1>
        <p>Bugün hedeflerine biraz daha yaklaşmaya hazır mısın?</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote-card">
        <p>🇹🇷 GÜNÜN ATATÜRK SÖZÜ</p>
        <h3>“Hayatta en hakiki mürşit ilimdir.”</h3>
        <p>— Mustafa Kemal Atatürk</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="panel-title">Genel durumun</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🏆 Toplam puan", points)
    c2.metric("📝 Çözülen soru", solved_count)
    c3.metric("✅ Doğru", correct_count)
    c4.metric("📈 Başarı", f"%{success_rate}")

    st.divider()

    left, right = st.columns([1.4, 1])

    with left:
        st.markdown('<div class="panel-title">Günlük hedefin</div>',
                    unsafe_allow_html=True)

        goal = st.session_state.daily_goal
        done = st.session_state.daily_count

        st.progress(min(done / max(goal, 1), 1.0))
        st.write(f"Bugün {done} / {goal} soru çözdün.")

        new_goal = st.select_slider(
            "Günlük soru hedefi",
            options=[5, 10, 15, 20, 30, 40, 50],
            value=goal
        )
        st.session_state.daily_goal = new_goal

        if done >= goal:
            st.success("🎉 Günlük hedefini tamamladın!")

    with right:
        st.markdown('<div class="panel-title">Hızlı işlemler</div>',
                    unsafe_allow_html=True)

        if st.button("✏️ Soru çözmeye başla", use_container_width=True):
            st.session_state.page = "Soru Çöz"
            st.rerun()

        if st.button("📊 İstatistiklerimi gör", use_container_width=True):
            st.session_state.page = "İstatistikler"
            st.rerun()

        if st.button("❌ Yanlışlarımı incele", use_container_width=True):
            st.session_state.page = "Yanlışlarım"
            st.rerun()

    st.divider()
    st.markdown('<div class="panel-title">Derslerin</div>',
                unsafe_allow_html=True)

    dersler = [
        ("📘", "Türkçe", "Yazım kuralları ve dil bilgisi"),
        ("📐", "Matematik", "Sayısal düşünme"),
        ("🧪", "Fen Bilimleri", "Bilim ve deney"),
        ("🇹🇷", "İnkılap Tarihi", "Tarih ve yorumlama"),
        ("📖", "Din Kültürü", "Bilgi ve kavramlar"),
        ("🌍", "İngilizce", "Kelime ve okuma")
    ]

    cols = st.columns(3)

    for i, (icon, name, description) in enumerate(dersler):
        with cols[i % 3]:
            with st.container(border=True):
                st.subheader(f"{icon} {name}")
                st.caption(description)
                if name == "Türkçe":
                    if st.button("Konulara git", key=f"home_{name}",
                                 use_container_width=True):
                        st.session_state.page = "Dersler"
                        st.rerun()
                else:
                    st.caption("Soru bankası hazırlanıyor.")

# =========================================================
# 14. DERSLER
# =========================================================

elif page == "Dersler":

    st.title("📚 Dersler")
    st.caption("Bir ders seç ve konularını keşfet.")

    dersler = [
        ("📘", "Türkçe", "8 konu • Yazım ve dil bilgisi"),
        ("📐", "Matematik", "Soru bankası hazırlanıyor"),
        ("🧪", "Fen Bilimleri", "Soru bankası hazırlanıyor"),
        ("🇹🇷", "İnkılap Tarihi", "Soru bankası hazırlanıyor"),
        ("📖", "Din Kültürü", "Soru bankası hazırlanıyor"),
        ("🌍", "İngilizce", "Soru bankası hazırlanıyor")
    ]

    cols = st.columns(2)

    for i, (icon, name, desc) in enumerate(dersler):
        with cols[i % 2]:
            with st.container(border=True):
                st.subheader(f"{icon} {name}")
                st.caption(desc)

                if name == "Türkçe":
                    if st.button("Türkçe konularını aç",
                                 key="open_turkish",
                                 use_container_width=True):
                        st.session_state.page = "Konu Listesi"
                        st.rerun()
                else:
                    st.info("Bu dersin soru bankası sonraki aşamada eklenecek.")

# =========================================================
# 15. KONU LİSTESİ
# =========================================================

elif page == "Konu Listesi":

    st.title("📘 Türkçe Konuları")

    for topic, questions in soru_bankasi.items():
        done = 0

        for i in range(len(questions)):
            qid = question_id(topic, i)
            if qid in attempt_map:
                done += 1

        with st.container(border=True):
            st.subheader(topic)
            st.caption(f"{done} / {len(questions)} soru tamamlandı")
            st.progress(done / len(questions))

            if st.button("Konuya başla", key=f"topic_{topic}",
                         use_container_width=True):
                st.session_state.topic = topic
                st.session_state.question_index = 0
                st.session_state.page = "Soru Çöz"
                st.rerun()

# =========================================================
# 16. SORU ÇÖZ
# =========================================================

elif page == "Soru Çöz":

    st.title("✏️ Soru Çöz")

    topics = list(soru_bankasi.keys())

    selected_topic = st.selectbox(
        "Konu seç",
        topics,
        index=topics.index(st.session_state.topic)
    )

    if selected_topic != st.session_state.topic:
        st.session_state.topic = selected_topic
        st.session_state.question_index = 0
        st.rerun()

    questions = soru_bankasi[selected_topic]
    total = len(questions)

    index = st.session_state.question_index
    index = max(0, min(index, total - 1))
    st.session_state.question_index = index

    q = questions[index]
    qid = question_id(selected_topic, index)

    st.progress((index + 1) / total)

    st.markdown(f"""
    <div class="question-panel">
        <div class="question-number">
            SORU {index + 1} / {total} • {q['tur'].upper()}
        </div>
        <div class="question-text">
            {html.escape(q['metin'])}
        </div>
    </div>
    """, unsafe_allow_html=True)

    previous_answer = st.session_state.answers.get(qid)

    selected_answer = st.radio(
        "Cevabını seç:",
        q["secenekler"],
        index=(
            q["secenekler"].index(previous_answer)
            if previous_answer in q["secenekler"]
            else None
        ),
        key=f"answer_{qid}"
    )

    if selected_answer:
        st.session_state.answers[qid] = selected_answer

    already_answered = qid in attempt_map

    if already_answered:
        st.info("Bu soruyu daha önce cevaplamışsın. Tekrar puan kazanamazsın.")

        if attempt_map[qid]:
            st.success("Önceki denemende doğru cevap vermiştin.")
        else:
            st.error("Önceki denemende yanlış cevap vermiştin.")

    if qid in st.session_state.results:
        result = st.session_state.results[qid]

        if result["correct"]:
            st.success("🎉 Doğru cevap!")
        else:
            st.error("❌ Yanlış cevap!")

    if st.button("Cevabımı kontrol et", use_container_width=True):
        answer_question(selected_topic, index, selected_answer)

    if qid in st.session_state.results or already_answered:
        st.markdown("### 📖 Çözüm")
        st.info(f"Doğru cevap: {q['cevap']}")
        st.write(q["aciklama"])

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("⬅️ Önceki", disabled=index == 0,
                     use_container_width=True):
            st.session_state.question_index -= 1
            st.rerun()

    with col2:
        is_favorite = qid in st.session_state.favorites
        label = "★ Favorilerden çıkar" if is_favorite else "☆ Favorilere ekle"

        if st.button(label, use_container_width=True):
            if is_favorite:
                st.session_state.favorites.discard(qid)
            else:
                st.session_state.favorites.add(qid)
            st.rerun()

    with col3:
        if st.button("Sonraki ➡️", disabled=index == total - 1,
                     use_container_width=True):
            st.session_state.question_index += 1
            st.rerun()

    if qid in st.session_state.marked:
        st.warning("Bu soru tekrar incelemek üzere işaretlendi.")

    if st.button("🚩 Bu soruyu işaretle"):
        if qid in st.session_state.marked:
            st.session_state.marked.remove(qid)
        else:
            st.session_state.marked.add(qid)
        st.rerun()

# =========================================================
# 17. DENEME SINAVI
# =========================================================

elif page == "Deneme Sınavı":

    st.title("📝 Deneme Sınavı")
    st.write("Karışık konulardan 10 soruluk mini deneme.")

    all_questions = []

    for topic, questions in soru_bankasi.items():
        for i, q in enumerate(questions):
            all_questions.append({
                "topic": topic,
                "index": i,
                "question": q
            })

    if not st.session_state.exam_started:

        st.markdown("""
        <div class="hero">
            <h1>Mini LGS Denemesi</h1>
            <p>Farklı konulardan sorularla kendini dene.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("• 10 soru")
        st.write("• Karışık konu dağılımı")
        st.write("• Deneme sonunda sonuç ekranı")

        if st.button("Denemeyi başlat", use_container_width=True):
            st.session_state.exam_questions = random.sample(
                all_questions, min(10, len(all_questions))
            )
            st.session_state.exam_index = 0
            st.session_state.exam_answers = {}
            st.session_state.exam_finished = False
            st.session_state.exam_started = True
            st.rerun()

    elif st.session_state.exam_finished:

        exam_questions = st.session_state.exam_questions
        correct = 0

        for i, item in enumerate(exam_questions):
            q = item["question"]
            answer = st.session_state.exam_answers.get(i)

            if answer == q["cevap"]:
                correct += 1

        wrong = len(exam_questions) - correct
        rate = round(correct / len(exam_questions) * 100)

        st.success("Deneme tamamlandı!")

        a, b, c = st.columns(3)
        a.metric("Doğru", correct)
        b.metric("Yanlış / Boş", wrong)
        c.metric("Başarı", f"%{rate}")

        st.progress(rate / 100)

        st.subheader("Cevapların")

        for i, item in enumerate(exam_questions):
            q = item["question"]
            answer = st.session_state.exam_answers.get(i)

            with st.expander(f"Soru {i + 1}: {item['topic']}"):
                st.write(q["metin"])
                st.write(f"Senin cevabın: {answer or 'Boş'}")
                st.write(f"Doğru cevap: {q['cevap']}")
                st.write(q["aciklama"])

        if st.button("Yeni deneme başlat"):
            st.session_state.exam_started = False
            st.session_state.exam_finished = False
            st.session_state.exam_answers = {}
            st.rerun()

    else:

        exam_questions = st.session_state.exam_questions
        index = st.session_state.exam_index
        item = exam_questions[index]
        q = item["question"]

        st.progress((index + 1) / len(exam_questions))
        st.caption(f"Soru {index + 1} / {len(exam_questions)}")

        st.subheader(item["topic"])
        st.markdown(f"### {q['metin']}")

        old = st.session_state.exam_answers.get(index)

        answer = st.radio(
            "Cevabın:",
            q["secenekler"],
            index=q["secenekler"].index(old)
            if old in q["secenekler"] else None,
            key=f"exam_answer_{index}"
        )

        if answer:
            st.session_state.exam_answers[index] = answer

        left, right = st.columns(2)

        with left:
            if st.button("⬅️ Önceki soru", disabled=index == 0):
                st.session_state.exam_index -= 1
                st.rerun()

        with right:
            if index < len(exam_questions) - 1:
                if st.button("Sonraki soru ➡️"):
                    st.session_state.exam_index += 1
                    st.rerun()
            else:
                if st.button("Denemeyi bitir", type="primary"):
                    st.session_state.exam_finished = True
                    st.rerun()

# =========================================================
# 18. İSTATİSTİKLER
# =========================================================

elif page == "İstatistikler":

    st.title("📊 Öğrenci İstatistikleri")

    a, b, c, d = st.columns(4)

    a.metric("Toplam soru", attempt_count)
    b.metric("Doğru", correct_count)
    c.metric("Yanlış", wrong_count)
    d.metric("Başarı oranı", f"%{success_rate}")

    st.divider()

    st.subheader("Doğru ve yanlış dağılımı")

    st.bar_chart({
        "Soru sayısı": {
            "Doğru": correct_count,
            "Yanlış": wrong_count
        }
    })

    st.subheader("Konulara göre ilerleme")

    topic_data = []

    for topic in soru_bankasi:
        ids = [
            question_id(topic, i)
            for i in range(len(soru_bankasi[topic]))
        ]

        topic_attempts = [
            a for a in attempts
            if a.get("question_id") in ids
        ]

        topic_correct = sum(
            1 for a in topic_attempts
            if a.get("is_correct") is True
        )

        topic_wrong = sum(
            1 for a in topic_attempts
            if a.get("is_correct") is False
        )

        topic_data.append({
            "Konu": topic,
            "Doğru": topic_correct,
            "Yanlış": topic_wrong
        })

    if topic_data:
        st.bar_chart(
            {
                item["Konu"]: {
                    "Doğru": item["Doğru"],
                    "Yanlış": item["Yanlış"]
                }
                for item in topic_data
            }
        )

    st.subheader("Konu performansı")

    for item in topic_data:
        total_topic = item["Doğru"] + item["Yanlış"]

        if total_topic:
            rate = round(item["Doğru"] / total_topic * 100)
        else:
            rate = 0

        st.write(f"**{item['Konu']}** — %{rate}")
        st.progress(rate / 100)

    st.caption(
        "Grafikler veritabanında kayıtlı soru denemelerine göre hazırlanır."
    )

# =========================================================
# 19. YANLIŞLARIM
# =========================================================

elif page == "Yanlışlarım":

    st.title("❌ Yanlışlarım")
    st.caption("Daha önce yanlış cevapladığın sorular.")

    wrong_ids = {
        a.get("question_id")
        for a in attempts
        if a.get("is_correct") is False
    }

    found = []

    for topic, questions in soru_bankasi.items():
        for i, q in enumerate(questions):
            qid = question_id(topic, i)

            if qid in wrong_ids:
                found.append((topic, i, q))

    if not found:
        st.success("Harika! Kayıtlı yanlış sorun bulunmuyor.")
    else:
        st.write(f"Toplam yanlış soru: {len(found)}")

        for topic, index, q in found:
            with st.container(border=True):
                st.subheader(topic)
                st.write(q["metin"])
                st.write(f"Doğru cevap: **{q['cevap']}**")
                st.write(q["aciklama"])

                if st.button(
                    "Bu soruyu tekrar aç",
                    key=f"wrong_{topic}_{index}"
                ):
                    st.session_state.topic = topic
                    st.session_state.question_index = index
                    st.session_state.page = "Soru Çöz"
                    st.rerun()

# =========================================================
# 20. FAVORİLERİM
# =========================================================

elif page == "Favorilerim":

    st.title("⭐ Favorilerim")

    favorites = st.session_state.favorites

    if not favorites:
        st.info("Henüz favorilerine soru eklemedin.")
    else:
        for topic, questions in soru_bankasi.items():
            for i, q in enumerate(questions):
                qid = question_id(topic, i)

                if qid in favorites:
                    with st.container(border=True):
                        st.subheader(topic)
                        st.write(q["metin"])

                        if st.button(
                            "Soruyu aç",
                            key=f"fav_open_{topic}_{i}"
                        ):
                            st.session_state.topic = topic
                            st.session_state.question_index = i
                            st.session_state.page = "Soru Çöz"
                            st.rerun()

# =========================================================
# 21. PROFİL
# =========================================================

elif page == "Profil":

    st.title("👤 Profilim")

    st.markdown(f"""
    <div class="hero">
        <h1>👋 {username}</h1>
        <p>LGS Akademi öğrencisi</p>
    </div>
    """, unsafe_allow_html=True)

    a, b, c = st.columns(3)
    a.metric("Puan", points)
    b.metric("Çözülen soru", solved_count)
    c.metric("Başarı", f"%{success_rate}")

    st.subheader("Hesap bilgileri")
    st.write("Kullanıcı adı:", username)
    st.write("Kayıtlı e-posta hesabın Supabase tarafından yönetilir.")

    if st.button("Güvenli çıkış yap", use_container_width=True):
        logout()

# =========================================================
# 22. ALT BİLGİ
# =========================================================

st.divider()
st.caption("LGS Akademi by Mert • Öğren, çöz, geliş. 🇹🇷")
