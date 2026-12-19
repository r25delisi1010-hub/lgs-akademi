
import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="LGS Akademi by Mert",
    page_icon="🎓",
    layout="centered"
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


# ---------------- TASARIM ----------------

st.markdown("""
<style>
.stApp {
    background: #F1F5FF;
}
.main-title {
    background: linear-gradient(120deg, #123B8B, #3979EA);
    padding: 28px 15px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 22px;
}
.main-title h1 {
    color: white;
    font-size: 35px;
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
    min-height: 43px;
}
.stButton > button:hover {
    background: #1746A2;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ---------------- OTURUM ----------------

for key in ["access_token", "refresh_token", "user_id"]:
    if key not in st.session_state:
        st.session_state[key] = None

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


# ---------------- YARDIMCI FONKSİYONLAR ----------------

def giris_yap(session):
    if session is None:
        st.error("Oturum oluşturulamadı. E-postanı doğrulaman gerekebilir.")
        return

    st.session_state.access_token = session.access_token
    st.session_state.refresh_token = session.refresh_token
    st.session_state.user_id = session.user.id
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


# ---------------- GİRİŞ VE KAYIT ----------------

if not st.session_state.user_id:

    st.markdown("""
    <div class="main-title">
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
                            "Hesabın oluşturuldu! "
                            "E-postana gelen doğrulama bağlantısına tıkla. "
                            "Doğruladıktan sonra giriş yapabilirsin."
                        )

                except Exception as e:
                    st.error("Kayıt işlemi başarısız oldu.")
                    st.code(f"{type(e).__name__}: {str(e)[:400]}")


# ---------------- ÖĞRENCİ PANELİ ----------------

else:
    try:
        profil = profil_getir()

        if profil is None:
            st.error("Profilin bulunamadı. Çıkış yapıp tekrar giriş yap.")
            st.stop()

        st.markdown("""
        <div class="main-title">
            <h1>🎓 LGS AKADEMİ</h1>
            <h3>ÖĞRENCİ PANELİ</h3>
            <p>Başarıya giden yol bugün başlar!</p>
        </div>
        """, unsafe_allow_html=True)

        st.subheader(
            "Merhaba, " + str(profil["username"]) + " 👋"
        )

        if st.button("🚪 Çıkış Yap"):
            try:
                supabase.auth.sign_out()
            except Exception:
                pass

            for key in ["access_token", "refresh_token", "user_id"]:
                st.session_state[key] = None

            st.rerun()

        st.divider()

        st.subheader("👤 Öğrenci Profilim")

        col1, col2 = st.columns(2)
        col1.metric("🏆 Toplam Puan", profil["points"])
        col2.metric("📝 Çözülen Soru", profil["solved_count"])

        st.divider()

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

        if ders != "Türkçe":
            st.info("Bu ders çok yakında LGS Akademi'ye eklenecek.")

        else:
            st.subheader("📘 Türkçe - Yazım Kuralları")

            konu = st.selectbox(
                "Konu seç:",
                list(soru_bankasi.keys())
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

            st.write("### " + soru["soru"])

            cevap = st.radio(
                "Cevabın:",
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
                            st.info(
                                "Bu soruyu daha önce cevaplamışsın. "
                                "Puanın tekrar eklenmedi."
                            )

                        profil = profil_getir()

                        if profil:
                            st.metric(
                                "🏆 Güncel Puanın",
                                profil["points"]
                            )

                    except Exception as e:
                        st.error("Cevap kaydedilemedi.")
                        st.code(f"{type(e).__name__}: {str(e)[:400]}")

        st.divider()
        st.caption("LGS Akademi by Mert | İyi çalışmalar! 💙")

    except Exception as e:
        st.error("Profil yüklenirken bir hata oluştu.")
        st.code(f"{type(e).__name__}: {str(e)[:400]}")
