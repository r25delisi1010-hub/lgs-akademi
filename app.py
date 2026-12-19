

import streamlit as st

st.set_page_config(
    page_title="LGS Akademi",
    page_icon="🎓",
    layout="centered"
)

soru_bankasi = {
    "De / Da'nın Yazımı": [
        {
            "soru": "Aşağıdaki cümlelerin hangisinde de'nin yazımı yanlıştır?",
            "secenekler": [
                "A) Ben de geleceğim.",
                "B) Bahçede oynuyoruz.",
                "C) O da bizi bekliyor.",
                "D) Bende seninle geleceğim."
            ],
            "cevap": "D) Bende seninle geleceğim.",
            "aciklama": "Buradaki de bağlaçtır ve ayrı yazılmalıdır: Ben de."
        },
        {
            "soru": "Hangi cümlede bulunma eki olan -de doğru yazılmıştır?",
            "secenekler": [
                "A) Kitap çantamda kaldı.",
                "B) Ev de kimse yok.",
                "C) Okul da tören var.",
                "D) Sınıf da bekliyorum."
            ],
            "cevap": "A) Kitap çantamda kaldı.",
            "aciklama": "Bulunma hâl eki olan -da kelimeye bitişik yazılır."
        }
    ],

    "Ki'nin Yazımı": [
        {
            "soru": "Hangisinde ki'nin yazımı yanlıştır?",
            "secenekler": [
                "A) Duydum ki gelmişsin.",
                "B) Evdeki kitap benim.",
                "C) Biliyorumki başaracaksın.",
                "D) Dünkü maç güzeldi."
            ],
            "cevap": "C) Biliyorumki başaracaksın.",
            "aciklama": "Bağlaç olan ki ayrı yazılır: Biliyorum ki."
        },
        {
            "soru": "Hangisinde ki bitişik yazılmalıdır?",
            "secenekler": [
                "A) Öyle güzel ki!",
                "B) Duydum ki gelmiş.",
                "C) Masadaki kalem kırılmış.",
                "D) Bilmem ki ne yapayım."
            ],
            "cevap": "C) Masadaki kalem kırılmış.",
            "aciklama": "Burada -ki ilgi eki görevindedir ve bitişik yazılır."
        }
    ],

    "Mi Soru Ekinin Yazımı": [
        {
            "soru": "Hangi cümlede mi soru eki yanlış yazılmıştır?",
            "secenekler": [
                "A) Geldin mi?",
                "B) Güzel mi güzel.",
                "C) Sen de gelecek misin?",
                "D) Bunu gördünmü?"
            ],
            "cevap": "D) Bunu gördünmü?",
            "aciklama": "Mi soru eki ayrı yazılır: Gördün mü?"
        },
        {
            "soru": "Hangisinde soru eki doğru yazılmıştır?",
            "secenekler": [
                "A) Hazırmısın?",
                "B) Biliyor musun?",
                "C) Geldimi?",
                "D) Senmisin?"
            ],
            "cevap": "B) Biliyor musun?",
            "aciklama": "Soru eki kendinden önceki kelimeden ayrı yazılır."
        }
    ],

    "Birleşik Kelimeler": [
        {
            "soru": "Aşağıdakilerden hangisinin yazımı yanlıştır?",
            "secenekler": [
                "A) Birçok",
                "B) Hiçbir",
                "C) Herşey",
                "D) Birkaç"
            ],
            "cevap": "C) Herşey",
            "aciklama": "Her şey ayrı yazılır."
        },
        {
            "soru": "Hangisi bitişik yazılır?",
            "secenekler": [
                "A) Her gün",
                "B) Pek çok",
                "C) Birkaç",
                "D) Her şey"
            ],
            "cevap": "C) Birkaç",
            "aciklama": "Birkaç kelimesi bitişik yazılır."
        }
    ],

    "Büyük Harflerin Kullanımı": [
        {
            "soru": "Hangi cümlede büyük harf kullanımı yanlıştır?",
            "secenekler": [
                "A) Ankara Türkiye'nin başkentidir.",
                "B) Pazartesi günü geleceğim.",
                "C) Yaz tatilinde antalya'ya gittik.",
                "D) Atatürk 1881 yılında doğdu."
            ],
            "cevap": "C) Yaz tatilinde antalya'ya gittik.",
            "aciklama": "Şehir adları büyük harfle başlar: Antalya'ya."
        },
        {
            "soru": "Hangisinde özel isim doğru yazılmıştır?",
            "secenekler": [
                "A) istanbul",
                "B) ayşe",
                "C) Türkiye",
                "D) ankara"
            ],
            "cevap": "C) Türkiye",
            "aciklama": "Özel isimler büyük harfle başlar."
        }
    ],

    "Sayıların Yazımı": [
        {
            "soru": "Hangisinin yazımı doğrudur?",
            "secenekler": [
                "A) 3'er",
                "B) 3'er",
                "C) üçer",
                "D) üç-er"
            ],
            "cevap": "C) üçer",
            "aciklama": "Üleştirme sayıları yazıyla yazıldığında bitişik yazılır."
        },
        {
            "soru": "Hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) 5 inci",
                "B) 5'inci",
                "C) 5. inci",
                "D) 5 inci."
            ],
            "cevap": "B) 5'inci",
            "aciklama": "Sıra sayıları rakamla yazıldığında kesme işareti kullanılır."
        }
    ],

    "Kısaltmaların Yazımı": [
        {
            "soru": "Hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) T.B.M.M.",
                "B) TBMM",
                "C) T-B-M-M",
                "D) T B M M"
            ],
            "cevap": "B) TBMM",
            "aciklama": "Büyük harflerle yapılan bazı kısaltmalar nokta kullanılmadan yazılır."
        },
        {
            "soru": "Hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) Dr",
                "B) Prof",
                "C) Cad.",
                "D) Mah"
            ],
            "cevap": "C) Cad.",
            "aciklama": "Cadde kelimesinin kısaltması Cad. şeklindedir."
        }
    ],

    "Sık Karıştırılan Sözcükler": [
        {
            "soru": "Hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) Birden bire",
                "B) Birdenbire",
                "C) Bir den bire",
                "D) Birden bire."
            ],
            "cevap": "B) Birdenbire",
            "aciklama": "Birdenbire kelimesi bitişik yazılır."
        },
        {
            "soru": "Hangisi doğru yazılmıştır?",
            "secenekler": [
                "A) Yanlız",
                "B) Herkez",
                "C) Yalnız",
                "D) Kirbit"
            ],
            "cevap": "C) Yalnız",
            "aciklama": "Doğru yazım yalnız şeklindedir."
        }
    ]
}

st.title("🎓 LGS AKADEMİ")
st.subheader("8. Sınıf Türkçe - Yazım Kuralları")
st.write("Konunu seç, sorularını çöz ve LGS'ye hazırlan!")

st.divider()

konular = list(soru_bankasi.keys())

konu = st.selectbox("📚 Konu seç:", konular)

sorular = soru_bankasi[konu]

st.progress(1 / len(konular), text="Konu çalışması")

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

if st.button("Cevabımı kontrol et"):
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
    f"{konu} | Toplam {len(sorular)} soru"
)

st.write("LGS AKADEMİ BY Mert")
