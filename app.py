# -*- coding: utf-8 -*-
"""
LGS Akademi — Premium LGS Türkçe Yazım Kuralları Hazırlık Platformu
160 özgün, gerçek görselli/grafikli soru (8 konu × 20 soru)
Supabase giriş, kayıt, profil, question_attempts ve record_answer RPC yapısıyla tam uyumlu.
"""

import html
import io
import json
import random
from datetime import date

import streamlit as st
from supabase import create_client

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except Exception:
    HAS_MATPLOTLIB = False

# =========================================================
# 1. SAYFA AYARLARI
# =========================================================

st.set_page_config(
    page_title="LGS Akademi",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# 2. PREMIUM TASARIM (CSS)
# =========================================================

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background: #F1F5FB;
}

.block-container {
    max-width: 1380px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D1F3C 0%, #102A54 100%);
}

[data-testid="stSidebar"] * {
    color: #EAF2FF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px 12px;
    border-radius: 10px;
    transition: background 0.15s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255, 255, 255, 0.08);
}

.hero {
    background: linear-gradient(125deg, #0D2347 0%, #1654A4 65%, #1E75CE 100%);
    padding: 32px 36px;
    border-radius: 22px;
    color: white;
    margin-bottom: 20px;
    box-shadow: 0 12px 30px rgba(13, 35, 71, 0.16);
}

.hero h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin: 0 0 8px 0;
    letter-spacing: -0.02em;
}

.hero p {
    color: #DCEBFF;
    font-size: 15px;
    margin: 4px 0;
}

.quote-card {
    background: linear-gradient(120deg, #102747 0%, #1D4F8A 100%);
    border-left: 5px solid #F59E0B;
    border-radius: 16px;
    padding: 20px 26px;
    color: white;
    margin: 14px 0 22px 0;
    box-shadow: 0 8px 22px rgba(16, 39, 71, 0.12);
}

.quote-label {
    color: #FCD34D;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.1em;
    margin-bottom: 6px;
}

.quote-card h3 {
    color: white;
    font-size: 22px;
    font-weight: 700;
    margin: 0 0 6px 0;
}

.quote-author {
    color: #CBDDF5;
    font-size: 13px;
    margin: 0;
}

.panel-title {
    color: #102A50;
    font-size: 20px;
    font-weight: 800;
    margin: 8px 0 12px 0;
}

.kpi-card {
    background: white;
    border: 1px solid #E2E9F5;
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 0 4px 12px rgba(15, 35, 70, 0.04);
}

.kpi-label {
    color: #64748B;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.kpi-val {
    color: #0F2547;
    font-size: 28px;
    font-weight: 800;
    margin-top: 6px;
}

.question-panel {
    background: white;
    border: 1px solid #DCE6F4;
    border-radius: 20px;
    padding: 26px 28px;
    margin: 12px 0 18px 0;
    box-shadow: 0 6px 18px rgba(16, 39, 71, 0.05);
}

.q-meta {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 12px;
}

.q-badge {
    display: inline-block;
    padding: 4px 11px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    background: #E8F0FE;
    color: #1654A4;
}

.q-badge-diff {
    background: #FEF3C7;
    color: #92400E;
}

.q-badge-type {
    background: #DCFCE7;
    color: #166534;
}

.question-text {
    color: #132A4A;
    font-size: 19px;
    font-weight: 700;
    line-height: 1.62;
}

/* Görsel Bileşen Stilleri */
.vis-box {
    background: #FFFFFF;
    border: 1px solid #D9E4F2;
    border-radius: 16px;
    padding: 18px 20px;
    margin: 12px 0 16px 0;
    box-shadow: 0 4px 14px rgba(16, 39, 71, 0.05);
}

.vis-title {
    font-size: 15px;
    font-weight: 800;
    color: #0F2547;
    margin-bottom: 10px;
    border-bottom: 2px solid #E8EFFA;
    padding-bottom: 6px;
}

.vis-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 14px;
}

.vis-table th {
    background: #102747;
    color: #FFFFFF;
    padding: 9px 12px;
    text-align: left;
    font-weight: 700;
}

.vis-table td {
    padding: 9px 12px;
    border-bottom: 1px solid #E6ECF5;
    color: #1E293B;
}

.vis-table tr:nth-child(even) td {
    background: #F6F9FE;
}

.vis-poster {
    background: linear-gradient(135deg, #FFFBEB 0%, #FEF3C7 100%);
    border: 2px solid #D97706;
    border-radius: 14px;
    padding: 20px 22px;
    margin: 12px 0 16px 0;
}

.vis-poster-title {
    text-align: center;
    font-size: 19px;
    font-weight: 800;
    color: #78350F;
    letter-spacing: 0.03em;
}

.vis-poster-sub {
    text-align: center;
    font-size: 13px;
    color: #92400E;
    margin-bottom: 12px;
    font-weight: 600;
}

.vis-poster-line {
    background: rgba(255, 255, 255, 0.85);
    border-left: 4px solid #D97706;
    padding: 8px 12px;
    margin: 6px 0;
    border-radius: 6px;
    font-size: 14px;
    color: #1F2937;
}

.vis-cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    gap: 10px;
}

.vis-card {
    background: linear-gradient(180deg, #FFFFFF 0%, #F4F8FF 100%);
    border: 1.5px solid #CBD9EE;
    border-radius: 12px;
    padding: 12px 14px;
    text-align: center;
}

.vis-card-title {
    font-size: 12px;
    font-weight: 800;
    color: #1654A4;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.vis-card-body {
    font-size: 15px;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 6px;
}

.vis-card-tag {
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 99px;
    background: #E2E8F0;
    color: #334155;
}

.vis-chat {
    background: #E5EBF5;
    border-radius: 14px;
    padding: 14px 16px;
    border: 1px solid #CFD9E8;
}

.vis-msg {
    background: #FFFFFF;
    border-radius: 12px;
    padding: 9px 13px;
    margin: 7px 0;
    max-width: 92%;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
    border-left: 4px solid #2563EB;
}

.vis-msg-sender {
    font-size: 12px;
    font-weight: 800;
    color: #1D4ED8;
    margin-bottom: 2px;
}

.vis-msg-text {
    font-size: 14px;
    color: #1E293B;
}

.vis-timeline-item {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    padding: 8px 0;
    border-left: 3px solid #2563EB;
    padding-left: 14px;
    margin-left: 8px;
    position: relative;
}

.vis-time-badge {
    background: #1654A4;
    color: white;
    font-weight: 700;
    font-size: 12px;
    padding: 3px 9px;
    border-radius: 8px;
    min-width: 68px;
    text-align: center;
}

.vis-cal-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px;
}

.vis-cal-day {
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-top: 4px solid #DC2626;
    border-radius: 10px;
    padding: 10px 12px;
}

.vis-cal-num {
    font-size: 16px;
    font-weight: 800;
    color: #B91C1C;
    margin-bottom: 4px;
}

.vis-passage {
    background: #FAFBFD;
    border-left: 4px solid #0F2547;
    padding: 14px 18px;
    border-radius: 8px;
    font-size: 15px;
    line-height: 1.75;
    color: #1E293B;
}

.vis-diagram-node {
    background: linear-gradient(90deg, #EFF6FF 0%, #FFFFFF 100%);
    border: 1.5px solid #93C5FD;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 6px 0;
    font-size: 14px;
    font-weight: 600;
    color: #1E3A8A;
}

.vis-arrow {
    text-align: center;
    color: #2563EB;
    font-weight: 800;
    font-size: 16px;
    line-height: 1;
}

div.stButton > button {
    border-radius: 10px;
    min-height: 40px;
    font-weight: 700;
}

.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #1654A4, #0EA5E9);
}

.abcd-label {
    font-size: 13px;
    font-weight: 700;
    color: #475569;
    margin: 10px 0 8px 0;
}

div[data-testid="stVerticalBlock"] .abcd-wrap button {
    justify-content: flex-start !important;
    text-align: left !important;
    padding: 12px 16px !important;
    min-height: 48px !important;
    border-radius: 12px !important;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. SUPABASE BAĞLANTISI (KORUNDU)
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
# 4. SORU BANKASI (160 ÖZGÜN SORU — 8 KONU × 20 SORU)
# =========================================================

soru_bankasi = {"De / Da'nın Yazımı": [{'id': 'lgs_v3_deda_01',
                         'difficulty': 'Kolay',
                         'metin': 'Aşağıdaki sütun grafiğinde bir sınıftaki dört öğrencinin yazdığı '
                                  "cümlelerde 'de / da' bağlacını doğru kullanma sayıları gösterilmiştir. "
                                  'Grafikte en az doğru kullanım yapan öğrencinin kurduğu cümle hangisi '
                                  'olabilir?',
                         'secenekler': ['Bu konuyu sen de çok iyi anlamışsın.',
                                        'Bahçede oyun oynayan çocuklar neşeliydi.',
                                        'Filmde ki sahneleri bende çok beğendim.',
                                        'Yarın kütüphaneye ben de geleceğim.'],
                         'cevap': 'Filmde ki sahneleri bende çok beğendim.',
                         'aciklama': "Grafiğe göre en az doğru kullanım sayısı (2) Can'a aittir. 'bende' "
                                     "sözcüğündeki '-de' bağlaç olduğu için ayrı yazılmalıdır ('ben de'). "
                                     "Ayrıca 'filmde ki' ifadesinde sıfat yapan '-ki' bitişik yazılmalıdır "
                                     "('filmdeki'). Diğer seçeneklerde 'de/da' doğru kullanılmıştır.",
                         'tur': 'bar_chart',
                         'visual': {'type': 'bar_chart',
                                    'title': "Öğrencilerin Doğru 'De / Da' Kullanım Sayıları (5 Cümlede)",
                                    'xlabel': 'Öğrenci',
                                    'ylabel': 'Doğru Sayısı',
                                    'labels': ['Ayşe', 'Kerem', 'Can', 'Zeynep'],
                                    'values': [5, 4, 2, 5],
                                    'color': '#4F46E5'}},
                        {'id': 'lgs_v3_deda_02',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki okul duyuru afişinde numaralandırılmış bölümlerden hangisinde '
                                  "'de / da'nın yazımıyla ilgili bir yanlışlık yapılmıştır?",
                         'secenekler': ['I numaralı bölümde',
                                        'II numaralı bölümde',
                                        'III numaralı bölümde',
                                        'IV numaralı bölümde'],
                         'cevap': 'III numaralı bölümde',
                         'aciklama': "III numaralı bölümdeki 'etkinlikte' değil, bağlaç olan 'de' sözcüğü "
                                     "kastedilmektedir: 'Şenliğimize tüm velilerimiz de davetlidir.' Afişte "
                                     "'velilerimizde' biçiminde bitişik yazıldığı için yazım yanlışı vardır. "
                                     "I, II ve IV numaralı bölümlerde 'de/da' bulunma durumu eki olarak "
                                     'doğru bitişik yazılmıştır.',
                         'tur': 'poster',
                         'visual': {'type': 'poster',
                                    'title': 'BAHÇE ŞENLİĞİ DUYURUSU',
                                    'subtitle': 'Atatürk Ortaokulu',
                                    'lines': [('I', "Bahçede saat 10.00'da kermes açılışı yapılacaktır."),
                                              ('II', 'Müzik salonunda koro dinletisi düzenlenecektir.'),
                                              ('III', 'Bu güzel güne tüm velilerimizde davetlidir.'),
                                              ('IV',
                                               'Sınıfta hazırlanan projeler stantlarda sergilenecektir.')]}},
                        {'id': 'lgs_v3_deda_03',
                         'difficulty': 'Orta',
                         'metin': "Aşağıdaki tabloda dört cümledeki 'de / da' kullanımları ve cümleden "
                                  'çıkarıldıklarında anlamın bozulup bozulmadığı işaretlenmiştir. Tabloda '
                                  'hangi satırdaki işaretleme ve yazım değerlendirmesi birlikte DOĞRUDUR?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '2. satır',
                         'aciklama': "2. satırda 'Kitabı masada unuttum.' cümlesindeki '-da' çıkarıldığında "
                                     "'Kitabı masa unuttum.' olur, anlam bozulur; bu nedenle bulunma durum "
                                     'ekidir ve bitişik yazılmalıdır. Tabloda bu doğru eşleştirilmiştir.',
                         'tur': 'table',
                         'visual': {'type': 'table',
                                    'title': 'De / Da Test Tablosu',
                                    'headers': ['Satır', 'Cümle', 'Çıkarılınca Anlam', 'Tür / Kural'],
                                    'rows': [['1',
                                              'Sınavda ben de yüksek aldım.',
                                              'Bozulur',
                                              'Durum eki (bitişik)'],
                                             ['2',
                                              'Kitabı masada unuttum.',
                                              'Bozulur',
                                              'Durum eki (bitişik)'],
                                             ['3',
                                              'Hava soğuktu, rüzgâr da esiyordu.',
                                              'Bozulur',
                                              'Bağlaç (ayrı)'],
                                             ['4',
                                              'Defterimde güzel notlar var.',
                                              'Bozulmaz',
                                              'Bağlaç (ayrı)']]}},
                        {'id': 'lgs_v3_deda_04',
                         'difficulty': 'Orta',
                         'metin': 'Verilen karar şemasını izleyen bir öğrenci, "Bu geziye Ali\'de katılmak '
                                  'istiyor." cümlesindeki altı çizili bölüm için hangi sonuca ulaşmalıdır?',
                         'secenekler': ['Kesme işareti doğru kullanılmıştır, bitişik yazılmalıdır.',
                                        "Bağlaçtır, kesme işareti olmadan 'Ali de' biçiminde ayrı "
                                        'yazılmalıdır.',
                                        "Bulunma durum ekidir, 'Ali'de' biçiminde kalmalıdır.",
                                        "Sert ünsüz benzeşmesiyle 'Ali'te' biçiminde yazılmalıdır."],
                         'cevap': "Bağlaçtır, kesme işareti olmadan 'Ali de' biçiminde ayrı yazılmalıdır.",
                         'aciklama': "'de / da' bağlacı cümleden çıkarıldığında anlam bozulmaz ('Bu geziye "
                                     "Ali katılmak istiyor.'). Bağlaç olan 'de/da' hiçbir zaman kesme "
                                     "işaretiyle ayrılmaz ve özel addan sonra da ayrı yazılır: 'Ali de'.",
                         'tur': 'diagram',
                         'visual': {'type': 'diagram',
                                    'title': 'De / Da Yazım Karar Ağacı',
                                    'nodes': ["Adım 1: 'de/da'yı cümleden çıkar.",
                                              'Anlam BOZULURSA → Bulunma durumu ekidir (bitişik, -ta/-te '
                                              'olabilir).',
                                              'Anlam BOZULMAZSA → Bağlaçtır (ayrı, kesme işareti '
                                              'KULLANILMAZ, -ta/-te olmaz).']}},
                        {'id': 'lgs_v3_deda_05',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki mesajlaşma ekranında dört arkadaşın hafta sonu planı '
                                  "konuşulmaktadır. Mesajlarında 'de / da' yazım yanlışı yapan öğrencilerin "
                                  'tamamı hangi seçenekte verilmiştir?',
                         'secenekler': ['Yalnız Mert',
                                        'Mert ve Selin',
                                        'Selin ve Ece',
                                        'Mert, Selin ve Kaan'],
                         'cevap': 'Mert ve Selin',
                         'aciklama': "Mert 'Sinema da buluşalım.' derken bulunma durum eki olan '-da'yı ayrı "
                                     "yazmış (doğrusu: 'Sinemada'). Selin 'Bende bilet aldım.' derken bağlaç "
                                     "olan 'de'yi bitişik yazmış (doğrusu: 'Ben de'). Ece ve Kaan doğru "
                                     'kullanmıştır.',
                         'tur': 'chat',
                         'visual': {'type': 'chat',
                                    'title': 'Hafta Sonu Grubu',
                                    'messages': [('Mert', "Saat 14.00'te sinema da buluşalım mı?"),
                                                 ('Ece', 'Olur, ben de erkenden orada olurum.'),
                                                 ('Selin', 'Harika! Bende sizin için bilet aldım.'),
                                                 ('Kaan', 'Çantamda atıştırmalıklar da var.')]}},
                        {'id': 'lgs_v3_deda_06',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki kelime kartlarında dört farklı cümle parçası verilmiştir. Hangi '
                                  "renkli karttaki 'ta / te / da / de' kullanımı yanlıştır?",
                         'secenekler': ['Mavi kart', 'Yeşil kart', 'Turuncu kart', 'Mor kart'],
                         'cevap': 'Turuncu kart',
                         'aciklama': "Turuncu kartta 'Gidip te gelmemek var.' ifadesinde 'de/da' bağlacı "
                                     "ünsüz benzeşmesine uğratılarak 'te' biçiminde yazılamaz. Bağlaç her "
                                     "zaman 'de/da' olarak ayrı yazılır: 'Gidip de gelmemek var.'",
                         'tur': 'word_cards',
                         'visual': {'type': 'word_cards',
                                    'title': 'Yazım Kartları',
                                    'cards': [('Mavi', 'Sokakta sessizlik vardı.', 'Ek'),
                                              ('Yeşil', 'Söz verip de gelmedi.', 'Bağlaç'),
                                              ('Turuncu', 'Gidip te gelmemek var.', 'Bağlaç?'),
                                              ('Mor', 'Evde kimse kalmamış.', 'Ek')]}},
                        {'id': 'lgs_v3_deda_07',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki çizgi grafiği, bir öğrencinin 4 haftalık deneme sınavlarında '
                                  "'de/da' yazımından yaptığı hata sayısını göstermektedir. Hata sayısının "
                                  'bir önceki haftaya göre en fazla düştüğü haftada öğrencinin doğru yazdığı '
                                  'cümle hangisidir?',
                         'secenekler': ['Kalemini evde mi unutmuş?',
                                        'Elbette sende haklısın bu konuda.',
                                        'Kitap da en sevdiğim bölüm sonuydu.',
                                        'Ağaç ta iki küçük kuş ötüyordu.'],
                         'cevap': 'Kalemini evde mi unutmuş?',
                         'aciklama': 'Grafikte en büyük düşüş 2. haftadan 3. haftaya (6 → 2, 4 hata düşüşü) '
                                     "olmuştur. 3. haftada doğru yazdığı cümle 'Kalemini evde mi unutmuş?' "
                                     "cümlesidir; 'evde' bulunma ekidir ve bitişik yazılmıştır. Diğer "
                                     'seçeneklerde bağlaç/ek ayrımı hatalıdır.',
                         'tur': 'line_chart',
                         'visual': {'type': 'line_chart',
                                    'title': "Haftalara Göre 'De / Da' Hata Sayısı",
                                    'xlabel': 'Hafta',
                                    'ylabel': 'Hata Sayısı',
                                    'labels': ['1. Hafta', '2. Hafta', '3. Hafta', '4. Hafta'],
                                    'values': [5, 6, 2, 1],
                                    'color': '#0EA5E9'}},
                        {'id': 'lgs_v3_deda_08',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki zaman çizelgesinde bir yazarın gün içindeki etkinlik notları '
                                  "yer almaktadır. Hangi saatteki notta 'de / da' yazım yanlışı vardır?",
                         'secenekler': ['09.00', '12.30', '15.00', '19.45'],
                         'cevap': '15.00',
                         'aciklama': "15.00 notundaki 'Yazarın son romanın da karakterler derinleşiyor.' "
                                     "cümlesinde '-da' bulunma durum ekidir ve 'romanında' biçiminde bitişik "
                                     'yazılmalıdır. Diğer saatlerdeki kullanımlar doğrudur.',
                         'tur': 'timeline',
                         'visual': {'type': 'timeline',
                                    'title': 'Yazarın Günlük Çalışma Programı',
                                    'events': [('09.00', 'Çalışma odasında yeni taslağa başlandı.'),
                                               ('12.30', 'Öğle arasında notlar da gözden geçirildi.'),
                                               ('15.00', 'Yazarın son romanın da karakterler derinleşiyor.'),
                                               ('19.45', 'Akşam yürüyüşünde yeni fikirler belirdi.')]}},
                        {'id': 'lgs_v3_deda_09',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki tabloda dört öğrencinin kurduğu cümlelerdeki bağlaç ve durum '
                                  "eki olan 'de / da' sayıları karşılaştırılmıştır. Verilen 'Bütün sorunlar "
                                  "çözüldü, bütçe de arttı; ancak bu konuda okulda da toplantı yapılacak.' "
                                  'cümlesi hangi öğrencinin sütun değerleriyle birebir örtüşür?',
                         'secenekler': ['Deniz', 'Bora', 'Işık', 'Umut'],
                         'cevap': 'Işık',
                         'aciklama': "Verilen cümlede: 'bütçe de' (bağlaç), 'konuda' (ek), 'okulda' (ek), "
                                     "'da' (bağlaç). Toplamda 2 bağlaç ve 2 durum eki vardır. Tabloda 2 "
                                     "bağlaç, 2 durum eki değerine sahip öğrenci Işık'tır.",
                         'tur': 'table',
                         'visual': {'type': 'table',
                                    'title': "Cümledeki 'De / Da' Dağılım Tablosu",
                                    'headers': ['Öğrenci', 'Bağlaç Sayısı', 'Durum Eki Sayısı'],
                                    'rows': [['Deniz', '1', '3'],
                                             ['Bora', '3', '1'],
                                             ['Işık', '2', '2'],
                                             ['Umut', '1', '2']]}},
                        {'id': 'lgs_v3_deda_10',
                         'difficulty': 'Kolay',
                         'metin': 'Aşağıdaki takvimde Mayıs ayının dört günü işaretlenmiştir. Hangi '
                                  "tarihteki notta 'de / da' kuralına uyulmamıştır?",
                         'secenekler': ['3 Mayıs', '10 Mayıs', '17 Mayıs', '24 Mayıs'],
                         'cevap': '10 Mayıs',
                         'aciklama': "10 Mayıs notundaki 'Toplantı da sınıf başkanımız konuşacak.' "
                                     "cümlesinde '-da' bulunma durum ekidir; cümleden çıkarıldığında anlam "
                                     "bozulur. Dolayısıyla 'Toplantıda' biçiminde bitişik yazılmalıdır.",
                         'tur': 'calendar',
                         'visual': {'type': 'calendar',
                                    'title': 'Mayıs Ayı Etkinlik Takvimi',
                                    'month': 'Mayıs',
                                    'days': [('3', 'Bahçede fidan dikimi'),
                                             ('10', 'Toplantı da sunum var'),
                                             ('17', 'Sen de şiir okuyacaksın'),
                                             ('24', 'Salonda sergi açılışı')]}},
                        {'id': 'lgs_v3_deda_11',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki karşılaştırmalı sütun grafiğinde iki sınıfın (8/A ve 8/B) '
                                  "'bağlaç olan de/da' ve 'ek olan -de/-da' sorularındaki doğru sayıları "
                                  'verilmiştir. Hangi sınıf bağlaç sorularında daha başarılıdır ve bu bağlaç '
                                  'kuralına uygun örnek hangisidir?',
                         'secenekler': ["8/A — Ankara'da kar yağıyormuş.",
                                        '8/B — Yağmur da rüzgâr da şiddetini artırdı.',
                                        '8/A — Masada iki defter duruyordu.',
                                        '8/B — Okul da şenlik hazırlığı sürüyor.'],
                         'cevap': '8/B — Yağmur da rüzgâr da şiddetini artırdı.',
                         'aciklama': "Grafiğe göre bağlaç olan 'de/da' sorularında 8/B (18 doğru), 8/A'dan "
                                     "(14 doğru) daha başarılıdır. Bağlaç kuralına uygun örnek ise 'Yağmur "
                                     "da rüzgâr da şiddetini artırdı.' cümlesidir.",
                         'tur': 'grouped_bar',
                         'visual': {'type': 'grouped_bar',
                                    'title': '8/A ve 8/B Sınıflarının Doğru Sayıları',
                                    'labels': ['Bağlaç (de/da)', 'Durum Eki (-de/-da)'],
                                    'series1_name': '8/A',
                                    'series1': [14, 17],
                                    'series2_name': '8/B',
                                    'series2': [18, 15]}},
                        {'id': 'lgs_v3_deda_12',
                         'difficulty': 'Orta',
                         'metin': "Aşağıdaki numaralandırılmış metin parçasının hangi satırında 'de / da'nın "
                                  'yazımıyla ilgili hata yapılmıştır?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '4. satır',
                         'aciklama': "4. satırdaki 'Bu düşünceye bende tamamen katılıyorum.' cümlesinde 'de' "
                                     "bağlacı 'ben' zamirine bitişik yazılmıştır. Doğrusu 'ben de' "
                                     'olmalıdır.',
                         'tur': 'passage',
                         'visual': {'type': 'passage',
                                    'title': 'Okuma Parçası — Kitap Fuarı',
                                    'lines': ['1. Cumartesi sabahı erken saatlerde fuar alanına ulaştık.',
                                              '2. Girişte uzun bir kuyruk vardı ama herkes sabırla '
                                              'bekliyordu.',
                                              '3. Yazarın standında yeni kitaplar da okuyucularla '
                                              'buluşuyordu.',
                                              '4. Bu düşünceye bende tamamen katılıyorum, fuar harikaydı.']}},
                        {'id': 'lgs_v3_deda_13',
                         'difficulty': 'Zor',
                         'metin': "Aşağıdaki 'İki Farklı Anlam' tablosunda aynı sözcüğün hem ek hem bağlaç "
                                  'olarak kullanılması amaçlanmıştır. Hangi satırdaki cümle çiftinde yazım '
                                  'hatası vardır?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '3. satır',
                         'aciklama': "3. satırdaki ikinci cümlede 'Sende gel bizimle.' yazılmıştır. Burada "
                                     "'de' bağlaçtır ('Sen de gel bizimle.'). Bitişik yazıldığında "
                                     "'senden/senin üzerinde' anlamı katar; bu nedenle bağlaç kullanımı "
                                     'hatalıdır.',
                         'tur': 'table',
                         'visual': {'type': 'table',
                                    'title': 'Ek mi, Bağlaç mı? Karşılaştırma Tablosu',
                                    'headers': ['Satır', 'Durum Eki (-de/-da)', 'Bağlaç (de/da)'],
                                    'rows': [['1', 'Kalemim çantada kalmış.', 'Çanta da eskimeye başladı.'],
                                             ['2', 'Bende yedek silgi var.', 'Ben de sınava hazırım.'],
                                             ['3', 'Sende güzel anılarım var.', 'Sende gel bizimle.'],
                                             ['4', 'Bu konuda haklısın.', 'Bu konu da önemliydi.']]}},
                        {'id': 'lgs_v3_deda_14',
                         'difficulty': 'Orta',
                         'metin': 'Bir editörün aşağıdaki metin kontrol şemasında işaretlediği hatalı '
                                  'cümleyi düzeltmek için hangi değişiklik yapılmalıdır?',
                         'secenekler': ["'İzmir'de' sözcüğündeki kesme işareti kaldırılmalıdır.",
                                        "'kış ta' ifadesi 'kışta' olarak bitişik yazılmalıdır.",
                                        "'gelip de' ifadesi 'gelipde' olarak bitişik yazılmalıdır.",
                                        "'yolda' sözcüğü 'yol da' olarak ayrı yazılmalıdır."],
                         'cevap': "'kış ta' ifadesi 'kışta' olarak bitişik yazılmalıdır.",
                         'aciklama': "'İzmir'de kış ta bahar gibi geçer.' cümlesindeki 'kış ta' bağlaç "
                                     "olsaydı 'kış da' yazılırdı; ancak şemadaki düzeltme notuna göre "
                                     "bulunma/zaman anlamı taşıyan '-ta' eki bitişik yazılmalıdır: 'kışta'.",
                         'tur': 'diagram',
                         'visual': {'type': 'diagram',
                                    'title': 'Editör Kontrol Kartı',
                                    'nodes': ["Cümle: 'İzmir'de kış ta bahar gibi geçer, gelip de görmeyen "
                                              "bilmez.'",
                                              'Not: Zaman anlamı veren ekler bitişik yazılır ve '
                                              'sertleşebilir.',
                                              "Not: 'de/da' bağlacı ise her zaman ayrı yazılır."]}},
                        {'id': 'lgs_v3_deda_15',
                         'difficulty': 'Kolay',
                         'metin': 'Aşağıdaki sütun grafiğinde bir öğrencinin 4 günlük çalışma sırasında '
                                  "çözdüğü 'de/da' sorularındaki net sayıları verilmiştir. Öğrencinin en "
                                  'yüksek net yaptığı günün kural notu hangisi olabilir?',
                         'secenekler': ["Bağlaç olan 'de/da' kendinden önceki sözcüğe bitişik yazılır.",
                                        "Özel adlardan sonra gelen bağlaç 'de/da' kesme işaretiyle ayrılır.",
                                        "Bulunma durum eki '-de/-da', '-te/-ta' biçiminde sertleşebilir.",
                                        "Bağlaç olan 'de/da' cümleden çıkarıldığında anlam tamamen bozulur."],
                         'cevap': "Bulunma durum eki '-de/-da', '-te/-ta' biçiminde sertleşebilir.",
                         'aciklama': 'Grafikte en yüksek net 4. gündedir (19 net). Doğru kural ifadesi C '
                                     "seçeneğidir: bulunma durum eki olan '-de/-da' sert ünsüzden sonra "
                                     "'-te/-ta' biçiminde sertleşebilir (parkta, sınıfta, sepette).",
                         'tur': 'bar_chart',
                         'visual': {'type': 'bar_chart',
                                    'title': "Günlere Göre 'De / Da' Net Sayıları (20 Soru)",
                                    'xlabel': 'Gün',
                                    'ylabel': 'Net',
                                    'labels': ['1. Gün', '2. Gün', '3. Gün', '4. Gün'],
                                    'values': [12, 14, 16, 19],
                                    'color': '#10B981'}},
                        {'id': 'lgs_v3_deda_16',
                         'difficulty': 'Zor',
                         'metin': "Aşağıdaki gazete/duyuru kartında geçen cümlelerin hangisinde 'de / da' "
                                  'yazımıyla ilgili hata vardır?',
                         'secenekler': ['I numaralı başlıkta',
                                        'II numaralı haberde',
                                        'III numaralı duyuruda',
                                        'IV numaralı notta'],
                         'cevap': 'II numaralı haberde',
                         'aciklama': "II numaralı haberdeki 'Yeni kütüphane de binlerce kitap okuyucusunu "
                                     "bekliyor.' cümlesinde '-de' bulunma eki olup 'kütüphanede' biçiminde "
                                     'bitişik yazılmalıdır.',
                         'tur': 'poster',
                         'visual': {'type': 'poster',
                                    'title': 'OKUL BÜLTENİ',
                                    'subtitle': 'Güncel Haberler',
                                    'lines': [('I', 'Yıl sonunda sergi açılacak.'),
                                              ('II',
                                               'Yeni kütüphane de binlerce kitap okuyucusunu bekliyor.'),
                                              ('III', 'Satranç kulübüne 7. sınıflar da katılabilir.'),
                                              ('IV', 'Bahçede bulunan banklar yenilendi.')]}},
                        {'id': 'lgs_v3_deda_17',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki kelime kartlarını doğru eşleştirmek isteyen bir öğrenci, hangi '
                                  "kartı 'Bağlaç (Ayrı)' kutusuna atmalıdır?",
                         'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                         'cevap': 'Kart C',
                         'aciklama': "Kart C'deki 'Onlar da yarışmaya hazırlanıyor.' cümlesinde 'da' "
                                     "çıkarıldığında 'Onlar yarışmaya hazırlanıyor.' olur, anlam bozulmaz; "
                                     'bu nedenle bağlaçtır ve ayrı yazılır.',
                         'tur': 'word_cards',
                         'visual': {'type': 'word_cards',
                                    'title': 'Sınıflandırma Kartları',
                                    'cards': [('Kart A', 'Defterimde yıldız var.', '?'),
                                              ('Kart B', 'Sokakta çocuklar var.', '?'),
                                              ('Kart C', 'Onlar da hazırlanıyor.', '?'),
                                              ('Kart D', 'Cep telefonunda kayıtlı.', '?')]}},
                        {'id': 'lgs_v3_deda_18',
                         'difficulty': 'Zor',
                         'metin': "Aşağıdaki tabloda verilen 'de/da' kullanımlarından doğru olanlara (+), "
                                  'yanlış olanlara (-) verilmiştir. Tablodaki puanlama hatası hangi '
                                  'satırdadır?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '4. satır',
                         'aciklama': "4. satırdaki 'Otobüs te çok kalabalıktı.' cümlesinde 'de' bağlaçtır; "
                                     "hiçbir zaman '-te' şeklinde sertleşmez ve bitişik/ayrı fark etmeksizin "
                                     "'Otobüs de' yazılmalıdır. Bu nedenle işareti (+) değil (-) olmalıdır.",
                         'tur': 'table',
                         'visual': {'type': 'table',
                                    'title': 'De / Da Değerlendirme Anahtarı',
                                    'headers': ['Satır', 'Örnek Cümle', 'Verilen İşaret'],
                                    'rows': [['1', "Bursa'da hava güneşliydi.", '(+) Doğru'],
                                             ['2', "Bursa'da ki gibi değil.", '(-) Yanlış'],
                                             ['3', 'O da bizimle gelecekmiş.', '(+) Doğru'],
                                             ['4', 'Otobüs te çok kalabalıktı.', '(+) Doğru']]}},
                        {'id': 'lgs_v3_deda_19',
                         'difficulty': 'Orta',
                         'metin': "Aşağıdaki okuma parçasında numaralı sözcüklerin hangisinde 'de / da' "
                                  'yazım yanlışı vardır?',
                         'secenekler': ["1. satırdaki 'köşede'",
                                        "2. satırdaki 'yüzler de'",
                                        "3. satırdaki 'çocuklar da'",
                                        "4. satırdaki 'evinde'"],
                         'cevap': "2. satırdaki 'yüzler de'",
                         'aciklama': "2. satırdaki 'İnsanların yüzler de gülücükler açıyordu.' ifadesinde "
                                     "bulunma durum eki olan '-de' ayrı yazılmış; doğrusu 'yüzlerde' "
                                     'olmalıdır.',
                         'tur': 'passage',
                         'visual': {'type': 'passage',
                                    'title': 'Okuma Parçası — İlkbahar',
                                    'lines': ['1. Sokağın köşesinde açan erguvanlar herkesi büyüledi.',
                                              '2. Güneş yüzünü gösterince insanların yüzler de gülücükler '
                                              'açıyordu.',
                                              '3. Parka koşan çocuklar da baharın tadını çıkarıyordu.',
                                              '4. Kuşlar bile evinde durmak istemiyor gibiydi.']}},
                        {'id': 'lgs_v3_deda_20',
                         'difficulty': 'Zor',
                         'metin': "Aşağıdaki mesajlaşmada 'de/da' kuralını kusursuz uygulayan tek öğrenci "
                                  'kimdir?',
                         'secenekler': ['Eren', 'Defne', 'Tuna', 'Ela'],
                         'cevap': 'Ela',
                         'aciklama': "Eren 'sınıfta ki' ve 'sende' hataları; Defne 'masa da' hatası; Tuna "
                                     "'Ali'de' (bağlaç kesmeyle ayrılmaz) hatası yapmıştır. Ela ise hem "
                                     "'evde' (durum eki) hem 'ben de' (bağlaç) kullanımlarını doğru "
                                     'yapmıştır.',
                         'tur': 'chat',
                         'visual': {'type': 'chat',
                                    'title': '8. Sınıf Çalışma Grubu',
                                    'messages': [('Eren', 'Notları sende unutmuşum, yarın getir.'),
                                                 ('Defne', 'Masa da bırakmıştım, hemen bakıyorum.'),
                                                 ('Tuna', "Bu soruyu Ali'de çözememiş."),
                                                 ('Ela', 'Merak etmeyin, evde ben de tekrar çözerim.')]}}],
 "Ki'nin Yazımı": [{'id': 'lgs_v3_ki_01',
                    'difficulty': 'Kolay',
                    'metin': "Aşağıdaki sütun grafiğinde bir sınıftaki öğrencilerin '-ler' testiyle 'ki'nin "
                             'yazımını doğru bulma sayıları verilmiştir. En başarılı öğrencinin kullandığı '
                             'cümle hangisi olabilir?',
                    'secenekler': ['Sınıf ta ki öğrenciler sessizce okuyor.',
                                   'Öyle güzel konuştu ki herkes alkışladı.',
                                   'Belli ki yarında hava soğuk olacak.',
                                   'Evde ki hesap çarşıya uymaz.'],
                    'cevap': 'Öyle güzel konuştu ki herkes alkışladı.',
                    'aciklama': "Bağlaç olan 'ki' ayrı yazılır ('konuştu ki'). Diğer seçeneklerde sıfat "
                                "yapan '-ki' ayrı yazılmış veya 'de' bağlacı bitişik yazılmıştır "
                                "('sınıftaki', 'yarın da', 'evdeki').",
                    'tur': 'bar_chart',
                    'visual': {'type': 'bar_chart',
                               'title': "Öğrencilerin 'Ki' Testi Doğru Sayıları (10 Soruda)",
                               'xlabel': 'Öğrenci',
                               'ylabel': 'Doğru',
                               'labels': ['Nisa', 'Emir', 'Lale', 'Ozan'],
                               'values': [9, 6, 7, 5],
                               'color': '#7C3AED'}},
                   {'id': 'lgs_v3_ki_02',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki tabloda 'SOMBAHÇEM' (kalıplaşmış bitişik yazılan 'ki'ler) hatırlatma "
                             'kodu verilmiştir. Tabloda soru işareti (?) ile gösterilen boşluğa hangi sözcük '
                             'getirilmelidir?',
                    'secenekler': ['Hâlbuki', 'Halbu ki', 'Dünki', 'Madem ki'],
                    'cevap': 'Hâlbuki',
                    'aciklama': "Bağlaç olduğu hâlde kalıplaşarak bitişik yazılan sözcükler 'sanki, oysaki, "
                                "mademki, belki, hâlbuki, çünkü, meğerki, illaki' şeklindedir. Dolayısıyla "
                                "'?' yerine 'Hâlbuki' gelmelidir.",
                    'tur': 'table',
                    'visual': {'type': 'table',
                               'title': "Kalıplaşmış Bitişik 'Ki' Tablosu",
                               'headers': ['Harf', 'Sözcük', 'Yazım Durumu'],
                               'rows': [['S', 'Sanki', 'Bitişik'],
                                        ['O', 'Oysaki', 'Bitişik'],
                                        ['M', 'Mademki', 'Bitişik'],
                                        ['B', 'Belki', 'Bitişik'],
                                        ['H', '?', 'Bitişik']]}},
                   {'id': 'lgs_v3_ki_03',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki şemaya göre 'Bahçedeki çiçekler solmuş.' ve 'Anladım ki bu iş zor.' "
                             "cümlelerindeki 'ki'lerin türü sırasıyla nedir?",
                    'secenekler': ['Bağlaç — İlgi zamiri',
                                   'Sıfat yapan ek — Bağlaç',
                                   'İlgi zamiri — Sıfat yapan ek',
                                   'Sıfat yapan ek — İlgi zamiri'],
                    'cevap': 'Sıfat yapan ek — Bağlaç',
                    'aciklama': "'Bahçedeki çiçekler' ifadesinde '-ki' yer bildirip 'çiçekler' adını "
                                "nitelediği için sıfat yapan ektir (bitişik). 'Anladım ki' ifadesinde iki "
                                'yargıyı bağladığı için bağlaçtır (ayrı).',
                    'tur': 'diagram',
                    'visual': {'type': 'diagram',
                               'title': "Ki'nin Üç Görevi Şeması",
                               'nodes': ['1. Sıfat yapan -ki: İsmi niteler, bitişik yazılır (masadaki '
                                         'kitap).',
                                         '2. İlgi zamiri -ki: İsmin yerini tutar, bitişik yazılır (benimki '
                                         'yeni).',
                                         '3. Bağlaç ki: Cümleleri/yargıları bağlar, ayrı yazılır (duydum ki '
                                         'gelmiş).']}},
                   {'id': 'lgs_v3_ki_04',
                    'difficulty': 'Zor',
                    'metin': "Aşağıdaki duyuru panosunda numaralı cümlelerin hangisinde 'ki'nin yazımıyla "
                             'ilgili bir yanlışlık yapılmıştır?',
                    'secenekler': ['I', 'II', 'III', 'IV'],
                    'cevap': 'II',
                    'aciklama': "II numaralı cümlede 'Unutmayınki düzenli çalışma başarı getirir.' "
                                "ifadesinde 'ki' bağlacı 'unutmayın' fiiline bitişik yazılmıştır. Doğrusu "
                                "'Unutmayın ki' olmalıdır.",
                    'tur': 'poster',
                    'visual': {'type': 'poster',
                               'title': 'REHBERLİK SERVİSİ PANOSU',
                               'subtitle': 'Sınav Haftası Hatırlatmaları',
                               'lines': [('I', 'Masadaki deneme kitapçığını sıranıza bırakın.'),
                                         ('II', 'Unutmayınki düzenli çalışma başarı getirir.'),
                                         ('III', 'Seninki kadar temiz bir defter görmedim.'),
                                         ('IV', 'Oysaki bu konuyu geçen hafta tekrar etmiştik.')]}},
                   {'id': 'lgs_v3_ki_05',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki çizgi grafiği, bir öğrencinin 4 denemede 'ki'nin yazımından yaptığı "
                             'doğru sayısını göstermektedir. Öğrencinin bir önceki denemeye göre gerilediği '
                             'tek deneme hangisidir ve o denemede yanlış yaptığı soru hangisi olabilir?',
                    'secenekler': ["3. deneme — 'Dünkü yağmur çok şiddetliydi.'",
                                   "3. deneme — 'Sanırım ki yarın buluşamayacağız.'",
                                   "3. deneme — 'Bildiğim kadarıyla oysa ki gelmişti.'",
                                   "4. deneme — 'Duvarlardaki tablolar yenilendi.'"],
                    'cevap': "3. deneme — 'Bildiğim kadarıyla oysa ki gelmişti.'",
                    'aciklama': 'Grafiğe göre öğrencinin puanının düştüğü tek deneme 3. denemedir (8 → 5). '
                                "'oysaki' kalıplaşmış bitişik yazılan bir bağlaçtır; 'oysa ki' yazımı "
                                'yanlıştır.',
                    'tur': 'line_chart',
                    'visual': {'type': 'line_chart',
                               'title': "Denemelere Göre 'Ki' Konusu Doğru Sayıları",
                               'xlabel': 'Deneme',
                               'ylabel': 'Doğru Sayısı',
                               'labels': ['1. Deneme', '2. Deneme', '3. Deneme', '4. Deneme'],
                               'values': [6, 8, 5, 9],
                               'color': '#EC4899'}},
                   {'id': 'lgs_v3_ki_06',
                    'difficulty': 'Kolay',
                    'metin': "Aşağıdaki kelime kartlarından hangisinde '-ler' eki getirildiğinde anlam "
                             "bozulmaz (yani 'ki' bitişik yazılmalıdır)?",
                    'secenekler': ['Kart 1', 'Kart 2', 'Kart 3', 'Kart 4'],
                    'cevap': 'Kart 3',
                    'aciklama': "Kart 3'teki 'Seninki' sözcüğüne '-ler' eklendiğinde 'Seninkiler' olur ve "
                                "anlamlıdır (ilgi zamiri). Diğer kartlardaki 'ki'ler bağlaçtır ve '-ler' "
                                'eklendiğinde anlamsız olur (gördümler, erkenkiler vb.).',
                    'tur': 'word_cards',
                    'visual': {'type': 'word_cards',
                               'title': "'-ler' Pratik Test Kartları",
                               'cards': [('Kart 1', 'Gördüm ki gelmiş.', 'Bağlaç'),
                                         ('Kart 2', 'Erken çık ki yetiş.', 'Bağlaç'),
                                         ('Kart 3', 'Senin ki çok hızlı.', 'İlgi Zamiri?'),
                                         ('Kart 4', 'Dedi ki okuyacağım.', 'Bağlaç')]}},
                   {'id': 'lgs_v3_ki_07',
                    'difficulty': 'Zor',
                    'metin': "Aşağıdaki mesajlaşmada hangi öğrencinin kullandığı 'ki' sözcüğü yazım yanlışı "
                             'içermektedir?',
                    'secenekler': ['Kaan', 'Beril', 'Sarp', 'Sude'],
                    'cevap': 'Sarp',
                    'aciklama': "Sarp'ın mesajındaki 'Sınıfda ki harita yırtılmış.' ifadesinde hem '-da' eki "
                                "'-ta' olmalı hem de sıfat yapan '-ki' bitişik yazılmalıdır: 'Sınıftaki'. "
                                "Diğer öğrenciler 'ki'yi doğru yazmıştır.",
                    'tur': 'chat',
                    'visual': {'type': 'chat',
                               'title': 'Sosyal Bilgiler Grubu',
                               'messages': [('Kaan', 'Meğerki haritayı dün rüzgâr uçurmuş.'),
                                            ('Beril', 'Benimki evde kaldı, yarın getiririm.'),
                                            ('Sarp', 'Sınıfda ki harita yırtılmış haberiniz var mı?'),
                                            ('Sude', 'Öyle şaşırdım ki ne diyeceğimi bilemedim.')]}},
                   {'id': 'lgs_v3_ki_08',
                    'difficulty': 'Orta',
                    'metin': 'Aşağıdaki zaman çizelgesinde bir öğrencinin gün içindeki etkinlikleri '
                             "yazılmıştır. Hangi saatin açıklamasında 'ki'nin yazımı yanlıştır?",
                    'secenekler': ['08.00', '13.00', '17.30', '21.00'],
                    'cevap': '13.00',
                    'aciklama': "13.00 notundaki 'Madem ki vakit var, tekrar yapalım.' ifadesinde 'mademki' "
                                'kalıplaşmış bir bağlaçtır ve her zaman bitişik yazılır.',
                    'tur': 'timeline',
                    'visual': {'type': 'timeline',
                               'title': 'Öğrencinin Ders Çalışma Planı',
                               'events': [('08.00', 'Sabahki yürüyüş çok iyi geldi.'),
                                          ('13.00', 'Madem ki vakit var, tekrar yapalım.'),
                                          ('17.30', 'Anladım ki bu konu oldukça kolaymış.'),
                                          ('21.00', 'Akşamki denemeden yüksek puan aldım.')]}},
                   {'id': 'lgs_v3_ki_09',
                    'difficulty': 'Zor',
                    'metin': 'Aşağıdaki karşılaştırmalı sütun grafiğinde iki grubun (Kırmızı Takım ve Mavi '
                             "Takım) 'Ki' yarışmasındaki puanları verilmiştir. Grafikte bağlaç olan 'ki' "
                             'kategorisinde kazanan takımın örnek cümlesi hangisidir?',
                    'secenekler': ['Kırmızı — Masadaki kalem kırmızıydı.',
                                   'Mavi — Öyle yorgundum ki hemen uyudum.',
                                   'Kırmızı — Dünkü yağmur yolları ıslattı.',
                                   'Mavi — Bizimki yine en öne oturdu.'],
                    'cevap': 'Mavi — Öyle yorgundum ki hemen uyudum.',
                    'aciklama': "Grafikte 'Bağlaç olan ki' sütununda Mavi Takım (20 puan) Kırmızı Takım'dan "
                                "(15 puan) öndedir. Bağlaç 'ki' örneği ise 'Öyle yorgundum ki hemen uyudum.' "
                                'cümlesidir.',
                    'tur': 'grouped_bar',
                    'visual': {'type': 'grouped_bar',
                               'title': "Takımların 'Ki' Yarışması Puanları",
                               'labels': ['Sıfat Yapan -ki', 'İlgi Zamiri -ki', 'Bağlaç ki'],
                               'series1_name': 'Kırmızı',
                               'series1': [18, 16, 15],
                               'series2_name': 'Mavi',
                               'series2': [14, 15, 20]}},
                   {'id': 'lgs_v3_ki_10',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki okuma parçasının hangi satırında 'ki'nin yazımıyla ilgili hata "
                             'yapılmıştır?',
                    'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                    'cevap': '3. satır',
                    'aciklama': "3. satırdaki 'Eski köydeki evlerin damı çok güzeldi ama yarın ki gezi iptal "
                                "oldu.' cümlesinde zaman anlamı veren sıfat yapan '-ki' bitişik "
                                "yazılmalıdır: 'yarınki'.",
                    'tur': 'passage',
                    'visual': {'type': 'passage',
                               'title': 'Okuma Parçası — Köy Gezisi',
                               'lines': ['1. Dünkü yağmurdan sonra toprak mis gibi kokuyordu.',
                                         '2. Uzaktaki dağların tepesinde hâlâ ince bir sis vardı.',
                                         '3. Çok heyecanlıydık ama yarın ki gezi yağıştan iptal oldu.',
                                         '4. İnanıyorum ki önümüzdeki hafta mutlaka gideceğiz.']}},
                   {'id': 'lgs_v3_ki_11',
                    'difficulty': 'Kolay',
                    'metin': 'Aşağıdaki takvimde dört sınav notu bulunmaktadır. Hangi gündeki notta yazım '
                             'yanlışı vardır?',
                    'secenekler': ['5 Nisan', '12 Nisan', '19 Nisan', '26 Nisan'],
                    'cevap': '26 Nisan',
                    'aciklama': "26 Nisan notundaki 'Bel ki yarın açıklanır.' ifadesinde 'belki' kalıplaşmış "
                                'bir bağlaçtır ve her zaman bitişik yazılır.',
                    'tur': 'calendar',
                    'visual': {'type': 'calendar',
                               'title': 'Nisan Ayı Sınav Takvimi',
                               'month': 'Nisan',
                               'days': [('5', 'Bugünkü ders ertelendi'),
                                        ('12', 'Dünkü konular tekrarlandı'),
                                        ('19', 'Belli ki sınav kolaymış'),
                                        ('26', 'Bel ki yarın açıklanır')]}},
                   {'id': 'lgs_v3_ki_12',
                    'difficulty': 'Zor',
                    'metin': "Aşağıdaki tabloda dört öğrencinin yazdığı cümlelerin hangisinde 'ki' ünlü "
                             "uyumuna uyarak '-kü' biçiminde doğru kullanılmıştır?",
                    'secenekler': ['1. öğrenci', '2. öğrenci', '3. öğrenci', '4. öğrenci'],
                    'cevap': '1. öğrenci',
                    'aciklama': "Türkçede '-ki' eki yalnızca 'dünkü' ve 'bugünkü' sözcüklerinde küçük ünlü "
                                "uyumuna uyarak '-kü' biçiminde yazılır. 'Öylekü', 'sankü' ve 'belkü' yanlış "
                                'kullanımlardır.',
                    'tur': 'table',
                    'visual': {'type': 'table',
                               'title': "'-ki / -kü' Kullanım Tablosu",
                               'headers': ['Öğrenci', 'Cümle'],
                               'rows': [['1. öğrenci', 'Bugünkü toplantı çok verimli geçti.'],
                                        ['2. öğrenci', 'Öylekü şaşırdım, konuşamadım.'],
                                        ['3. öğrenci', 'Sankü beni hiç duymadı.'],
                                        ['4. öğrenci', 'Belkü yarın gelirler.']]}},
                   {'id': 'lgs_v3_ki_13',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki tabloda verilen 'ki'lerin hangisinin karşısında yazılan tür/görev "
                             'bilgisi YANLIŞTIR?',
                    'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                    'cevap': '2. satır',
                    'aciklama': "2. satırdaki 'Duydum ki sınavdan yüz almışsın.' cümlesinde 'ki' sıfat yapan "
                                'ek değil, iki cümleyi birbirine bağlayan bağlaçtır (ayrı yazılır).',
                    'tur': 'table',
                    'visual': {'type': 'table',
                               'title': "Ki'nin Görevleri Tablosu",
                               'headers': ['Satır', 'Cümle', 'Verilen Görev'],
                               'rows': [['1', 'Masadaki vazo kırıldı.', 'Sıfat yapan -ki'],
                                        ['2', 'Duydum ki sınavdan yüz almışsın.', 'Sıfat yapan -ki'],
                                        ['3', 'Bizimki yine uyuyakaldı.', 'İlgi zamiri -ki'],
                                        ['4', 'Hâlbuki ona söylemiştim.', 'Kalıplaşmış bağlaç']]}},
                   {'id': 'lgs_v3_ki_14',
                    'difficulty': 'Zor',
                    'metin': "Aşağıdaki sütun grafiğinde bir sınıftaki 40 öğrencinin 'ki'nin yazımıyla "
                             'ilgili yanlış bildiği kurallar gösterilmiştir. En çok karıştırılan kuralın '
                             'doğru örneği hangisidir?',
                    'secenekler': ['Sanki bizi görmemiş gibi geçti.',
                                   'Öyle güzel bir şiirki herkes etkilendi.',
                                   'Köydeki evler hâlâ sağlam duruyor.',
                                   'Arabanın ki daha yeni model.'],
                    'cevap': 'Sanki bizi görmemiş gibi geçti.',
                    'aciklama': "Grafiğe göre en çok karıştırılan kural (18 öğrenci) 'Kalıplaşmış ki'ler' "
                                "konusudur. Doğru bitişik yazım örneği 'Sanki bizi görmemiş gibi geçti.' "
                                'cümlesidir.',
                    'tur': 'bar_chart',
                    'visual': {'type': 'bar_chart',
                               'title': "En Çok Karıştırılan 'Ki' Kuralları (Öğrenci Sayısı)",
                               'xlabel': 'Kural Türü',
                               'ylabel': 'Öğrenci',
                               'labels': ['Sıfat -ki', 'İlgi Zamiri', 'Kalıplaşmış', 'Bağlaç ki'],
                               'values': [7, 9, 18, 6],
                               'color': '#F59E0B'}},
                   {'id': 'lgs_v3_ki_15',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki afişte altı çizili olmayan ancak yazım yanlışı bulunan kaç tane 'ki' "
                             'kullanımı vardır?',
                    'secenekler': ['1', '2', '3', '4'],
                    'cevap': '2',
                    'aciklama': "I: 'duvar da ki' (duvardaki) — 1. hata. III: 'illaki' doğru. II: 'Madem ki' "
                                "(Mademki) — 2. hata. IV: 'seninki' doğru. Toplam 2 yazım yanlışı vardır.",
                    'tur': 'poster',
                    'visual': {'type': 'poster',
                               'title': 'KÜTÜPHANE KURALLARI',
                               'subtitle': 'Lütfen Dikkatle Okuyunuz',
                               'lines': [('I', 'Duvar da ki afişlere zarar vermeyiniz.'),
                                         ('II', 'Madem ki geldiniz, sessizce okuyunuz.'),
                                         ('III', 'Kitapları illaki yerine koyunuz.'),
                                         ('IV', 'Seninki kadar düzenli bir raf yok.')]}},
                   {'id': 'lgs_v3_ki_16',
                    'difficulty': 'Kolay',
                    'metin': "Aşağıdaki kelime kartlarının hangisinde 'ki' bağlacı şüphe veya pekiştirme "
                             'anlamı katarak doğru yazılmıştır?',
                    'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                    'cevap': 'Kart A',
                    'aciklama': "Kart A'daki 'Acaba geldi mi ki?' cümlesinde 'ki' bağlacı şüphe/merak anlamı "
                                'katarak doğru biçimde ayrı yazılmıştır. Diğer kartlarda sıfat yapan/ilgi '
                                'zamiri veya kalıplaşmış bağlaç yanlış yazılmıştır.',
                    'tur': 'word_cards',
                    'visual': {'type': 'word_cards',
                               'title': 'Anlam ve Yazım Kartları',
                               'cards': [('Kart A', 'Acaba geldi mi ki?', 'Şüphe'),
                                         ('Kart B', 'Çün kü hastaydı.', 'Neden'),
                                         ('Kart C', 'Dün ki maç güzeldi.', 'Zaman'),
                                         ('Kart D', 'Onun ki daha büyük.', 'İlgi')]}},
                   {'id': 'lgs_v3_ki_17',
                    'difficulty': 'Zor',
                    'metin': "Aşağıdaki şemada verilen kuralı uygulayan bir öğrenci, hangi cümlede 'ki'yi "
                             'bitişik yazmalıdır?',
                    'secenekler': ['Gözlüğünü kaybetmiş, öyle … göremedi.',
                                   'Öyle hızlı koştu … kimse yetişemedi.',
                                   'Beni dinlemedin, oysa … uyarmıştım.',
                                   'Korkarım … yağmur yağacak.'],
                    'cevap': 'Beni dinlemedin, oysa … uyarmıştım.',
                    'aciklama': 'Şemada kalıplaşmış bitişik bağlaçlar (SIMBOHÇAM/SOMBAHÇEM) '
                                "hatırlatılmaktadır. 'oysa + ki' = 'oysaki' bitişik yazılır. Diğer "
                                "seçeneklerde bağlaç 'ki' ayrı yazılır.",
                    'tur': 'diagram',
                    'visual': {'type': 'diagram',
                               'title': 'Kalıplaşmış Bağlaç Kontrolü',
                               'nodes': ["Soru: Cümledeki 'ki' bağlacı şu grupta mı?",
                                         'sanki - illaki - mademki - belki - oysaki - hâlbuki - çünkü - '
                                         'meğerki',
                                         'EVET ise → BİTİŞİK yaz | HAYIR ise → AYRI yaz']}},
                   {'id': 'lgs_v3_ki_18',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki okuma parçasındaki numaralı cümlelerin hangisinde 'ki' ilgi zamiri "
                             'olarak kullanılmış ve doğru yazılmıştır?',
                    'secenekler': ['1. cümle', '2. cümle', '3. cümle', '4. cümle'],
                    'cevap': '3. cümle',
                    'aciklama': "3. cümledeki 'Benimki masada kalmış.' sözcüğündeki '-ki', 'kalem/çanta' "
                                'gibi bir ismin yerini tutan ilgi zamiridir ve doğru bitişik yazılmıştır.',
                    'tur': 'passage',
                    'visual': {'type': 'passage',
                               'title': 'Okuma Parçası — Kırtasiye Alışverişi',
                               'lines': ['1. Öyle kalabalıktı ki içeri girmekte zorlandık.',
                                         '2. Raftaki renkli kalemler herkesin ilgisini çekiyordu.',
                                         '3. Arkadaşım kendi kalemini aldı, benimki masada kalmış.',
                                         '4. Çünkü aceleyle çıkarken almayı unutmuşum.']}},
                   {'id': 'lgs_v3_ki_19',
                    'difficulty': 'Zor',
                    'metin': "Aşağıdaki tabloda dört cümledeki 'ki' sayısı ve doğru yazım sayısı "
                             "verilmiştir. Verilen 'Kırtasiyedeki defterler pahalıymış, meğerki indirim "
                             "dünküymüş; bizde ki para yetmedi.' cümlesi hangi satıra aittir?",
                    'secenekler': ['A', 'B', 'C', 'D'],
                    'cevap': 'B',
                    'aciklama': "Cümlede toplam 4 adet 'ki/-kü' kullanımı vardır: 'Kırtasiyedeki' (doğru), "
                                "'meğerki' (doğru), 'dünküymüş' (doğru) ve 'bizde ki' (yanlış, doğrusu "
                                "'bizdeki'). Toplam 4 kullanım ve 3 doğru ile B satırına aittir.",
                    'tur': 'table',
                    'visual': {'type': 'table',
                               'title': 'Cümle Analiz Tablosu',
                               'headers': ['Satır', "Toplam 'ki / kü' Sayısı", 'Doğru Yazılan Sayısı'],
                               'rows': [['A', '3', '3'], ['B', '4', '3'], ['C', '4', '2'], ['D', '3', '2']]}},
                   {'id': 'lgs_v3_ki_20',
                    'difficulty': 'Orta',
                    'metin': "Aşağıdaki çizgi grafiğinde dört sınıfın 'Ki'nin Yazımı' konusundaki başarı "
                             'yüzdeleri gösterilmiştir. En yüksek ve en düşük başarı arasındaki fark kaçtır?',
                    'secenekler': ['15', '20', '25', '30'],
                    'cevap': '25',
                    'aciklama': 'Grafiğe göre en yüksek başarı %90 (8/D), en düşük başarı %65 (8/B). Aradaki '
                                "fark 90 - 65 = 25'tir.",
                    'tur': 'line_chart',
                    'visual': {'type': 'line_chart',
                               'title': "Sınıfların 'Ki'nin Yazımı' Başarı Yüzdeleri",
                               'xlabel': 'Sınıf',
                               'ylabel': 'Başarı (%)',
                               'labels': ['8/A', '8/B', '8/C', '8/D'],
                               'values': [75, 65, 80, 90],
                               'color': '#06B6D4'}}],
 'Mi Soru Ekinin Yazımı': [{'id': 'lgs_v3_mi_01',
                            'difficulty': 'Kolay',
                            'metin': "Aşağıdaki sütun grafiğinde bir sınıftaki öğrencilerin 'mi' soru ekiyle "
                                     'ilgili doğru cevap sayıları verilmiştir. En yüksek puanı alan '
                                     'öğrencinin yazdığı cümle hangisi olabilir?',
                            'secenekler': ['Yarın ki maça sende gelecek misin?',
                                           'Bu kitabı dün mü bitirdin?',
                                           'Beni duyuyormusun?',
                                           'Ödevini yapmış mı sın?'],
                            'cevap': 'Bu kitabı dün mü bitirdin?',
                            'aciklama': "Soru eki 'mı / mi / mu / mü' kendinden önceki sözcükten ayrı, "
                                        "kendinden sonraki eklerle ise bitişik yazılır. 'dün mü' doğru "
                                        "kullanımdır; diğer seçeneklerde 'gelecek misin' olsa da 'yarın ki' "
                                        "ve 'sende' hatalıdır, 'duyuyormusun' bitişik, 'yapmış mı sın' ek "
                                        'ayrı yazıldığı için yanlıştır.',
                            'tur': 'bar_chart',
                            'visual': {'type': 'bar_chart',
                                       'title': "Öğrencilerin 'Mi' Testi Doğru Sayıları (10 Soruda)",
                                       'xlabel': 'Öğrenci',
                                       'ylabel': 'Doğru',
                                       'labels': ['Arda', 'Duru', 'Efe', 'Maya'],
                                       'values': [6, 9, 5, 7],
                                       'color': '#2563EB'}},
                           {'id': 'lgs_v3_mi_02',
                            'difficulty': 'Orta',
                            'metin': 'Aşağıdaki okul afişindeki numaralı satırların hangisinde soru ekinin '
                                     'yazımıyla ilgili hata yapılmıştır?',
                            'secenekler': ['I numaralı satır',
                                           'II numaralı satır',
                                           'III numaralı satır',
                                           'IV numaralı satır'],
                            'cevap': 'III numaralı satır',
                            'aciklama': "III numaralı satırdaki 'Kayıt olmak istiyormusunuz?' ifadesinde "
                                        "soru eki '-mu-' fiile bitişik yazılmıştır. Doğrusu 'istiyor "
                                        "musunuz?' olmalıdır.",
                            'tur': 'poster',
                            'visual': {'type': 'poster',
                                       'title': 'MÜZİK KULÜBÜ KAYITLARI',
                                       'subtitle': 'Yeni Dönem Başlıyor',
                                       'lines': [('I', 'Gitar veya piyano çalmayı seviyor musun?'),
                                                 ('II', 'Güzel mi güzel şarkılar söyleyeceğiz.'),
                                                 ('III', 'Hemen kayıt olmak istiyormusunuz?'),
                                                 ('IV', 'Başvurunuzu cuma gününe kadar getirdiniz mi?')]}},
                           {'id': 'lgs_v3_mi_03',
                            'difficulty': 'Orta',
                            'metin': 'Verilen karar şemasına göre "Ders bitti mi bahçeye çıkarız." '
                                     "cümlesindeki 'mi' eki için hangi bilgi doğrudur?",
                            'secenekler': ['Soru anlamı taşımadığı için bitişik yazılmalıdır.',
                                           'Zaman anlamı kattığı hâlde her zaman ayrı yazılır.',
                                           'Ünlü uyumuna uymadığı için yanlış kullanılmıştır.',
                                           'Kendinden sonra gelen sözcüğe bitişik yazılmalıdır.'],
                            'cevap': 'Zaman anlamı kattığı hâlde her zaman ayrı yazılır.',
                            'aciklama': "'mı / mi / mu / mü' eki soru anlamı dışında zaman ('bitti mi' = "
                                        "bitince) veya pekiştirme ('güzel mi güzel') anlamı katsa da her "
                                        'zaman ayrı yazılır.',
                            'tur': 'diagram',
                            'visual': {'type': 'diagram',
                                       'title': 'Mi Ekinin Farklı Görevleri',
                                       'nodes': ['Soru anlamı: Geliyor musun? → AYRI',
                                                 'Zaman anlamı: Akşam oldu mu eve döneriz. → AYRI',
                                                 'Pekiştirme anlamı: Şirin mi şirin bir kedi. → AYRI']}},
                           {'id': 'lgs_v3_mi_04',
                            'difficulty': 'Zor',
                            'metin': "Aşağıdaki mesajlaşmada 'mi' soru ekinin yazımında hata yapan "
                                     'öğrencilerin tamamı hangi seçenekte verilmiştir?',
                            'secenekler': ['Yalnız Ali',
                                           'Ali ve Zeynep',
                                           'Zeynep ve Barış',
                                           'Ali, Zeynep ve Barış'],
                            'cevap': 'Ali ve Zeynep',
                            'aciklama': "Ali 'gidiyormuyuz?' (doğrusu: 'gidiyor muyuz?') ve Zeynep 'hazır mı "
                                        "sınız?' (doğrusu: 'hazır mısınız?') yazarak hata yapmıştır. Barış "
                                        "'doğru mu' ve Melis 'unutmuş muydun?' ile doğru yazmıştır.",
                            'tur': 'chat',
                            'visual': {'type': 'chat',
                                       'title': 'Gezi Grubu',
                                       'messages': [('Ali', 'Yarın sabah kesin gidiyormuyuz?'),
                                                    ('Barış', "Evet, saat 08.00'de buluşuyoruz, doğru mu?"),
                                                    ('Zeynep', 'Çantalarınızı hazırlamaya hazır mı sınız?'),
                                                    ('Melis', 'Şapkanı almayı unutmuş muydun?')]}},
                           {'id': 'lgs_v3_mi_05',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki tabloda dört cümledeki 'mı/mi/mu/mü' kullanımları "
                                     'verilmiştir. Hangi satırdaki cümlede hem yazım doğrudur hem de ek '
                                     'pekiştirme anlamı katmıştır?',
                            'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                            'cevap': '2. satır',
                            'aciklama': "2. satırdaki 'Sıcak mı sıcak bir çorba içtik.' cümlesinde 'mı' "
                                        "pekiştirme anlamı katmış ve doğru olarak ayrı yazılmıştır. 1'de "
                                        "soru, 3'te soru, 4'te ise yazım yanlışı ('çaldımı') vardır.",
                            'tur': 'table',
                            'visual': {'type': 'table',
                                       'title': 'Mi Ekinin Kullanım Tablosu',
                                       'headers': ['Satır', 'Cümle', 'Katkı'],
                                       'rows': [['1', 'Beni gerçekten dinliyor musun?', 'Soru'],
                                                ['2', 'Sıcak mı sıcak bir çorba içtik.', 'Pekiştirme'],
                                                ['3', 'Kargo geldi mi?', 'Zaman'],
                                                ['4', 'Zil çaldımı sınıfa gireriz.', 'Zaman']]}},
                           {'id': 'lgs_v3_mi_06',
                            'difficulty': 'Kolay',
                            'metin': "Aşağıdaki kelime kartlarından hangisinde 'mı / mi / mu / mü' eki "
                                     'yanlış yazılmıştır?',
                            'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                            'cevap': 'Kart D',
                            'aciklama': "Kart D'deki 'Okulun yolunu biliyormuydun?' ifadesinde soru eki "
                                        "'-mu-' fiile bitişik yazılmıştır. Doğrusu 'biliyor muydun?' "
                                        'olmalıdır.',
                            'tur': 'word_cards',
                            'visual': {'type': 'word_cards',
                                       'title': 'Mi Eki Kontrol Kartları',
                                       'cards': [('Kart A', 'Güzel mi güzel bir gün.', 'Doğru?'),
                                                 ('Kart B', 'Sinemaya gelecek misin?', 'Doğru?'),
                                                 ('Kart C', 'Defterini buldun mu?', 'Doğru?'),
                                                 ('Kart D', 'Yolunu biliyormuydun?', 'Doğru?')]}},
                           {'id': 'lgs_v3_mi_07',
                            'difficulty': 'Zor',
                            'metin': "Aşağıdaki çizgi grafiği bir öğrencinin 4 haftalık denemede 'mi' soru "
                                     'eki sorularındaki hata sayısını göstermektedir. Hatanın en az olduğu '
                                     'haftada öğrencinin doğru işaretlediği cümle hangisidir?',
                            'secenekler': ['İnsanlık öldü mü, bu nasıl davranış?',
                                           'İnsanlık öldümü, bu nasıl davranış?',
                                           'İnsanlık öldü mü?, bu nasıl davranış?',
                                           'İnsanlık öldümü? bu nasıl davranış?'],
                            'cevap': 'İnsanlık öldü mü, bu nasıl davranış?',
                            'aciklama': "Grafikte en az hata 4. haftadadır (0 hata). Birleşik cümlede 'öldü "
                                        "mü' ayrı yazılır ve virgül kullanılabilir, sonrasında soru işareti "
                                        'cümlenin sonuna konur.',
                            'tur': 'line_chart',
                            'visual': {'type': 'line_chart',
                                       'title': "Haftalık 'Mi' Yazım Hata Sayısı",
                                       'xlabel': 'Hafta',
                                       'ylabel': 'Hata',
                                       'labels': ['1. Hafta', '2. Hafta', '3. Hafta', '4. Hafta'],
                                       'values': [4, 3, 1, 0],
                                       'color': '#10B981'}},
                           {'id': 'lgs_v3_mi_08',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki zaman çizelgesindeki hangi saatin notunda 'mi' ekinin "
                                     'yazımında hata yapılmıştır?',
                            'secenekler': ['07.30', '11.15', '14.40', '20.00'],
                            'cevap': '11.15',
                            'aciklama': "11.15 notundaki 'Öğle molası başladımı bahçede toplanacağız.' "
                                        "cümlesinde '-mı' eki ayrı yazılmalıdır: 'başladı mı'.",
                            'tur': 'timeline',
                            'visual': {'type': 'timeline',
                                       'title': 'Okul Günü Notları',
                                       'events': [('07.30', 'Alarm çaldı mı hemen uyanırım.'),
                                                  ('11.15', 'Öğle molası başladımı bahçede toplanacağız.'),
                                                  ('14.40', 'Fen dersi bitti mi laboratuvardan çıkılır.'),
                                                  ('20.00', 'Ödevlerini zamanında bitirdin mi?')]}},
                           {'id': 'lgs_v3_mi_09',
                            'difficulty': 'Zor',
                            'metin': 'Aşağıdaki karşılaştırmalı sütun grafiğinde 8/A ve 8/B sınıflarının '
                                     "'mi' ekinden önceki ve sonraki ek kurallarını doğru uygulama sayıları "
                                     "verilmiştir. Hangi sınıf 'kendinden sonraki ek bitişik' kuralında daha "
                                     'iyidir ve bu kurala uygun örnek hangisidir?',
                            'secenekler': ['8/A — Bugün okula gelecek mi sin?',
                                           '8/A — Bugün okula gelecek misin?',
                                           '8/B — Kitabı okuyor musun?',
                                           '8/B — Kitabı okuyormusun?'],
                            'cevap': '8/A — Bugün okula gelecek misin?',
                            'aciklama': "Grafiğe göre 'Sonraki ek bitişik' sütununda 8/A (19) > 8/B (14). "
                                        "Doğru örnek 'Bugün okula gelecek misin?' cümlesidir; soru eki ayrı, "
                                        "kişi eki '-sin' soru ekine bitişik yazılmıştır.",
                            'tur': 'grouped_bar',
                            'visual': {'type': 'grouped_bar',
                                       'title': "Sınıfların 'Mi' Kuralı Doğru Sayıları",
                                       'labels': ['Önceki sözcükten ayrı', 'Sonraki ek bitişik'],
                                       'series1_name': '8/A',
                                       'series1': [17, 19],
                                       'series2_name': '8/B',
                                       'series2': [18, 14]}},
                           {'id': 'lgs_v3_mi_10',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki takvimde hangi tarihteki notta 'mı/mi/mu/mü' eki yanlış "
                                     'yazılmıştır?',
                            'secenekler': ['4 Haziran', '11 Haziran', '18 Haziran', '25 Haziran'],
                            'cevap': '18 Haziran',
                            'aciklama': "18 Haziran notundaki 'Tatil planı yaptınızmı?' ifadesinde 'mı' soru "
                                        "eki fiile bitişik yazılmıştır. Doğrusu 'yaptınız mı?' olmalıdır.",
                            'tur': 'calendar',
                            'visual': {'type': 'calendar',
                                       'title': 'Haziran Ayı Planı',
                                       'month': 'Haziran',
                                       'days': [('4', 'Sınav sonuçları açıklandı mı?'),
                                                ('11', "Karne töreni saat 10.00'da mı?"),
                                                ('18', 'Tatil planı yaptınızmı?'),
                                                ('25', 'Yeni kitaplar aldın mı?')]}},
                           {'id': 'lgs_v3_mi_11',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki okuma parçasının hangi satırında 'mi' soru ekiyle ilgili bir "
                                     'yazım yanlışı vardır?',
                            'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                            'cevap': '2. satır',
                            'aciklama': "2. satırdaki 'Kış geldi mi buralar sessizleşir, üşümüyormusun diye "
                                        "sordular.' cümlesinde 'üşümüyormusun' bitişik yazılmış; doğrusu "
                                        "'üşümüyor musun' olmalıdır.",
                            'tur': 'passage',
                            'visual': {'type': 'passage',
                                       'title': 'Okuma Parçası — Dağ Evi',
                                       'lines': ['1. Uzaklarda beyaz mı beyaz zirveler görünüyordu.',
                                                 '2. Kış geldi mi buralar sessizleşir, üşümüyormusun diye '
                                                 'sordular.',
                                                 '3. Soba yandı mı içerisi hemen ısınırdı.',
                                                 '4. Sıcak bir çay daha içer misin?']}},
                           {'id': 'lgs_v3_mi_12',
                            'difficulty': 'Zor',
                            'metin': "Aşağıdaki tabloda dört öğrencinin kurduğu cümlelerde 'mi' ekinin büyük "
                                     'ünlü uyumuna uygun hâli verilmiştir. Hangi satırda ünlü uyumu veya '
                                     'yazım hatası vardır?',
                            'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                            'cevap': '4. satır',
                            'aciklama': "4. satırdaki 'Kitap okuyor mu sın?' cümlesinde hem ünlü uyumu "
                                        "hatalı ('mu'dan sonra '-sın' değil '-sun' gelmeli) hem de kişi eki "
                                        "soru ekinden ayrı yazılmıştır. Doğrusu: 'okuyor musun?'",
                            'tur': 'table',
                            'visual': {'type': 'table',
                                       'title': 'Soru Eki Ünlü Uyumu Tablosu',
                                       'headers': ['Satır', 'Cümle', 'Beklenen Ek'],
                                       'rows': [['1', 'Bana kızdın mı?', 'mı'],
                                                ['2', 'Bilet aldınız mı?', 'mı'],
                                                ['3', 'Çorbayı gördün mü?', 'mü'],
                                                ['4', 'Kitap okuyor mu sın?', 'musun']]}},
                           {'id': 'lgs_v3_mi_13',
                            'difficulty': 'Kolay',
                            'metin': "Aşağıdaki afişte soru anlamı katmayan ama doğru yazılmış 'mi' eki "
                                     'hangi maddede yer almaktadır?',
                            'secenekler': ['I', 'II', 'III', 'IV'],
                            'cevap': 'II',
                            'aciklama': "II numaralı maddede 'Temiz mi temiz bir okul bahçesi için el ele!' "
                                        "cümlesindeki 'mi' pekiştirme anlamı katmıştır ve doğru biçimde ayrı "
                                        'yazılmıştır.',
                            'tur': 'poster',
                            'visual': {'type': 'poster',
                                       'title': 'ÇEVRE KULÜBÜ KAMPANYASI',
                                       'subtitle': 'Okulumuzu Koruyalım',
                                       'lines': [('I', 'Çöplerinizi kutuya attınız mı?'),
                                                 ('II', 'Temiz mi temiz bir okul bahçesi için el ele!'),
                                                 ('III', 'Suyu gereksiz yere açık mı bırakıyoruz?'),
                                                 ('IV', 'Geri dönüşüme katılıyor musunuz?')]}},
                           {'id': 'lgs_v3_mi_14',
                            'difficulty': 'Zor',
                            'metin': "Aşağıdaki sütun grafiğinde bir sınıftaki öğrencilerin 'mı/mi/mu/mü' "
                                     'konusunda en çok hata yaptığı soru tipi gösterilmiştir. En yüksek hata '
                                     'sayısına sahip soru tipinin doğru örneği hangisidir?',
                            'secenekler': ['Bunu hiç düşünmemiş miydiniz?',
                                           'Güzel mi güzel bir tablo.',
                                           'Hava soğudu mu mont giyeriz.',
                                           'Geldi mi?'],
                            'cevap': 'Bunu hiç düşünmemiş miydiniz?',
                            'aciklama': "Grafikte en çok hata yapılan (16 öğrenci) kategori 'Ek almış mi "
                                        "(miydiniz)' türüdür. Doğru yazım 'düşünmemiş miydiniz?' "
                                        'biçimindedir.',
                            'tur': 'bar_chart',
                            'visual': {'type': 'bar_chart',
                                       'title': "En Çok Hata Yapılan 'Mi' Tipleri",
                                       'xlabel': 'Tip',
                                       'ylabel': 'Öğrenci',
                                       'labels': ['Yalın mi', 'Zaman', 'Pekiştirme', 'Ek almış mi'],
                                       'values': [4, 7, 5, 16],
                                       'color': '#F43F5E'}},
                           {'id': 'lgs_v3_mi_15',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki kelime kartlarının hangisinde 'mı' eki '-yor' ekinden sonra "
                                     'gelerek DOĞRU yazılmıştır?',
                            'secenekler': ['Kart 1', 'Kart 2', 'Kart 3', 'Kart 4'],
                            'cevap': 'Kart 2',
                            'aciklama': "Kart 2'deki 'Çalışıyor musun?' doğru kullanımdır. Diğer kartlarda "
                                        "'-yor' ekine bitişik yazma veya kişi ekini ayırma hatası vardır.",
                            'tur': 'word_cards',
                            'visual': {'type': 'word_cards',
                                       'title': 'Şimdiki Zaman + Mi Kartları',
                                       'cards': [('Kart 1', 'Çalışıyormusun?', 'Kontrol'),
                                                 ('Kart 2', 'Çalışıyor musun?', 'Kontrol'),
                                                 ('Kart 3', 'Çalışıyor mu sun?', 'Kontrol'),
                                                 ('Kart 4', 'Çalışıyormu sun?', 'Kontrol')]}},
                           {'id': 'lgs_v3_mi_16',
                            'difficulty': 'Zor',
                            'metin': 'Aşağıdaki şemada verilen bilgiye göre "Bir daha mı? Asla!" ve "Anladın '
                                     'mı?" ifadelerindeki \'mi\'ler için ortak özellik hangisidir?',
                            'secenekler': ['İkisi de kendinden sonraki sözcükle birleşir.',
                                           'İkisi de ayrı yazılır ve kendinden önceki sözcüğün ünlüsüne '
                                           'uyar.',
                                           'İkisi de zaman anlamı taşır.',
                                           'İkisi de pekiştirme yapar.'],
                            'cevap': 'İkisi de ayrı yazılır ve kendinden önceki sözcüğün ünlüsüne uyar.',
                            'aciklama': 'Soru eki her durumda ayrı yazılır ve kendinden önceki sözcüğün son '
                                        "ünlüsüne göre 'mı/mi/mu/mü' biçimini alır ('daha mı', 'anladın "
                                        "mı').",
                            'tur': 'diagram',
                            'visual': {'type': 'diagram',
                                       'title': 'Mi Ekinin Altın Kuralı',
                                       'nodes': ['1. Önceki sözcükten DAİMA ayrı yazılır.',
                                                 '2. Önceki sözcüğün ünlüsüne uyar (mı / mi / mu / mü).',
                                                 '3. Kendinden sonra gelen ekler (miyim, musun, mıydı) ona '
                                                 'bitişir.']}},
                           {'id': 'lgs_v3_mi_17',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki mesajlaşmada tüm öğrencilerden yalnızca biri 'mi' ekini "
                                     'hatalı yazmıştır. Hatalı yazan öğrenci kimdir?',
                            'secenekler': ['Selim', 'Naz', 'Tuğba', 'Emre'],
                            'cevap': 'Emre',
                            'aciklama': "Emre 'Bana da notlarını verirmisin?' yazarken soru ekini bitişik "
                                        "yazmıştır. Doğrusu 'verir misin?' olmalıdır.",
                            'tur': 'chat',
                            'visual': {'type': 'chat',
                                       'title': 'Türkçe Soru Grubu',
                                       'messages': [('Selim', 'Bu konuyu tam anladınız mı?'),
                                                    ('Naz', 'Evet, kolay mı kolay bir konuymuş.'),
                                                    ('Tuğba', 'Deneme başladı mı sessiz olalım.'),
                                                    ('Emre', 'Bana da notlarını verirmisin?')]}},
                           {'id': 'lgs_v3_mi_18',
                            'difficulty': 'Zor',
                            'metin': 'Aşağıdaki tabloda verilen iki sütundaki ifadeleri karşılaştırdığımızda '
                                     'hangi satırdaki düzeltme YANLIŞ yapılmıştır?',
                            'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                            'cevap': '3. satır',
                            'aciklama': "3. satırdaki 'gördün mü' ifadesi düzeltme olarak 'gördünmü' "
                                        "yapılmış; oysa doğru yazım 'gördün mü' şeklindedir. Diğer "
                                        'satırlardaki düzeltmeler doğrudur.',
                            'tur': 'table',
                            'visual': {'type': 'table',
                                       'title': 'Hata → Düzeltme Tablosu',
                                       'headers': ['Satır', 'Hatalı Yazım', 'Yapılan Düzeltme'],
                                       'rows': [['1', 'geldimi', 'geldi mi'],
                                                ['2', 'okurmu sun', 'okur musun'],
                                                ['3', 'gördün mü', 'gördünmü'],
                                                ['4', 'güzelmiydik', 'güzel miydik']]}},
                           {'id': 'lgs_v3_mi_19',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki okuma parçasında kaç tane 'mı/mi/mu/mü' eki DOĞRU "
                                     'yazılmıştır?',
                            'secenekler': ['1', '2', '3', '4'],
                            'cevap': '3',
                            'aciklama': "1. satır 'sıcak mı sıcak' (doğru), 2. satır 'baktım mı' (doğru), 3. "
                                        "satır 'görecekmiyiz' (yanlış), 4. satır 'hazır mısınız' (doğru). "
                                        'Toplam 3 doğru kullanım vardır.',
                            'tur': 'passage',
                            'visual': {'type': 'passage',
                                       'title': 'Okuma Parçası — Yaz Tatili',
                                       'lines': ['1. Sıcak mı sıcak bir temmuz günüydü.',
                                                 '2. Denize baktım mı içim huzurla dolardı.',
                                                 '3. Seneye yine aynı koyları görecekmiyiz acaba?',
                                                 '4. Yeni anılar biriktirmeye hazır mısınız?']}},
                           {'id': 'lgs_v3_mi_20',
                            'difficulty': 'Orta',
                            'metin': "Aşağıdaki çizgi grafiğinde dört sınıfın 'Mi Soru Ekinin Yazımı' başarı "
                                     'ortalamaları verilmiştir. Ortalamanın altında kalan tek sınıf '
                                     'hangisidir?',
                            'secenekler': ['8/A', '8/B', '8/C', '8/D'],
                            'cevap': '8/B',
                            'aciklama': "Sınıfların ortalaması (80 + 60 + 85 + 95) / 4 = 80'dir. 8/B (60) "
                                        'ortalamanın altında kalan tek sınıftır.',
                            'tur': 'line_chart',
                            'visual': {'type': 'line_chart',
                                       'title': "Sınıfların 'Mi' Konusu Başarı Ortalamaları",
                                       'xlabel': 'Sınıf',
                                       'ylabel': 'Başarı (%)',
                                       'labels': ['8/A', '8/B', '8/C', '8/D'],
                                       'values': [80, 60, 85, 95],
                                       'color': '#8B5CF6'}}],
 'Birleşik Kelimeler': [{'id': 'lgs_v3_bk_01',
                         'difficulty': 'Kolay',
                         'metin': 'Aşağıdaki tabloda dört birleşik sözcük ve yazım kuralları verilmiştir. '
                                  'Hangi satırdaki sözcük YANLIŞ yazılmıştır?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '3. satır',
                         'aciklama': "'Her şey' her zaman ayrı yazılır ('şey' sözcüğü Türkçede her zaman "
                                     "ayrı yazılır). Tabloda 'herşey' bitişik yazıldığı için 3. satır "
                                     'hatalıdır.',
                         'tur': 'table',
                         'visual': {'type': 'table',
                                    'title': 'Birleşik Sözcükler Tablosu',
                                    'headers': ['Satır', 'Sözcük', 'Kural Açıklaması'],
                                    'rows': [['1', 'Hanımeli', 'Anlam kayması → bitişik'],
                                             ['2', 'Hissetmek', 'Ünsüz türemesi → bitişik'],
                                             ['3', 'Herşey', "'şey' her zaman ayrı?"],
                                             ['4', 'Terk etmek', 'Ses olayı yok → ayrı']]}},
                        {'id': 'lgs_v3_bk_02',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki sütun grafiğinde bir sınıfta öğrencilerin bitişik/ayrı yazım '
                                  'sorularındaki doğru sayıları verilmiştir. Grafikte en başarılı öğrencinin '
                                  'seçtiği doğru birleşik kelime çifti hangisidir?',
                         'secenekler': ['Birçok — hiçbir',
                                        'Bir çok — hiç bir',
                                        'Birkaç — herkez',
                                        'Pekçok — herhangi'],
                         'cevap': 'Birçok — hiçbir',
                         'aciklama': "'Birçok', 'birkaç', 'hiçbir', 'herhangi' belgisiz sözcükleri bitişik "
                                     "yazılır. Dolayısıyla doğru çift 'Birçok — hiçbir'dir.",
                         'tur': 'bar_chart',
                         'visual': {'type': 'bar_chart',
                                    'title': 'Birleşik Kelimeler Testi Doğru Sayıları',
                                    'xlabel': 'Öğrenci',
                                    'ylabel': 'Doğru',
                                    'labels': ['Cem', 'İrem', 'Kuzey', 'Buse'],
                                    'values': [12, 18, 15, 14],
                                    'color': '#0EA5E9'}},
                        {'id': 'lgs_v3_bk_03',
                         'difficulty': 'Orta',
                         'metin': "Aşağıdaki karar şemasına göre 'fark etmek', 'kaybolmak' ve 'affetmek' "
                                  'birleşik fiillerinin yazımı nasıl olmalıdır?',
                         'secenekler': ['farketmek — kaybolmak — affetmek',
                                        'fark etmek — kaybolmak — affetmek',
                                        'fark etmek — kayıp olmak — af etmek',
                                        'farketmek — kayıp olmak — affetmek'],
                         'cevap': 'fark etmek — kaybolmak — affetmek',
                         'aciklama': 'Yardımcı fiille (etmek, olmak) kurulan birleşik fiillerde ses düşmesi '
                                     "veya türemesi varsa bitişik ('kaybolmak', 'affetmek'), yoksa ayrı "
                                     "('fark etmek') yazılır.",
                         'tur': 'diagram',
                         'visual': {'type': 'diagram',
                                    'title': 'Yardımcı Fiille Kurulan Birleşik Fiiller',
                                    'nodes': ['İsim + etmek / olmak / kılmak / eylemek',
                                              'Ses olayı (düşme/türeme) VARSA → BİTİŞİK (hissetmek, '
                                              'sabretmek)',
                                              'Ses olayı YOKSA → AYRI (fark etmek, teşekkür etmek)']}},
                        {'id': 'lgs_v3_bk_04',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki afişin hangi maddesinde birleşik kelimelerin yazımıyla ilgili '
                                  'hata vardır?',
                         'secenekler': ['I', 'II', 'III', 'IV'],
                         'cevap': 'II',
                         'aciklama': "II numaralı maddedeki 'önsöz' sözcüğü TDK'ye göre ayrı yazılmalıdır: "
                                     "'ön söz'. 'Yazarımız', 'gökyüzü' ve 'bilinçaltı' doğru yazılmıştır.",
                         'tur': 'poster',
                         'visual': {'type': 'poster',
                                    'title': 'KİTAP TANITIM GÜNÜ',
                                    'subtitle': 'Yazarla Söyleşi',
                                    'lines': [('I', 'Gökyüzü gözlemleri konulu yeni eser çıkıyor.'),
                                              ('II', 'Kitabın önsöz bölümü oldukça dikkat çekici.'),
                                              ('III', 'Bilinçaltı kavramı sade bir dille anlatılmış.'),
                                              ('IV', 'Söyleşiye birçok öğrenci katılacak.')]}},
                        {'id': 'lgs_v3_bk_05',
                         'difficulty': 'Orta',
                         'metin': "Aşağıdaki kelime kartlarından hangisi 'Anlamını koruduğu için ayrı "
                                  "yazılanlar' grubuna girmelidir?",
                         'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                         'cevap': 'Kart C',
                         'aciklama': "Kart C'deki 'kuru fasulye' sözcüğünde iki sözcük de gerçek anlamını "
                                     "koruduğu için ayrı yazılır. 'Aslanağzı', 'suçüstü' ve 'biçerdöver' "
                                     'bitişik yazılır.',
                         'tur': 'word_cards',
                         'visual': {'type': 'word_cards',
                                    'title': 'Anlam Değişimi Kartları',
                                    'cards': [('Kart A', 'aslanağzı (çiçek)', 'Bitişik/Ayrı?'),
                                              ('Kart B', 'suçüstü', 'Bitişik/Ayrı?'),
                                              ('Kart C', 'kuru fasulye', 'Bitişik/Ayrı?'),
                                              ('Kart D', 'biçerdöver', 'Bitişik/Ayrı?')]}},
                        {'id': 'lgs_v3_bk_06',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki mesajlaşmada hangi öğrenci birleşik fiil yazımında hata '
                                  'yapmıştır?',
                         'secenekler': ['Deniz', 'Atlas', 'Mina', 'Caner'],
                         'cevap': 'Atlas',
                         'aciklama': "Atlas 'teşekkürederim' yazarken ses olayı olmadığı hâlde bitişik "
                                     "yazmıştır. Doğrusu 'teşekkür ederim' olmalıdır. Deniz ('affetmek'), "
                                     "Mina ('fark ettim') ve Caner ('reddetti') doğru yazmıştır.",
                         'tur': 'chat',
                         'visual': {'type': 'chat',
                                    'title': 'Proje Ekibi',
                                    'messages': [('Deniz', 'Geciktiğim için beni affetmeni istiyorum.'),
                                                 ('Atlas', 'Sorun değil, yardımın için teşekkürederim.'),
                                                 ('Mina', 'Ben de küçük bir hatayı fark ettim.'),
                                                 ('Caner', 'Hoca önerimizi nazikçe reddetti.')]}},
                        {'id': 'lgs_v3_bk_07',
                         'difficulty': 'Orta',
                         'metin': "Aşağıdaki çizgi grafiği bir öğrencinin 4 denemede 'Birleşik Kelimeler' "
                                  'konusundaki net artışını göstermektedir. Netin sabit kaldığı aralıkta '
                                  'öğrencinin çözdüğü doğru yazımlı ifade hangisi olabilir?',
                         'secenekler': ['Köpek balığı',
                                        'Köpekbalığı',
                                        'Denizaltı (askeri araç) → deniz altı',
                                        'Kedi balığı → kedibalığı'],
                         'cevap': 'Köpek balığı',
                         'aciklama': 'Grafikte net 2. ve 3. deneme arasında sabit kalmıştır (15 → 15). '
                                     "'Köpek balığı', ikinci sözcük anlamını koruduğu için ayrı yazılır.",
                         'tur': 'line_chart',
                         'visual': {'type': 'line_chart',
                                    'title': "Denemelere Göre 'Birleşik Kelimeler' Netleri",
                                    'xlabel': 'Deneme',
                                    'ylabel': 'Net',
                                    'labels': ['1. Deneme', '2. Deneme', '3. Deneme', '4. Deneme'],
                                    'values': [11, 15, 15, 18],
                                    'color': '#14B8A6'}},
                        {'id': 'lgs_v3_bk_08',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki tabloda dört birleşik sözcüğün doğru/yanlış değerlendirmesi '
                                  'verilmiştir. Hangi satırda yanlış bir işaretleme yapılmıştır?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '4. satır',
                         'aciklama': "4. satırdaki 'hiç bir' yanlış yazılmıştır; doğrusu 'hiçbir' (bitişik) "
                                     "olmalıdır. Tabloda 'Doğru' işaretlendiği için 4. satır hatalıdır.",
                         'tur': 'table',
                         'visual': {'type': 'table',
                                    'title': 'Birleşik Sözcük Doğruluk Tablosu',
                                    'headers': ['Satır', 'Yazım', 'Verilen Etiket'],
                                    'rows': [['1', 'birkaç', 'Doğru'],
                                             ['2', 'pek çok', 'Doğru'],
                                             ['3', 'herhangi bir', 'Doğru'],
                                             ['4', 'hiç bir', 'Doğru']]}},
                        {'id': 'lgs_v3_bk_09',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki zaman çizelgesinde bir öğrencinin gün içindeki etkinliklerinde '
                                  'yer alan hangi ifade YANLIŞ yazılmıştır?',
                         'secenekler': ['08.15', '12.00', '16.30', '20.45'],
                         'cevap': '12.00',
                         'aciklama': "12.00'deki 'öğle yemeğinde birşeyler yedim' ifadesinde 'bir şeyler' "
                                     "ayrı yazılmalıdır ('şey' her zaman ayrı).",
                         'tur': 'timeline',
                         'visual': {'type': 'timeline',
                                    'title': 'Günlük Rutin',
                                    'events': [('08.15', 'Kahvaltı yaptıktan sonra yola çıktım.'),
                                               ('12.00', 'Öğle arasında birşeyler atıştırdım.'),
                                               ('16.30', 'Bilgisayar başında ödevimi bitirdim.'),
                                               ('20.45', 'Yarınki gezi için ön hazırlık yaptım.')]}},
                        {'id': 'lgs_v3_bk_10',
                         'difficulty': 'Zor',
                         'metin': "Aşağıdaki karşılaştırmalı sütun grafiğinde iki grubun 'bitişik "
                                  "yazılanlar' ve 'ayrı yazılanlar' sorularındaki doğruları verilmiştir. "
                                  "Hangi grup 'ayrı yazılanlar'da öndedir ve o gruptan bir örnek hangisidir?",
                         'secenekler': ['Alfa Grubu — Kuşburnu',
                                        'Beta Grubu — Kuşburnu',
                                        'Beta Grubu — Hava yolu',
                                        'Alfa Grubu — Hava yolu'],
                         'cevap': 'Beta Grubu — Hava yolu',
                         'aciklama': "Grafikte 'Ayrı yazılanlar' kategorisinde Beta Grubu (18) > Alfa Grubu "
                                     "(13). 'Hava yolu' ayrı yazılan bir birleşik sözcüktür ('kuşburnu' "
                                     'bitişiktir).',
                         'tur': 'grouped_bar',
                         'visual': {'type': 'grouped_bar',
                                    'title': 'Grupların Birleşik Kelime Performansı',
                                    'labels': ['Bitişik Yazılanlar', 'Ayrı Yazılanlar'],
                                    'series1_name': 'Alfa Grubu',
                                    'series1': [19, 13],
                                    'series2_name': 'Beta Grubu',
                                    'series2': [14, 18]}},
                        {'id': 'lgs_v3_bk_11',
                         'difficulty': 'Kolay',
                         'metin': 'Aşağıdaki takvimde hangi tarihteki notta birleşik kelimenin yazımı '
                                  'YANLIŞTIR?',
                         'secenekler': ['2 Mart', '9 Mart', '16 Mart', '23 Mart'],
                         'cevap': '16 Mart',
                         'aciklama': "16 Mart notundaki 'Önümüzdeki hafta işbirliği yapacağız.' cümlesinde "
                                     "'iş birliği' ayrı yazılmalıdır.",
                         'tur': 'calendar',
                         'visual': {'type': 'calendar',
                                    'title': 'Mart Ayı Notları',
                                    'month': 'Mart',
                                    'days': [('2', 'Birçok kitap bağışlandı'),
                                             ('9', 'Birkaç öğrenci ödül aldı'),
                                             ('16', 'Proje için işbirliği yapılacak'),
                                             ('23', 'Başöğretmen anma günü')]}},
                        {'id': 'lgs_v3_bk_12',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki okuma parçasının hangi satırında bitişik/ayrı yazımla ilgili '
                                  'hata vardır?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '3. satır',
                         'aciklama': "3. satırdaki 'herzaman' sözcüğü ayrı yazılmalıdır: 'her zaman'. Diğer "
                                     'satırlardaki tüm ifadeler doğru yazılmıştır.',
                         'tur': 'passage',
                         'visual': {'type': 'passage',
                                    'title': 'Okuma Parçası — Sınıf Arkadaşım',
                                    'lines': ['1. Yeni gelen arkadaşımız çok cana yakın biriydi.',
                                              '2. İlk günden herkesle güzel iletişim kurdu.',
                                              '3. Güler yüzlü arkadaşımız herzaman yardımseverdi.',
                                              '4. Onu tanımaktan büyük mutluluk duyduk.']}},
                        {'id': 'lgs_v3_bk_13',
                         'difficulty': 'Zor',
                         'metin': "Aşağıdaki şemaya göre 'birleşik eylemlerden' hangisi kural gereği BİTİŞİK "
                                  'yazılmalıdır?',
                         'secenekler': ['Yardım etmek', 'Söz etmek', 'Kaybetmek', 'Kabul etmek'],
                         'cevap': 'Kaybetmek',
                         'aciklama': "'kayıp + etmek' birleşirken ünlü düşmesi ve ünsüz yumuşaması ('p → b') "
                                     "yaşandığı için 'kaybetmek' bitişik yazılır. Diğerlerinde ses olayı "
                                     'yoktur.',
                         'tur': 'diagram',
                         'visual': {'type': 'diagram',
                                    'title': 'Ses Olayı Kontrol Şeması',
                                    'nodes': ['Birleşik fiilde ünlü düşmesi veya ünsüz türemesi/değişimi var '
                                              'mı?',
                                              'EVET → BİTİŞİK yaz (örn. sabretmek, hissetmek)',
                                              'HAYIR → AYRI yaz (örn. terk etmek, arz etmek)']}},
                        {'id': 'lgs_v3_bk_14',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki kelime kartlarının hangisi yanlış yazılmıştır?',
                         'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                         'cevap': 'Kart B',
                         'aciklama': "Kart B'deki 'hiçbirşey' ifadesinde 'hiçbir' bitişik olsa da 'şey' "
                                     "sözcüğü her zaman ayrı yazılır: 'hiçbir şey'.",
                         'tur': 'word_cards',
                         'visual': {'type': 'word_cards',
                                    'title': 'Bitişik ve Ayrı Yazım Kartları',
                                    'cards': [('Kart A', 'herhangi bir', 'Test'),
                                              ('Kart B', 'hiçbirşey', 'Test'),
                                              ('Kart C', 'birtakım sorunlar', 'Test'),
                                              ('Kart D', 'pek çok kişi', 'Test')]}},
                        {'id': 'lgs_v3_bk_15',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki sütun grafiğinde öğrencilerin en sık hata yaptığı birleşik '
                                  'sözcük grupları verilmiştir. En çok hata yapılan gruptaki doğru yazım '
                                  'örneği hangisidir?',
                         'secenekler': ['Yurt dışı', 'Yurtdışı', 'Başhekim', 'Bilinçaltı'],
                         'cevap': 'Yurt dışı',
                         'aciklama': "Grafikte en çok hata yapılan grup (19 öğrenci) 'iç, dış, sıra ile "
                                     "kurulanlar'dır. TDK'ye göre 'yurt dışı', 'hafta içi', 'sıra dışı', "
                                     "'yanı sıra' gibi ifadeler ayrı yazılır.",
                         'tur': 'bar_chart',
                         'visual': {'type': 'bar_chart',
                                    'title': 'Birleşik Kelime Hata Dağılımı',
                                    'xlabel': 'Grup',
                                    'ylabel': 'Öğrenci',
                                    'labels': ['Baş-', 'Alt/Üst', 'İç/Dış/Sıra', 'Et-/Ol-'],
                                    'values': [5, 11, 19, 8],
                                    'color': '#F97316'}},
                        {'id': 'lgs_v3_bk_16',
                         'difficulty': 'Orta',
                         'metin': "Aşağıdaki tabloda verilen 'alt / üst' sözcüklerinden hangisi somut bir "
                                  'yer bildirdiği için AYRI yazılmalıdır?',
                         'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                         'cevap': '2. satır',
                         'aciklama': "2. satırdaki 'yer altı' (gerçekten toprağın altı, ör. yer altı suyu) "
                                     "somut bir yer bildirdiğinde ayrı yazılır. 'Akşamüstü', 'bilinçaltı' ve "
                                     "'suçüstü' somut yer bildirmediği için bitişik yazılır.",
                         'tur': 'table',
                         'visual': {'type': 'table',
                                    'title': "'Alt / Üst' Sözcükleri Tablosu",
                                    'headers': ['Satır', 'Sözcük', 'Kullanım Bağlamı'],
                                    'rows': [['1', 'akşamüstü', 'Zaman bildiriyor'],
                                             ['2', 'yer altı (suyu)', 'Somut yer bildiriyor'],
                                             ['3', 'bilinçaltı', 'Soyut kavram'],
                                             ['4', 'suçüstü', 'Durum bildiriyor']]}},
                        {'id': 'lgs_v3_bk_17',
                         'difficulty': 'Kolay',
                         'metin': 'Aşağıdaki afişte geçen birleşik sözcüklerden kaç tanesi DOĞRU '
                                  'yazılmıştır?',
                         'secenekler': ['1', '2', '3', '4'],
                         'cevap': '3',
                         'aciklama': "I: 'hafta sonu' (doğru), II: 'uluslararası' (doğru), III: 'ayaküstü' "
                                     "(doğru). IV numaralı satırdaki 'havayolu' yanlıştır; TDK'ye göre 'hava "
                                     "yolu' ayrı yazılır. Toplam 3 doğru yazım vardır.",
                         'tur': 'poster',
                         'visual': {'type': 'poster',
                                    'title': 'TURİZM FUARI DUYURUSU',
                                    'subtitle': 'Güncel Bilgiler',
                                    'lines': [('I', 'Etkinlik hafta sonu gerçekleşecektir.'),
                                              ('II', 'Uluslararası konuklar ağırlanacaktır.'),
                                              ('III', 'Ayaküstü kısa bir röportaj yapılacaktır.'),
                                              ('IV', 'Ulaşım için havayolu servisleri kalkacaktır.')]}},
                        {'id': 'lgs_v3_bk_18',
                         'difficulty': 'Zor',
                         'metin': 'Aşağıdaki okuma parçasındaki numaralı ifadelerden hangisi YANLIŞ '
                                  'yazılmıştır?',
                         'secenekler': ["1. satırdaki 'gökdelen'",
                                        "2. satırdaki 'deve kuşu'",
                                        "3. satırdaki 'artarda'",
                                        "4. satırdaki 'hiç kimse'"],
                         'cevap': "3. satırdaki 'artarda'",
                         'aciklama': "3. satırdaki 'artarda' sözcüğü yanlıştır. İkileme biçimindeki bu ifade "
                                     "TDK'ye göre 'art arda' şeklinde ayrı yazılmalıdır.",
                         'tur': 'passage',
                         'visual': {'type': 'passage',
                                    'title': 'Okuma Parçası — Şehir ve Doğa',
                                    'lines': ['1. Büyük şehirde yüksek gökdelen yapıları yükseliyordu.',
                                              '2. Hayvanat bahçesinde deve kuşu görmek bizi sevindirdi.',
                                              '3. Olaylar artarda gerçekleşti ve herkes şaşırdı.',
                                              '4. Hiç kimse bu kadar hızlı bir sonuç beklemiyordu.']}},
                        {'id': 'lgs_v3_bk_19',
                         'difficulty': 'Orta',
                         'metin': 'Aşağıdaki mesajlaşmada kurallı birleşik fiil (-ebilmek, -ivermek, '
                                  '-ekalmak) kullanımında hata yapan öğrenci kimdir?',
                         'secenekler': ['Pelin', 'Oktay', 'Ceren', 'Yusuf'],
                         'cevap': 'Oktay',
                         'aciklama': 'Kurallı birleşik fiiller (yeterlilik, tezlik, sürerlilik, yaklaşma) '
                                     "her zaman bitişik yazılır. Oktay 'bakı verdim' (doğrusu: 'bakıverdim') "
                                     'yazarak hata yapmıştır.',
                         'tur': 'chat',
                         'visual': {'type': 'chat',
                                    'title': 'Dil Bilgisi Kulübü',
                                    'messages': [('Pelin', 'Bu soruyu kolayca çözebilirim.'),
                                                 ('Oktay', 'Ben de deftere hemen bakı verdim.'),
                                                 ('Ceren', 'Kedi pencerenin önünde uyuyakalmış.'),
                                                 ('Yusuf', 'Merdivenlerden inerken düşeyazdım.')]}},
                        {'id': 'lgs_v3_bk_20',
                         'difficulty': 'Zor',
                         'metin': "Aşağıdaki çizgi grafiğinde dört sınıfın 'Birleşik Kelimeler' konusundaki "
                                  'başarı yüzdeleri verilmiştir. En başarılı sınıf ile en düşük sınıf '
                                  'arasındaki fark kaçtır?',
                         'secenekler': ['15', '20', '25', '30'],
                         'cevap': '20',
                         'aciklama': 'Grafikte en yüksek başarı %85 (8/C), en düşük başarı %65 (8/A). Fark: '
                                     "85 - 65 = 20'dir.",
                         'tur': 'line_chart',
                         'visual': {'type': 'line_chart',
                                    'title': "Sınıfların 'Birleşik Kelimeler' Başarı (%) Grafiği",
                                    'xlabel': 'Sınıf',
                                    'ylabel': 'Başarı (%)',
                                    'labels': ['8/A', '8/B', '8/C', '8/D'],
                                    'values': [65, 75, 85, 80],
                                    'color': '#6366F1'}}],
 'Büyük Harflerin Kullanımı': [{'id': 'lgs_v3_bh_01',
                                'difficulty': 'Kolay',
                                'metin': 'Aşağıdaki okul afişindeki hangi numaralı satırda büyük harflerin '
                                         'kullanımıyla ilgili bir yanlışlık yapılmıştır?',
                                'secenekler': ['I numaralı satır',
                                               'II numaralı satır',
                                               'III numaralı satır',
                                               'IV numaralı satır'],
                                'cevap': 'III numaralı satır',
                                'aciklama': "III numaralı satırdaki '23 nisan Ulusal Egemenlik ve Çocuk "
                                            "Bayramı' ifadesinde belirli bir tarihi bildiren ay adı büyük "
                                            "harfle başlamalıdır: '23 Nisan'.",
                                'tur': 'poster',
                                'visual': {'type': 'poster',
                                           'title': 'TÖREN PROGRAMI',
                                           'subtitle': 'Okul Bahçesi',
                                           'lines': [('I', 'Saygı duruşu ve İstiklal Marşı okunacaktır.'),
                                                     ('II',
                                                      'Türkçe öğretmenimiz açılış konuşması yapacaktır.'),
                                                     ('III',
                                                      '23 nisan Ulusal Egemenlik ve Çocuk Bayramı kutlu '
                                                      'olsun.'),
                                                     ('IV',
                                                      "Etkinliğe Ankara'dan misafir öğrenciler "
                                                      'katılacaktır.')]}},
                               {'id': 'lgs_v3_bh_02',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki tabloda verilen dört ifadenin hangisinde yer/coğrafi '
                                         'adların yazımı YANLIŞTIR?',
                                'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                'cevap': '4. satır',
                                'aciklama': 'Özel ada dâhil olmayan tamlamalarda tür adları (il, ilçe, köy, '
                                            "belde) küçük harfle başlar: 'Fethiye ilçesi'. Tabloda 'Fethiye "
                                            "İlçesi' büyük yazıldığı için yanlıştır.",
                                'tur': 'table',
                                'visual': {'type': 'table',
                                           'title': 'Yer ve Coğrafya Adları Tablosu',
                                           'headers': ['Satır', 'İfade', 'Tür'],
                                           'rows': [['1', 'Van Gölü', 'Göl adı'],
                                                    ['2', 'Ağrı Dağı', 'Dağ adı'],
                                                    ['3', 'İstiklal Caddesi', 'Cadde adı'],
                                                    ['4', 'Fethiye İlçesi', 'İlçe adı']]}},
                               {'id': 'lgs_v3_bh_03',
                                'difficulty': 'Orta',
                                'metin': 'Verilen karar şemasına göre "Pazartesi günü Amasya elması aldık." '
                                         "cümlesindeki 'elması' sözcüğünün küçük harfle yazılmasının nedeni "
                                         'nedir?',
                                'secenekler': ['Yiyecek adları özel adla kullanılsa bile tür adı küçük '
                                               'harfle başlar.',
                                               'Cümlenin sonunda olduğu için küçük yazılır.',
                                               'Pazartesi sözcüğü büyük olduğu için küçük yazılır.',
                                               'Büyük yazılmalıydı, cümlede yazım yanlışı vardır.'],
                                'cevap': 'Yiyecek adları özel adla kullanılsa bile tür adı küçük harfle '
                                         'başlar.',
                                'aciklama': 'Özel adla birlikte kullanılan ve tür adı olan sözcükler (Amasya '
                                            'elması, Antep fıstığı, Maraş dondurması, Van kedisi) küçük '
                                            'harfle başlar.',
                                'tur': 'diagram',
                                'visual': {'type': 'diagram',
                                           'title': 'Özel Ad + Tür Adı Kuralı',
                                           'nodes': ['Yer/Özel ad → BÜYÜK (Ankara, Van, Maraş)',
                                                     'Beraberindeki tür/ürün adı → KÜÇÜK (kedisi, '
                                                     'dondurması, elması)',
                                                     'İstisna: Coğrafi yer bildiren göl, dağ, nehir, deniz → '
                                                     'BÜYÜK (Van Gölü)']}},
                               {'id': 'lgs_v3_bh_04',
                                'difficulty': 'Zor',
                                'metin': "Aşağıdaki sütun grafiğinde bir sınıftaki öğrencilerin 'büyük harf' "
                                         'denemesindeki doğru sayıları verilmiştir. En çok doğru yapan '
                                         'öğrencinin kurduğu cümle hangisi olabilir?',
                                'secenekler': ["Güneş, Dünya'nın en yakın yıldızıdır.",
                                               'Bugün dünyalar kadar işim var, çok yoruldum.',
                                               'Evimizin penceresinden güneş doğarken izleriz.',
                                               'Hepsi doğru yazılmıştır.'],
                                'cevap': 'Hepsi doğru yazılmıştır.',
                                'aciklama': "Terim anlamda gezegen/yıldız adları büyük yazılır ('Güneş, "
                                            "Dünya'nın...'). Terim dışı mecaz/günlük anlamlarda küçük "
                                            "yazılır ('dünyalar kadar', 'güneş doğarken'). Üç cümle de "
                                            'kurala uygundur.',
                                'tur': 'bar_chart',
                                'visual': {'type': 'bar_chart',
                                           'title': 'Büyük Harfler Testi Doğru Sayıları (10 Soruda)',
                                           'xlabel': 'Öğrenci',
                                           'ylabel': 'Doğru',
                                           'labels': ['Yiğit', 'Beren', 'Sina', 'Tarik'],
                                           'values': [7, 10, 6, 8],
                                           'color': '#4F46E5'}},
                               {'id': 'lgs_v3_bh_05',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki takvimde dört tarih notu bulunmaktadır. Hangi gündeki '
                                         'notta ay veya gün adının yazımı YANLIŞTIR?',
                                'secenekler': ['5 Mayıs', '12 Mayıs', '19 Mayıs', '26 Mayıs'],
                                'cevap': '12 Mayıs',
                                'aciklama': 'Belirli bir tarih bildirmeyen ay ve gün adları küçük harfle '
                                            "başlar. 12 Mayıs notundaki 'Her Salı toplantı yapılır.' "
                                            "ifadesinde 'salı' küçük yazılmalıdır.",
                                'tur': 'calendar',
                                'visual': {'type': 'calendar',
                                           'title': 'Mayıs Ayı Okul Takvimi',
                                           'month': 'Mayıs',
                                           'days': [('5', '5 Mayıs Pazartesi sınav var'),
                                                    ('12', 'Her Salı toplantı yapılır'),
                                                    ('19', '19 Mayıs Gençlik Bayramı'),
                                                    ('26', 'Haziran ayında tatil başlar')]}},
                               {'id': 'lgs_v3_bh_06',
                                'difficulty': 'Zor',
                                'metin': 'Aşağıdaki mesajlaşmada hangi öğrenci yön adlarının büyük/küçük '
                                         'yazımında hata yapmıştır?',
                                'secenekler': ['Kerem', 'Asya', 'Ekin', 'Doruk'],
                                'cevap': 'Ekin',
                                'aciklama': "Yön adları özel addan önce gelirse büyük ('Doğu Karadeniz'), "
                                            "özel addan sonra gelirse küçük ('Karadeniz'in doğusu') yazılır. "
                                            "Ekin 'Ege'nin Batısı' yazarak hata yapmıştır; doğrusu 'Ege'nin "
                                            "batısı' olmalıdır.",
                                'tur': 'chat',
                                'visual': {'type': 'chat',
                                           'title': 'Coğrafya Çalışma Grubu',
                                           'messages': [('Kerem', 'Bu yaz Doğu Karadeniz turuna çıkacağız.'),
                                                        ('Asya', "Biz de Güneydoğu Anadolu'yu gezeceğiz."),
                                                        ('Ekin', "Bence Ege'nin Batısı çok daha sıcak."),
                                                        ('Doruk',
                                                         "Türkiye'nin kuzeyi genellikle yağışlıdır.")]}},
                               {'id': 'lgs_v3_bh_07',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki kelime kartlarından hangisinde kitap/dergi/gazete '
                                         'adlarının yazımı YANLIŞTIR?',
                                'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                                'cevap': 'Kart D',
                                'aciklama': "Özel ada dâhil olmayan 'gazete, dergi, tablo, roman' gibi "
                                            "sözcükler küçük harfle başlar: 'Bilim Çocuk dergisi'. Kart D'de "
                                            "'Dergisi' büyük yazıldığı için yanlıştır.",
                                'tur': 'word_cards',
                                'visual': {'type': 'word_cards',
                                           'title': 'Eser ve Yayın Adları Kartları',
                                           'cards': [('Kart A', 'Milliyet gazetesi', 'Kontrol'),
                                                     ('Kart B', 'Nutuk', 'Kontrol'),
                                                     ('Kart C', 'Kaplumbağa Terbiyecisi', 'Kontrol'),
                                                     ('Kart D', 'Bilim Çocuk Dergisi', 'Kontrol')]}},
                               {'id': 'lgs_v3_bh_08',
                                'difficulty': 'Zor',
                                'metin': "Aşağıdaki çizgi grafiği öğrencinin 4 denemedeki 'Büyük Harfler' "
                                         'hata sayısını göstermektedir. Hatanın en fazla olduğu denemede '
                                         'öğrencinin yaptığı yanlış hangisi olabilir?',
                                'secenekler': ["Yarın Ankara'ya gideceğim.",
                                               'Ahmet Dayı bugün bize gelecek.',
                                               'Bugün teyzem bizi ziyarete geldi.',
                                               'Türk Dil Kurumu yeni sözlük yayımladı.'],
                                'cevap': 'Ahmet Dayı bugün bize gelecek.',
                                'aciklama': 'Grafikte en fazla hata 2. denemededir (5 hata). Akrabalık '
                                            'bildiren sözcükler lakap/unvan olmadıkça küçük harfle başlar: '
                                            "'Ahmet dayı'.",
                                'tur': 'line_chart',
                                'visual': {'type': 'line_chart',
                                           'title': "Haftalık 'Büyük Harfler' Hata Sayısı",
                                           'xlabel': 'Deneme',
                                           'ylabel': 'Hata',
                                           'labels': ['1. Deneme', '2. Deneme', '3. Deneme', '4. Deneme'],
                                           'values': [3, 5, 2, 1],
                                           'color': '#EF4444'}},
                               {'id': 'lgs_v3_bh_09',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki zaman çizelgesindeki hangi saatin notunda büyük harf '
                                         'yazım hatası vardır?',
                                'secenekler': ['09.00', '13.30', '16.00', '19.00'],
                                'cevap': '13.30',
                                'aciklama': "13.30 notundaki 'ingilizce' dil adı özel ad olduğu için büyük "
                                            "harfle başlamalıdır: 'İngilizce'.",
                                'tur': 'timeline',
                                'visual': {'type': 'timeline',
                                           'title': 'Günlük Ders Notları',
                                           'events': [('09.00', 'Türkçe dersiyle güne başladık.'),
                                                      ('13.30', 'Öğleden sonra ingilizce sınavımız var.'),
                                                      ('16.00', 'Müzik odasında İstiklal Marşı çalıştık.'),
                                                      ('19.00', 'Atatürk Caddesi üzerinden eve döndük.')]}},
                               {'id': 'lgs_v3_bh_10',
                                'difficulty': 'Zor',
                                'metin': "Aşağıdaki karşılaştırmalı sütun grafiğinde iki sınıfın 'kurum "
                                         "adları' ve 'tarih/bayram adları' sorularındaki doğru sayıları "
                                         'verilmiştir. Hangi sınıf kurum adlarında daha başarılıdır ve kurum '
                                         'adlarına gelen ek kuralına uygun örnek hangisidir?',
                                'secenekler': ["8/A — Türk Dil Kurumu'nun",
                                               '8/A — Türk Dil Kurumunun',
                                               "8/B — Milli Eğitim Bakanlığı'nın",
                                               "8/B — Türkiye Büyük Millet Meclisi'ne"],
                                'cevap': '8/A — Türk Dil Kurumunun',
                                'aciklama': "Grafikte 'Kurum adları' sütununda 8/A (18) > 8/B (13). Kurum, "
                                            'kuruluş ve kurul adlarına gelen ekler kesme işaretiyle '
                                            "ayrılmaz: 'Türk Dil Kurumunun'.",
                                'tur': 'grouped_bar',
                                'visual': {'type': 'grouped_bar',
                                           'title': 'Sınıfların Büyük Harf Başarıları',
                                           'labels': ['Kurum Adları', 'Bayram ve Tarihler'],
                                           'series1_name': '8/A',
                                           'series1': [18, 14],
                                           'series2_name': '8/B',
                                           'series2': [13, 19]}},
                               {'id': 'lgs_v3_bh_11',
                                'difficulty': 'Kolay',
                                'metin': 'Aşağıdaki okuma parçasının hangi satırında büyük harf kullanım '
                                         'hatası vardır?',
                                'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                'cevap': '2. satır',
                                'aciklama': "2. satırdaki 'Kedi Pamuk' ve 'köpeğimiz karabaş' ifadelerine "
                                            'dikkat edelim: hayvanlara verilen özel adlar büyük harfle '
                                            "başlar ('Karabaş').",
                                'tur': 'passage',
                                'visual': {'type': 'passage',
                                           'title': 'Okuma Parçası — Evcil Hayvanlarımız',
                                           'lines': ['1. Kedimiz Pamuk her sabah pencere kenarında uyur.',
                                                     '2. Bahçedeki köpeğimiz karabaş bizi görünce sevinir.',
                                                     '3. Hafta sonu onları veterinere götüreceğiz.',
                                                     '4. İkisi de ailemizin en neşeli üyeleridir.']}},
                               {'id': 'lgs_v3_bh_12',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki tabloda verilen büyük/küçük harf kullanımlarından '
                                         'hangisi YANLIŞTIR?',
                                'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                'cevap': '3. satır',
                                'aciklama': "3. satırdaki 'Kurban bayramı' ifadesinde dinî ve millî bayram "
                                            "adlarının tüm sözcükleri büyük harfle başlamalıdır: 'Kurban "
                                            "Bayramı'.",
                                'tur': 'table',
                                'visual': {'type': 'table',
                                           'title': 'Özel Günler ve Bayramlar Tablosu',
                                           'headers': ['Satır', 'İfade', 'Kategori'],
                                           'rows': [['1', 'Cumhuriyet Bayramı', 'Millî bayram'],
                                                    ['2', 'Ramazan Bayramı', 'Dinî bayram'],
                                                    ['3', 'Kurban bayramı', 'Dinî bayram'],
                                                    ['4', 'Anneler Günü', 'Özel gün']]}},
                               {'id': 'lgs_v3_bh_13',
                                'difficulty': 'Zor',
                                'metin': "Aşağıdaki şemaya göre 'Leyla ile Mecnun' ve 'Savaş ve Barış' eser "
                                         "adlarındaki 'ile, ve' bağlaçlarının yazımı hakkında hangisi "
                                         'doğrudur?',
                                'secenekler': ['Tüm harfler büyük yazıldığı için küçük yazılır.',
                                               'Sadece ilk harfler büyük yazıldığında aradaki bağlaçlar '
                                               'küçük yazılır.',
                                               'Bağlaçlar her zaman büyük harfle başlar.',
                                               'Eser adlarında bağlaç kullanılmaz.'],
                                'cevap': 'Sadece ilk harfler büyük yazıldığında aradaki bağlaçlar küçük '
                                         'yazılır.',
                                'aciklama': 'Başlıklarda ve eser adlarında kelimelerin sadece ilk harfleri '
                                            "büyük yazıldığında 've, ile, ya, veya, yahut, ki, da, de' "
                                            "bağlaçları ve 'mı/mi' soru eki küçük yazılır ('Savaş ve Barış', "
                                            "'Leyla ile Mecnun').",
                                'tur': 'diagram',
                                'visual': {'type': 'diagram',
                                           'title': 'Başlık ve Eser Adlarında Bağlaç Kuralı',
                                           'nodes': ["İlk harfler büyükse → 'Savaş ve Barış' (bağlaç küçük)",
                                                     "TÜM harfler büyükse → 'SAVAŞ VE BARIŞ' (bağlaç "
                                                     'büyük)']}},
                               {'id': 'lgs_v3_bh_14',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki kelime kartlarının hangisinde unvan/saygı sözü YANLIŞ '
                                         'yazılmıştır?',
                                'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                                'cevap': 'Kart C',
                                'aciklama': 'Kişi adlarından önce ve sonra gelen unvanlar, saygı sözleri '
                                            "büyük harfle başlar: 'Ayşe Hanım'. Kart C'de 'hanım' küçük "
                                            'yazıldığı için yanlıştır.',
                                'tur': 'word_cards',
                                'visual': {'type': 'word_cards',
                                           'title': 'Unvan ve Saygı Sözleri',
                                           'cards': [('Kart A', 'Doktor Selim Bey', 'Unvan'),
                                                     ('Kart B', 'Yüzbaşı Hakan', 'Rütbe'),
                                                     ('Kart C', 'Ayşe hanım', 'Saygı sözü'),
                                                     ('Kart D', 'Avukat Zeynep', 'Meslek/Unvan')]}},
                               {'id': 'lgs_v3_bh_15',
                                'difficulty': 'Zor',
                                'metin': 'Aşağıdaki sütun grafiğinde bir sınıfta en çok karıştırılan büyük '
                                         'harf kuralları verilmiştir. En çok hata yapılan kurala uygun doğru '
                                         'örnek hangisidir?',
                                'secenekler': ['İstanbul Boğazı',
                                               'Maraş dondurması',
                                               'Atatürk Bulvarı',
                                               'Türkçe dersi'],
                                'cevap': 'Maraş dondurması',
                                'aciklama': "Grafiğe göre en çok hata yapılan kategori (17 öğrenci) 'Özel ad "
                                            "+ tür adı' kuralıdır. Doğru örnek 'Maraş dondurması'dır.",
                                'tur': 'bar_chart',
                                'visual': {'type': 'bar_chart',
                                           'title': 'En Çok Hata Yapılan Büyük Harf Kuralları',
                                           'xlabel': 'Kural',
                                           'ylabel': 'Öğrenci',
                                           'labels': ['Yön adları', 'Özel+Tür', 'Tarihler', 'Unvanlar'],
                                           'values': [9, 17, 6, 8],
                                           'color': '#10B981'}},
                               {'id': 'lgs_v3_bh_16',
                                'difficulty': 'Orta',
                                'metin': "Aşağıdaki afişte geçen 'Türk' ve 'İslam' gibi sözcüklerle ilgili "
                                         'hangi satırda büyük harf hatası vardır?',
                                'secenekler': ['I', 'II', 'III', 'IV'],
                                'cevap': 'II',
                                'aciklama': "II numaralı satırdaki 'türkçe' dil adı büyük harfle "
                                            "başlamalıdır ('Türkçe').",
                                'tur': 'poster',
                                'visual': {'type': 'poster',
                                           'title': 'KÜLTÜR HAFTASI ETKİNLİKLERİ',
                                           'subtitle': 'Konferans Salonu',
                                           'lines': [('I',
                                                      'Türk tarihinin önemli dönüm noktaları anlatılacak.'),
                                                     ('II', 'En güzel türkçe şiirler yarışmada okunacak.'),
                                                     ('III', "Anadolu'nun eski uygarlıkları sergilenecek."),
                                                     ('IV', 'Avrupa Birliği projeleri tanıtılacak.')]}},
                               {'id': 'lgs_v3_bh_17',
                                'difficulty': 'Zor',
                                'metin': 'Aşağıdaki mesajlaşmada tarihî dönem/çağ adlarının yazımını doğru '
                                         'uygulayan öğrenci kimdir?',
                                'secenekler': ['Burak', 'Selen', 'Uraz', 'İpek'],
                                'cevap': 'İpek',
                                'aciklama': "Tarihî olay, çağ ve dönem adları büyük harfle başlar ('Kurtuluş "
                                            "Savaşı', 'İlk Çağ', 'Lale Devri'). İpek 'İlk Çağ'ı doğru "
                                            'yazmış, diğerleri küçük harf kullanmıştır.',
                                'tur': 'chat',
                                'visual': {'type': 'chat',
                                           'title': 'Tarih Çalışma Grubu',
                                           'messages': [('Burak', 'Bu ünitede kurtuluş savaşı anlatılıyor.'),
                                                        ('Selen', 'Lale devri konusunu tekrar ettin mi?'),
                                                        ('Uraz', 'Orta çağda önemli keşifler yapıldı.'),
                                                        ('İpek',
                                                         'Ben bugün İlk Çağ uygarlıklarını bitirdim.')]}},
                               {'id': 'lgs_v3_bh_18',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki tabloda dört cümledeki iki nokta (:) sonrası '
                                         'başlangıçlar verilmiştir. Hangi satırdaki cümle büyük harfle '
                                         'BAŞLAMALIDIR ama küçük başlamıştır?',
                                'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                'cevap': '2. satır',
                                'aciklama': 'İki noktadan sonra cümle niteliğinde bir açıklama geliyorsa '
                                            "büyük harfle başlar. 2. satırda 'kendisinden sonra cümle "
                                            "geldiği' hâlde 'sabırlı ol.' küçük başlamıştır: 'Sabırlı ol.' "
                                            'olmalıdır.',
                                'tur': 'table',
                                'visual': {'type': 'table',
                                           'title': 'İki Nokta Sonrası Yazım Tablosu',
                                           'headers': ['Satır', 'Örnek'],
                                           'rows': [['1', 'Manavdan şunları aldık: elma, armut, kiraz.'],
                                                    ['2', 'Sana tek tavsiyem var: sabırlı ol.'],
                                                    ['3', 'Çantamda üç şey var: kalem, silgi, defter.'],
                                                    ['4', 'Bir karar verdi: Yarın erkenden yola çıkacak.']]}},
                               {'id': 'lgs_v3_bh_19',
                                'difficulty': 'Orta',
                                'metin': 'Aşağıdaki okuma parçasında tabela ve levha yazımları '
                                         'anlatılmaktadır. Hangi satırda yazım yanlışı vardır?',
                                'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                'cevap': '4. satır',
                                'aciklama': "4. satırdaki 'anıtı' değil 'Çanakkale şehitleri anıtı' → saray, "
                                            'köşk, han, kale, köprü, kule, anıt gibi yapı adlarının bütün '
                                            "kelimeleri büyük harfle başlar: 'Çanakkale Şehitleri Anıtı'.",
                                'tur': 'passage',
                                'visual': {'type': 'passage',
                                           'title': 'Okuma Parçası — Kültür Gezisi',
                                           'lines': ['1. İlk durağımız Topkapı Sarayı oldu.',
                                                     "2. Ardından Galata Kulesi'nin çevresini gezdik.",
                                                     '3. Boğaz Köprüsü üzerinden karşıya geçtik.',
                                                     '4. Dönüşte Çanakkale şehitleri anıtı önünde durduk.']}},
                               {'id': 'lgs_v3_bh_20',
                                'difficulty': 'Zor',
                                'metin': "Aşağıdaki çizgi grafiğinde dört denemedeki 'Büyük Harflerin "
                                         "Kullanımı' başarı yüzdeleri verilmiştir. Başarı oranının en çok "
                                         'arttığı aralıkta öğrencinin çözdüğü doğru cümle hangisidir?',
                                'secenekler': ["Marmara Denizi'nde balıkçılık gelişmiştir.",
                                               "Marmara denizi'nde balıkçılık gelişmiştir.",
                                               "Marmara Denizi'nde Balıkçılık gelişmiştir.",
                                               "marmara Denizi'nde balıkçılık gelişmiştir."],
                                'cevap': "Marmara Denizi'nde balıkçılık gelişmiştir.",
                                'aciklama': 'En büyük artış 2. → 3. deneme arasındadır (60 → 85, +25). '
                                            "'Marmara Denizi' özel adı büyük yazılır, ek kesmeyle ayrılır, "
                                            "'balıkçılık' küçük yazılır.",
                                'tur': 'line_chart',
                                'visual': {'type': 'line_chart',
                                           'title': 'Denemelere Göre Başarı Yüzdesi',
                                           'xlabel': 'Deneme',
                                           'ylabel': 'Başarı (%)',
                                           'labels': ['1. Deneme', '2. Deneme', '3. Deneme', '4. Deneme'],
                                           'values': [55, 60, 85, 90],
                                           'color': '#0284C7'}}],
 'Sayıların Yazımı': [{'id': 'lgs_v3_sy_01',
                       'difficulty': 'Kolay',
                       'metin': 'Aşağıdaki afişteki hangi numaralı satırda sayıların yazımıyla ilgili hata '
                                'yapılmıştır?',
                       'secenekler': ['I numaralı satır',
                                      'II numaralı satır',
                                      'III numaralı satır',
                                      'IV numaralı satır'],
                       'cevap': 'II numaralı satır',
                       'aciklama': "II numaralı satırdaki 'Saat 14:30'da' ifadesinde saat ve dakika arasına "
                                   "iki nokta (:) değil nokta (.) konur: '14.30'da'.",
                       'tur': 'poster',
                       'visual': {'type': 'poster',
                                  'title': 'SATRANÇ TURNUVASI',
                                  'subtitle': 'Okul Spor Salonu',
                                  'lines': [('I', 'Turnuvaya 24 öğrenci katılacaktır.'),
                                            ('II', "İlk maç saat 14:30'da başlayacaktır."),
                                            ('III', 'Dereceye giren ilk 3 öğrenciye madalya verilecek.'),
                                            ('IV', 'Yarışma toplam üç tur sürecektir.')]}},
                      {'id': 'lgs_v3_sy_02',
                       'difficulty': 'Orta',
                       'metin': 'Aşağıdaki tabloda dört öğrencinin sıra sayısı yazımları verilmiştir. Hangi '
                                'satırdaki yazım DOĞRUDUR?',
                       'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                       'cevap': '2. satır',
                       'aciklama': "2. satırdaki '8'inci' doğrudur. '2'inci' yanlış (doğrusu 2'nci), '7'nci' "
                                   "değil '7'inci' yanlış, '5.'inci' ise hem nokta hem ek kullanıldığı için "
                                   'yanlıştır.',
                       'tur': 'table',
                       'visual': {'type': 'table',
                                  'title': 'Sıra Sayıları Yazım Tablosu',
                                  'headers': ['Satır', 'Sıra Sayısı', 'Okunuş'],
                                  'rows': [['1', "2'inci", 'ikinci'],
                                           ['2', "8'inci", 'sekizinci'],
                                           ['3', "7'inci", 'yedinci'],
                                           ['4', "5.'inci", 'beşinci']]}},
                      {'id': 'lgs_v3_sy_03',
                       'difficulty': 'Orta',
                       'metin': 'Verilen karar şemasına göre "Üçerşer" değil "Öğrenciler bahçeye üçer üçer '
                                'çıktı." cümlesindeki üleştirme sayısının doğru yazılışı hangisidir?',
                       'secenekler': ["3'er 3'er", 'üçer üçer', '3 er 3 er', '3.er 3.er'],
                       'cevap': 'üçer üçer',
                       'aciklama': 'Üleştirme sayıları (paylaştırma bildiren sayılar) rakamla değil her '
                                   "zaman yazıyla belirtilir: 'üçer üçer', 'beşer', 'altışar'.",
                       'tur': 'diagram',
                       'visual': {'type': 'diagram',
                                  'title': 'Üleştirme Sayıları Kuralı',
                                  'nodes': ['Üleştirme sayıları (birer, ikişer, üçer...)',
                                            "Rakamla YAZILMAZ (2'şer, 5'er YANLIŞ)",
                                            'Her zaman yazıyla yazılır (ikişer, beşer DOĞRU)']}},
                      {'id': 'lgs_v3_sy_04',
                       'difficulty': 'Zor',
                       'metin': "Aşağıdaki sütun grafiğinde bir öğrencinin 'Sayıların Yazımı' deneme "
                                'puanları verilmiştir. Öğrencinin en yüksek puan aldığı denemede doğru '
                                'yaptığı cümle hangisi olabilir?',
                       'secenekler': ['Bankadan onbeş bin lira çekti.',
                                      'Sınıfa on beş yeni sıra alındı.',
                                      "Eskişehir'e 2'şer günlüğüne gittik.",
                                      "Toplantı 09:00'da başladı."],
                       'cevap': 'Sınıfa on beş yeni sıra alındı.',
                       'aciklama': 'Birden fazla kelimeden oluşan sayılar (ticari belgeler/çek/senet '
                                   "dışında) ayrı yazılır: 'on beş'. Diğerlerinde 'onbeş' bitişik, '2'şer' "
                                   "rakamla ve '09:00' iki nokta ile yanlış yazılmıştır.",
                       'tur': 'bar_chart',
                       'visual': {'type': 'bar_chart',
                                  'title': 'Sayıların Yazımı Deneme Puanları',
                                  'xlabel': 'Deneme',
                                  'ylabel': 'Puan',
                                  'labels': ['1. Deneme', '2. Deneme', '3. Deneme', '4. Deneme'],
                                  'values': [70, 80, 95, 85],
                                  'color': '#0EA5E9'}},
                      {'id': 'lgs_v3_sy_05',
                       'difficulty': 'Orta',
                       'metin': 'Aşağıdaki zaman çizelgesinde verilen hangi saatin okunuşuna göre gelen ek '
                                'YANLIŞ yazılmıştır?',
                       'secenekler': ["09.00'da", "13.00'te", "13.00'da", "15.00'te"],
                       'cevap': "13.00'da",
                       'aciklama': "Saat okunurken sıfırlar ('00') okunmaz; '13.00' → 'on üç' olarak okunur. "
                                   "'ç' sert ünsüzünden sonra '-te' eki gelir: '13.00'te'. '13.00'da' "
                                   'yanlıştır.',
                       'tur': 'timeline',
                       'visual': {'type': 'timeline',
                                  'title': 'Etkinlik Saatleri',
                                  'events': [("09.00'da", 'Kayıtlar başlar.'),
                                             ("13.00'te", 'Öğle arası biter.'),
                                             ("13.00'da", 'Atölye çalışması başlar.'),
                                             ("15.00'te", 'Kapanış konuşması yapılır.')]}},
                      {'id': 'lgs_v3_sy_06',
                       'difficulty': 'Kolay',
                       'metin': 'Aşağıdaki kelime kartlarından hangisinde sayıların yazımı DOĞRUDUR?',
                       'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                       'cevap': 'Kart C',
                       'aciklama': "Kart C'deki 'yirmi beş' ayrı yazıldığı için doğrudur. Diğerlerinde oyun "
                                   "adı hariç bitişik yazım ('otuziki'), üleştirme rakamla ('4'er'), ve çift "
                                   "işaret ('6.'ncı') hataları vardır.",
                       'tur': 'word_cards',
                       'visual': {'type': 'word_cards',
                                  'title': 'Sayı Yazım Kartları',
                                  'cards': [('Kart A', 'otuziki sayfa', 'Kontrol'),
                                            ('Kart B', "4'er elma", 'Kontrol'),
                                            ('Kart C', 'yirmi beş kişi', 'Kontrol'),
                                            ('Kart D', "6.'ncı kat", 'Kontrol')]}},
                      {'id': 'lgs_v3_sy_07',
                       'difficulty': 'Zor',
                       'metin': 'Aşağıdaki mesajlaşmada sayıların yazımını kusursuz uygulayan tek öğrenci '
                                'kimdir?',
                       'secenekler': ['Mert', 'Nehir', 'Taha', 'Aylin'],
                       'cevap': 'Aylin',
                       'aciklama': "Mert '15:00' (iki nokta), Nehir '5'şer' (üleştirme rakamla), Taha "
                                   "'üçyüz' (bitişik) hatası yapmıştır. Aylin '3'üncü' ve 'on dört' ile "
                                   'doğru yazmıştır.',
                       'tur': 'chat',
                       'visual': {'type': 'chat',
                                  'title': 'Matematik Grubu',
                                  'messages': [('Mert', "Saat 15:00'te kütüphanede olalım."),
                                               ('Nehir', "Soruları 5'er 5'er çözelim."),
                                               ('Taha', 'Kitap toplam üçyüz sayfaymış.'),
                                               ('Aylin', "Ben 3'üncü bölüme geçtim, on dört soru kaldı.")]}},
                      {'id': 'lgs_v3_sy_08',
                       'difficulty': 'Orta',
                       'metin': 'Aşağıdaki takvimde hangi tarihteki notta sayıların yazımı YANLIŞTIR?',
                       'secenekler': ['1 Eylül', '8 Eylül', '15 Eylül', '22 Eylül'],
                       'cevap': '22 Eylül',
                       'aciklama': "22 Eylül notundaki '5'inci sınıf' doğru, ama nottaki '2'şer kitap' "
                                   "yanlıştır. Üleştirme sayıları yazıyla yazılır: 'ikişer kitap'.",
                       'tur': 'calendar',
                       'visual': {'type': 'calendar',
                                  'title': 'Eylül Ayı Programı',
                                  'month': 'Eylül',
                                  'days': [('1', 'Okullar açılıyor'),
                                           ('8', "10.30'da toplantı"),
                                           ('15', "8'inci sınıf denemesi"),
                                           ('22', "Her öğrenciye 2'şer kitap")]}},
                      {'id': 'lgs_v3_sy_09',
                       'difficulty': 'Zor',
                       'metin': "Aşağıdaki karşılaştırmalı sütun grafiğinde 8/A ve 8/B'nin sayı yazım "
                                "kurallarındaki doğruları verilmiştir. 'Birden fazla kelimeden oluşan "
                                "sayılar'da daha başarılı olan sınıfın doğru örneği hangisidir?",
                       'secenekler': ['8/A — İki bin yirmi altı',
                                      '8/B — İkibinyirmialtı',
                                      '8/A — İkibinyirmi altı',
                                      '8/B — İki binyirmi altı'],
                       'cevap': '8/A — İki bin yirmi altı',
                       'aciklama': "Grafikte 'Çok kelimeli sayılar' sütununda 8/A (18) > 8/B (14). Doğru "
                                   "yazım kelimelerin ayrı yazıldığı 'İki bin yirmi altı'dır.",
                       'tur': 'grouped_bar',
                       'visual': {'type': 'grouped_bar',
                                  'title': 'Sayı Kuralları Başarı Karşılaştırması',
                                  'labels': ['Saatler', 'Çok Kelimeli Sayılar'],
                                  'series1_name': '8/A',
                                  'series1': [15, 18],
                                  'series2_name': '8/B',
                                  'series2': [19, 14]}},
                      {'id': 'lgs_v3_sy_10',
                       'difficulty': 'Orta',
                       'metin': 'Aşağıdaki okuma parçasının hangi satırında sayıların yazımıyla ilgili hata '
                                'vardır?',
                       'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                       'cevap': '3. satır',
                       'aciklama': "3. satırdaki '4'üncü' doğru değil mi? Evet. Dikkat: 3. satırda '4'er "
                                   "dakika' yazmaktadır; üleştirme sayısı rakamla yazılamaz: 'dörder "
                                   "dakika'.",
                       'tur': 'passage',
                       'visual': {'type': 'passage',
                                  'title': 'Okuma Parçası — Koşu Yarışı',
                                  'lines': ["1. Yarışma saat 09.15'te parkta başladı.",
                                            '2. Toplam yüz elli sporcu piste çıktı.',
                                            "3. Gruplar 4'er dakika arayla start aldı.",
                                            "4. Arkadaşımız yarışı 2'nci olarak tamamladı."]}},
                      {'id': 'lgs_v3_sy_11',
                       'difficulty': 'Zor',
                       'metin': "Aşağıdaki tabloda verilen sayılarla ilgili olarak 'adları sayılardan oluşan "
                                "iskambil/oyun adları' kuralına uyan doğru yazım hangisidir?",
                       'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                       'cevap': '1. satır',
                       'aciklama': "Adları sayılardan oluşan oyun adları bitişik yazılır: 'altmışaltı', "
                                   "'ellibir', 'yirmibir', 'dokuztaş', 'beştaş'. Diğer satırlarda normal "
                                   'sayı veya yanlış bitişik yazım vardır.',
                       'tur': 'table',
                       'visual': {'type': 'table',
                                  'title': 'Oyun Adı ve Normal Sayı Tablosu',
                                  'headers': ['Satır', 'Yazım', 'Bağlam'],
                                  'rows': [['1', 'beştaş', 'Çocuk oyunu adı'],
                                           ['2', 'beş taş', 'Çocuk oyunu adı'],
                                           ['3', 'yirmibeş', 'Öğrenci sayısı'],
                                           ['4', 'üç yüzellİ', 'Kitap sayfa sayısı']]}},
                      {'id': 'lgs_v3_sy_12',
                       'difficulty': 'Orta',
                       'metin': "Aşağıdaki çizgi grafiği bir öğrencinin 4 haftada çözdüğü 'Sayıların Yazımı' "
                                'sorularındaki netlerini göstermektedir. En büyük sıçramanın olduğu hafta '
                                'aralığı hangisidir?',
                       'secenekler': ['1. → 2. hafta', '2. → 3. hafta', '3. → 4. hafta', 'Artış hep aynıdır'],
                       'cevap': '2. → 3. hafta',
                       'aciklama': 'Grafiğe göre 1→2 arası +2 (10→12), 2→3 arası +6 (12→18), 3→4 arası +1 '
                                   '(18→19). En büyük sıçrama 2. → 3. hafta arasındadır.',
                       'tur': 'line_chart',
                       'visual': {'type': 'line_chart',
                                  'title': 'Haftalara Göre Net Değişimi (20 Soru)',
                                  'xlabel': 'Hafta',
                                  'ylabel': 'Net',
                                  'labels': ['1. Hafta', '2. Hafta', '3. Hafta', '4. Hafta'],
                                  'values': [10, 12, 18, 19],
                                  'color': '#10B981'}},
                      {'id': 'lgs_v3_sy_13',
                       'difficulty': 'Kolay',
                       'metin': 'Aşağıdaki kelime kartlarının hangisinde yüzde (%) işaretiyle sayı arasında '
                                'boşluk bırakılmadan DOĞRU yazım yapılmıştır?',
                       'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                       'cevap': 'Kart B',
                       'aciklama': 'Yüzde ve binde işaretleri yazılırken sayılarla işaret arasında boşluk '
                                   "bırakılmaz: '%25'.",
                       'tur': 'word_cards',
                       'visual': {'type': 'word_cards',
                                  'title': 'Yüzde Yazım Kartları',
                                  'cards': [('Kart A', '% 25', 'Boşluklu'),
                                            ('Kart B', '%25', 'Bitişik'),
                                            ('Kart C', '25 %', 'Sonda'),
                                            ('Kart D', '25%', 'Sonda bitişik')]}},
                      {'id': 'lgs_v3_sy_14',
                       'difficulty': 'Zor',
                       'metin': "Aşağıdaki şemaya göre 'beş yüz' yerine banka çekinde 'beşyüz' yazılması "
                                'neden doğru kabul edilir?',
                       'secenekler': ['Banka çeklerinde sayıların arasına rakam veya harf eklenmesini '
                                      'önlemek için bitişik yazılır.',
                                      'Tüm sayılar Türkçede bitişik yazılır.',
                                      'Yüz sayısı istisnadır.',
                                      'Çeklerde sadece Romen rakamı kullanılır.'],
                       'cevap': 'Banka çeklerinde sayıların arasına rakam veya harf eklenmesini önlemek için '
                                'bitişik yazılır.',
                       'aciklama': 'Para ile ilgili işlemler ile senet, çek vb. ticari belgelerde geçen '
                                   'sayılar güvenlik amacıyla (değiştirilmesini önlemek için) bitişik '
                                   'yazılır.',
                       'tur': 'diagram',
                       'visual': {'type': 'diagram',
                                  'title': 'Sayıların Bitişik Yazıldığı Özel Durum',
                                  'nodes': ["Normal metin → 'bin beş yüz lira' (AYRI)",
                                            "Çek / senet / ticari belge → 'binbeşyüzlira' (BİTİŞİK)",
                                            'Amaç → Sonradan ekleme/değişiklik yapılmasını önlemek']}},
                      {'id': 'lgs_v3_sy_15',
                       'difficulty': 'Orta',
                       'metin': 'Aşağıdaki tabloda dört basamaklı ve daha büyük sayıların yazımı '
                                "gösterilmiştir. Hangi satırdaki yazım TDK'ye göre en uygun ve okunaklıdır?",
                       'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                       'cevap': '1. satır',
                       'aciklama': 'Dört veya daha çok basamaklı sayılar sondan sayılmak üzere üçlü gruplara '
                                   "ayrılarak yazılır ve aralarına nokta konur: '1.250.000'.",
                       'tur': 'table',
                       'visual': {'type': 'table',
                                  'title': 'Büyük Sayıların Yazımı',
                                  'headers': ['Satır', 'Gösterim', 'Okunuş'],
                                  'rows': [['1', '1.250.000', 'Bir milyon iki yüz elli bin'],
                                           ['2', '1,250,000', 'İngilizce biçim'],
                                           ['3', '1.25.000', 'Hatalı gruplama'],
                                           ['4', '1.250.00', 'Hatalı gruplama']]}},
                      {'id': 'lgs_v3_sy_16',
                       'difficulty': 'Zor',
                       'metin': 'Aşağıdaki afişte geçen Romen rakamı ve tarih kullanımlarından hangisi '
                                'YANLIŞTIR?',
                       'secenekler': ['I', 'II', 'III', 'IV'],
                       'cevap': 'IV',
                       'aciklama': "IV numaralı satırdaki '20'ıncı' ifadesi yanlıştır. '20' (yirmi) ünlüyle "
                                   "bittiği için '-ncı/-nci' eki gelmelidir: '20'nci'.",
                       'tur': 'poster',
                       'visual': {'type': 'poster',
                                  'title': 'TARİH SERGİSİ',
                                  'subtitle': 'Müze Salonu',
                                  'lines': [('I', 'II. Mehmet dönemi eserleri yer alacak.'),
                                            ('II', '19 Mayıs 1919 tarihi ayrı bölümde sergilenecek.'),
                                            ('III', 'XV. yüzyıl haritaları incelenebilecek.'),
                                            ('IV',
                                             "Sergimiz 20'ıncı yüzyılda yaşanan olayları da kapsıyor.")]}},
                      {'id': 'lgs_v3_sy_17',
                       'difficulty': 'Orta',
                       'metin': 'Aşağıdaki sütun grafiğinde bir okulun 4 farklı kulübüne kayıtlı öğrenci '
                                'sayıları verilmiştir. Öğrenci sayısı en az olan kulübün üye sayısının '
                                'yazıyla doğru yazılışı hangisidir?',
                       'secenekler': ['Onsekiz', 'On sekiz', 'On-sekiz', "18'inci"],
                       'cevap': 'On sekiz',
                       'aciklama': 'Grafikte en az üyeye sahip kulüp Satranç (18). Birden fazla kelimeden '
                                   "oluşan sayılar ayrı yazılır: 'On sekiz'.",
                       'tur': 'bar_chart',
                       'visual': {'type': 'bar_chart',
                                  'title': 'Kulüplere Kayıtlı Öğrenci Sayıları',
                                  'xlabel': 'Kulüp',
                                  'ylabel': 'Öğrenci',
                                  'labels': ['Müzik', 'Resim', 'Satranç', 'Spor'],
                                  'values': [24, 30, 18, 36],
                                  'color': '#8B5CF6'}},
                      {'id': 'lgs_v3_sy_18',
                       'difficulty': 'Kolay',
                       'metin': "Aşağıdaki okuma parçasında 'iki sıfırlı saat' yazımıyla ilgili hata hangi "
                                'satırdadır?',
                       'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                       'cevap': '2. satır',
                       'aciklama': "2. satırdaki '15.00'da' ifadesi yanlıştır. Saat okunurken 'on beş' (ş "
                                   "sert ünsüz) olarak okunduğundan ek '-te' olmalıdır: '15.00'te'.",
                       'tur': 'passage',
                       'visual': {'type': 'passage',
                                  'title': 'Okuma Parçası — Okul Gezisi',
                                  'lines': ["1. Sabah 08.00'de okul önünde toplandık.",
                                            "2. Otobüsümüz 15.00'da dönüş için hareket edecek.",
                                            "3. Öğle yemeğimizi 12.00'de yedik.",
                                            '4. Her şey planlandığı gibi güzel geçti.']}},
                      {'id': 'lgs_v3_sy_19',
                       'difficulty': 'Zor',
                       'metin': 'Aşağıdaki mesajlaşmada sayıya getirilen ekin yazımında hata yapan öğrenci '
                                'kimdir?',
                       'secenekler': ['Ece', 'Kaan', 'Sude', 'Mert'],
                       'cevap': 'Sude',
                       'aciklama': "Sude '6'ıncı' yazmıştır. '6' (altı) ünlüyle bittiği için '-ıncı' değil "
                                   "'-ncı' eki gelmelidir: '6'ncı'.",
                       'tur': 'chat',
                       'visual': {'type': 'chat',
                                  'title': 'Yarışma Grubu',
                                  'messages': [('Ece', "Yarışmada 1'inci oldum, çok mutluyum."),
                                               ('Kaan', "Ben de 2'nci sırada bitirdim."),
                                               ('Sude', "Bizim takım 6'ıncı sıraya yükseldi."),
                                               ('Mert', "Gelecek hafta 7'nci tur başlayacak.")]}},
                      {'id': 'lgs_v3_sy_20',
                       'difficulty': 'Orta',
                       'metin': 'Aşağıdaki tabloda dört öğrencinin yazdığı tarih/sayı ifadelerinden hangisi '
                                'DOĞRUDUR?',
                       'secenekler': ['1. öğrenci', '2. öğrenci', '3. öğrenci', '4. öğrenci'],
                       'cevap': '3. öğrenci',
                       'aciklama': "3. öğrencinin yazdığı 'Saat 21.15'te' doğrudur. '1' (14:00 iki nokta), "
                                   "'2' (üleştirme rakamla), '4' (ikiyüz bitişik) hatalıdır.",
                       'tur': 'table',
                       'visual': {'type': 'table',
                                  'title': 'Öğrenci Cevapları Tablosu',
                                  'headers': ['Öğrenci', 'Yazılan İfade'],
                                  'rows': [['1. öğrenci', "Saat 14:00'te buluşalım."],
                                           ['2. öğrenci', "Herkese 3'er kalem verildi."],
                                           ['3. öğrenci', "Film saat 21.15'te başlıyor."],
                                           ['4. öğrenci', 'Bilet fiyatı ikiyüz liraydı.']]}}],
 'Kısaltmaların Yazımı': [{'id': 'lgs_v3_ks_01',
                           'difficulty': 'Kolay',
                           'metin': 'Aşağıdaki sütun grafiğinde bir sınıftaki öğrencilerin kısaltma '
                                    'kurallarındaki doğru sayıları verilmiştir. En başarılı öğrencinin '
                                    'yazdığı doğru kısaltma kullanımı hangisi olabilir?',
                           'secenekler': ["T.D.K.'nın yeni sözlüğü çıktı.",
                                          "TDK'nin yeni sözlüğü çıktı.",
                                          "TDK'nın yeni sözlüğü çıktı.",
                                          "T.D.K.'nin yeni sözlüğü çıktı."],
                           'cevap': "TDK'nin yeni sözlüğü çıktı.",
                           'aciklama': "Türkçede 'k' harfi 'ka' değil 'ke' olarak okunur ('te-de-ke'). Büyük "
                                       'harfli kısaltmalarda son harfin okunuşuna göre ek getirilir: '
                                       "TDK'nin. Kurum kısaltmalarında nokta kullanılmaz.",
                           'tur': 'bar_chart',
                           'visual': {'type': 'bar_chart',
                                      'title': 'Kısaltmalar Testi Doğru Sayıları (10 Soruda)',
                                      'xlabel': 'Öğrenci',
                                      'ylabel': 'Doğru',
                                      'labels': ['Deniz', 'Ozan', 'Selin', 'Bora'],
                                      'values': [9, 6, 7, 5],
                                      'color': '#2563EB'}},
                          {'id': 'lgs_v3_ks_02',
                           'difficulty': 'Orta',
                           'metin': 'Aşağıdaki afişteki hangi numaralı satırda kısaltma veya ekinin '
                                    'yazımıyla ilgili hata vardır?',
                           'secenekler': ['I numaralı satır',
                                          'II numaralı satır',
                                          'III numaralı satır',
                                          'IV numaralı satır'],
                           'cevap': 'II numaralı satır',
                           'aciklama': "II numaralı satırdaki 'T.C.' dışındaki büyük harfli kısaltmalarda "
                                       "nokta kullanılmaz: 'TBMM'ye'. Afişte 'T.B.M.M.'ye' yazıldığı için "
                                       'yanlıştır.',
                           'tur': 'poster',
                           'visual': {'type': 'poster',
                                      'title': 'ANKARA GEZİ DUYURUSU',
                                      'subtitle': '8. Sınıflar',
                                      'lines': [('I', 'Gezimiz T.C. Kültür Bakanlığının izniyle yapılıyor.'),
                                                ('II', "İlk olarak T.B.M.M.'ye ziyarette bulunacağız."),
                                                ('III', "Akşam saatlerinde TRT'nin stüdyolarını gezeceğiz."),
                                                ('IV', 'Rehberimiz Prof. Dr. Ahmet Yılmaz olacaktır.')]}},
                          {'id': 'lgs_v3_ks_03',
                           'difficulty': 'Orta',
                           'metin': "Verilen karar şemasına göre 'cm', 'kg' ve 'L' gibi küçük harfli ölçü "
                                    'kısaltmalarına gelen ekler nasıl yazılmalıdır?',
                           'secenekler': ['Kesme işaretiyle ve harflerin okunuşuna göre',
                                          'Kesme işaretiyle ve sözcüğün okunuşuna göre',
                                          'Nokta konarak ve ek getirilmeden',
                                          'Boşluk bırakılarak'],
                           'cevap': 'Kesme işaretiyle ve sözcüğün okunuşuna göre',
                           'aciklama': 'Küçük harfle yapılan kısaltmalara getirilen eklerde kelimenin '
                                       "okunuşu esas alınır: 'cm'yi' (santimetreyi), 'kg'dan' (kilogramdan), "
                                       "'mm'den' (milimetreden). Ölçü birimlerinde nokta kullanılmaz.",
                           'tur': 'diagram',
                           'visual': {'type': 'diagram',
                                      'title': 'Kısaltmalara Ek Getirme Şeması',
                                      'nodes': ["Büyük harfli kısaltma → Son harfin okunuşuna göre (TDK'nin, "
                                                "TRT'den)",
                                                'Kelime gibi okunan kısaltma → Kısaltmanın okunuşuna göre '
                                                "(TÜBİTAK'a, UNESCO'da)",
                                                'Küçük harfli kısaltma → Sözcüğün açık okunuşuna göre '
                                                "(kg'dan, cm'yi)"]}},
                          {'id': 'lgs_v3_ks_04',
                           'difficulty': 'Zor',
                           'metin': 'Aşağıdaki tabloda verilen dört kısaltmadan hangisinin karşısında yazan '
                                    'ekli biçim YANLIŞTIR?',
                           'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                           'cevap': '3. satır',
                           'aciklama': 'Küçük harfle yapılan kısaltmalara getirilen eklerde sözcüğün okunuşu '
                                       "esas alınır. 'kg' (kilogram) sözcüğüne '-ya' değil '-a' eki gelir: "
                                       "'kg'a'. Bu nedenle 3. satır hatalıdır.",
                           'tur': 'table',
                           'visual': {'type': 'table',
                                      'title': 'Kısaltma ve Ek Eşleştirme Tablosu',
                                      'headers': ['Satır', 'Kısaltma', 'Ekli Biçim'],
                                      'rows': [['1', 'THY', "THY'ye"],
                                               ['2', 'TÜBİTAK', "TÜBİTAK'a"],
                                               ['3', 'kg', "kg'ya"],
                                               ['4', 'T.C.', 'T.C. vatandaşlığı']]}},
                          {'id': 'lgs_v3_ks_05',
                           'difficulty': 'Orta',
                           'metin': 'Aşağıdaki mesajlaşmada kısaltmaların yazımında hata yapan öğrenci '
                                    'kimdir?',
                           'secenekler': ['Kaan', 'Elif', 'Emir', 'Defne'],
                           'cevap': 'Emir',
                           'aciklama': "Emir '100 cm.' yazmıştır. Uluslararası ölçü birimlerinin "
                                       "kısaltmalarında (cm, mm, m, kg, g) sonuna nokta konmaz: '100 cm'.",
                           'tur': 'chat',
                           'visual': {'type': 'chat',
                                      'title': 'Fen Bilimleri Grubu',
                                      'messages': [('Kaan', 'Masa 120 cm uzunluğunda.'),
                                                   ('Elif', 'Kavanozda 2 kg şeker vardı.'),
                                                   ('Emir', 'Benim cetvelim 30 cm. değil.'),
                                                   ('Defne', 'İng. dersinde bunu öğrendik.')]}},
                          {'id': 'lgs_v3_ks_06',
                           'difficulty': 'Kolay',
                           'metin': 'Aşağıdaki kelime kartlarından hangisinde nokta kullanımı DOĞRUDUR?',
                           'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                           'cevap': 'Kart A',
                           'aciklama': "Gelenekleşmiş olarak 'T.C.' (Türkiye Cumhuriyeti) ve 'T.' (Türkçe) "
                                       'kısaltmalarının dışında büyük harfli kısaltmalarda nokta '
                                       "kullanılmaz. Dolayısıyla 'T.C.' doğrudur.",
                           'tur': 'word_cards',
                           'visual': {'type': 'word_cards',
                                      'title': 'Nokta Kullanım Kartları',
                                      'cards': [('Kart A', 'T.C.', 'Kontrol'),
                                                ('Kart B', 'T.H.Y.', 'Kontrol'),
                                                ('Kart C', 'M.E.B.', 'Kontrol'),
                                                ('Kart D', 'T.R.T.', 'Kontrol')]}},
                          {'id': 'lgs_v3_ks_07',
                           'difficulty': 'Zor',
                           'metin': 'Aşağıdaki çizgi grafiği bir öğrencinin 4 haftalık denemede '
                                    "'Kısaltmalar' konusundaki netini göstermektedir. En yüksek nete "
                                    'ulaştığı haftada öğrencinin çözdüğü doğru cümle hangisi olabilir?',
                           'secenekler': ["Bu konuyla ilgili vb.'leri konuşuldu.",
                                          'Bu konuyla ilgili vb.leri konuşuldu.',
                                          'Bu konuyla ilgili v.b. konuşuldu.',
                                          "Bu konuyla ilgili v.b.'leri konuşuldu."],
                           'cevap': 'Bu konuyla ilgili vb.leri konuşuldu.',
                           'aciklama': 'Grafikte en yüksek net 4. haftadadır (19 net). Sonunda nokta bulunan '
                                       "kısaltmalara ('vb.', 'Alm.', 'İng.') getirilen ekler kesme "
                                       "işaretiyle ayrılmaz: 'vb.leri'.",
                           'tur': 'line_chart',
                           'visual': {'type': 'line_chart',
                                      'title': "Haftalara Göre 'Kısaltmalar' Netleri",
                                      'xlabel': 'Hafta',
                                      'ylabel': 'Net',
                                      'labels': ['1. Hafta', '2. Hafta', '3. Hafta', '4. Hafta'],
                                      'values': [12, 14, 17, 19],
                                      'color': '#10B981'}},
                          {'id': 'lgs_v3_ks_08',
                           'difficulty': 'Orta',
                           'metin': 'Aşağıdaki zaman çizelgesindeki hangi saatin notunda kısaltma hatası '
                                    'yapılmıştır?',
                           'secenekler': ['09.00', '11.30', '14.00', '16.30'],
                           'cevap': '14.00',
                           'aciklama': "14.00 notundaki 'TÜBİTAK'ın' değil 'TBMM'na' yazılmıştır. 'TBMM' "
                                       "(te-be-me-me) son harfi 'e' ile okunduğu için '-ne' eki gelmelidir: "
                                       "'TBMM'ne'.",
                           'tur': 'timeline',
                           'visual': {'type': 'timeline',
                                      'title': 'Resmî Ziyaret Programı',
                                      'events': [('09.00', "TÜBİTAK'a proje başvurusu yapıldı."),
                                                 ('11.30', 'Prof. Dr. Ayşe Kaya ile görüşüldü.'),
                                                 ('14.00', "Okulumuz adına TBMM'na mektup yollandı."),
                                                 ('16.30', "TRT'den gelen ekip çekimi tamamladı.")]}},
                          {'id': 'lgs_v3_ks_09',
                           'difficulty': 'Zor',
                           'metin': "Aşağıdaki karşılaştırmalı sütun grafiğinde iki sınıfın 'Kurum "
                                    "kısaltmaları' ve 'Ölçü birimleri' sorularındaki doğru sayıları "
                                    'verilmiştir. Ölçü birimlerinde daha iyi olan sınıfın doğru örneği '
                                    'hangisidir?',
                           'secenekler': ['8/A — 5 kg. elma',
                                          "8/B — 5 kg'ı",
                                          "8/A — 5 kg'si",
                                          "8/B — 5 kg.'ı"],
                           'cevap': "8/B — 5 kg'ı",
                           'aciklama': "Grafikte 'Ölçü birimleri' sütununda 8/B (19) > 8/A (14). 'kg' "
                                       "(kilogram) sözcüğün okunuşuna göre ek alır: '5 kg'ı' (beş "
                                       'kilogramı).',
                           'tur': 'grouped_bar',
                           'visual': {'type': 'grouped_bar',
                                      'title': 'Kısaltma Türlerine Göre Başarı',
                                      'labels': ['Kurum Kısaltmaları', 'Ölçü Birimleri'],
                                      'series1_name': '8/A',
                                      'series1': [18, 14],
                                      'series2_name': '8/B',
                                      'series2': [15, 19]}},
                          {'id': 'lgs_v3_ks_10',
                           'difficulty': 'Orta',
                           'metin': 'Aşağıdaki okuma parçasının hangi satırında kısaltma hatası yapılmıştır?',
                           'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                           'cevap': '3. satır',
                           'aciklama': "3. satırdaki 'kr.' (kuruş) kısaltmasından sonra kesme işareti "
                                       "konmaz, nokta vardır. Satırda '50 kr.'a' yazıldığı için yanlıştır: "
                                       "'50 kr.a' olmalıdır.",
                           'tur': 'passage',
                           'visual': {'type': 'passage',
                                      'title': 'Okuma Parçası — Kırtasiye Notu',
                                      'lines': ['1. Kalemin boyu yaklaşık 15 cm kadardı.',
                                                '2. Defterin ağırlığı 200 g olarak ölçüldü.',
                                                "3. Etiketteki fiyat 50 kr.'a indirilmişti.",
                                                '4. Satıştan Av. Kemal Bey de bilgi aldı.']}},
                          {'id': 'lgs_v3_ks_11',
                           'difficulty': 'Kolay',
                           'metin': 'Aşağıdaki takvimde hangi tarihteki notta kısaltma yazımı YANLIŞTIR?',
                           'secenekler': ['6 Ekim', '13 Ekim', '20 Ekim', '27 Ekim'],
                           'cevap': '13 Ekim',
                           'aciklama': "13 Ekim notundaki 'T.D.K.' noktalı yazıldığı için yanlıştır. Kurum "
                                       "kısaltmalarında nokta kullanılmaz: 'TDK'.",
                           'tur': 'calendar',
                           'visual': {'type': 'calendar',
                                      'title': 'Ekim Ayı Etkinlikleri',
                                      'month': 'Ekim',
                                      'days': [('6', 'MEB duyurusu geldi'),
                                               ('13', 'T.D.K. yarışması başladı'),
                                               ('20', 'Dr. Demir seminere geliyor'),
                                               ('27', 'THY ile Ankara uçuşu')]}},
                          {'id': 'lgs_v3_ks_12',
                           'difficulty': 'Zor',
                           'metin': "Aşağıdaki tabloda verilen 'numara' ve 'yüzyıl' kısaltmalarından hangisi "
                                    'DOĞRU yazılmıştır?',
                           'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                           'cevap': '2. satır',
                           'aciklama': "Numara sözcüğünün kısaltması 'No.' şeklindedir ve gelen ek kesmeyle "
                                       "ayrılmadan nokta sonrasına yazılır: 'No.lu' (numaralı). 'yy.' ise "
                                       "noktalıdır ('yy' noktasız yanlış).",
                           'tur': 'table',
                           'visual': {'type': 'table',
                                      'title': 'Yaygın Kısaltmalar Tablosu',
                                      'headers': ['Satır', 'Kısaltma Kullanımı', 'Anlamı'],
                                      'rows': [['1', "no'lu daire", 'numaralı daire'],
                                               ['2', 'No.lu daire', 'numaralı daire'],
                                               ['3', '19. yy', '19. yüzyıl'],
                                               ['4', 'Prof dr.', 'Profesör Doktor']]}},
                          {'id': 'lgs_v3_ks_13',
                           'difficulty': 'Orta',
                           'metin': 'Aşağıdaki kelime kartlarında kısaltmaların ekli yazılışları '
                                    'verilmiştir. Hangi karttaki kısaltma KENDİ OKUNUŞUNA göre (kelime gibi) '
                                    'ek almıştır?',
                           'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                           'cevap': 'Kart C',
                           'aciklama': "Kart C'deki 'UNESCO'ya' kısaltması bir sözcük gibi okunduğu için "
                                       "bütünün okunuşuna göre ek almıştır. 'TDK', 'TRT' ve 'THY' ise son "
                                       'harfin okunuşuna göre ek alır.',
                           'tur': 'word_cards',
                           'visual': {'type': 'word_cards',
                                      'title': 'Ek Alma Biçimleri',
                                      'cards': [('Kart A', "TDK'den", 'Harf/Kelime'),
                                                ('Kart B', "TRT'ye", 'Harf/Kelime'),
                                                ('Kart C', "UNESCO'ya", 'Harf/Kelime'),
                                                ('Kart D', "THY'nin", 'Harf/Kelime')]}},
                          {'id': 'lgs_v3_ks_14',
                           'difficulty': 'Zor',
                           'metin': 'Aşağıdaki sütun grafiğinde bir sınıftaki öğrencilerin en sık yaptığı '
                                    'kısaltma hataları gösterilmiştir. En çok hata yapılan kurala göre doğru '
                                    'kullanım hangisidir?',
                           'secenekler': ["TDK'nin", "kg'dan", 'T.C.', 'Prof.'],
                           'cevap': "TDK'nin",
                           'aciklama': "Grafiğe göre en çok hata (20 öğrenci) 'k' harfini 'ka' diye okuyup "
                                       "'TDK'nın' yazmaktan kaynaklanmaktadır. Doğrusu 'TDK'nin'dir.",
                           'tur': 'bar_chart',
                           'visual': {'type': 'bar_chart',
                                      'title': 'En Sık Yapılan Kısaltma Hataları',
                                      'xlabel': 'Hata Türü',
                                      'ylabel': 'Öğrenci',
                                      'labels': ["TDK'nın", 'cm. nokta', 'T.B.M.M.', "Dr.'un"],
                                      'values': [20, 7, 8, 5],
                                      'color': '#F59E0B'}},
                          {'id': 'lgs_v3_ks_15',
                           'difficulty': 'Orta',
                           'metin': 'Aşağıdaki afişte geçen hangi unvan kısaltması YANLIŞ yazılmıştır?',
                           'secenekler': ['I', 'II', 'III', 'IV'],
                           'cevap': 'III',
                           'aciklama': "III numaralı satırdaki 'av.' küçük harfle yazıldığı için yanlıştır. "
                                       "Özel ad/unvan kısaltmaları büyük harfle başlar: 'Av.' (Avukat).",
                           'tur': 'poster',
                           'visual': {'type': 'poster',
                                      'title': 'MESLEK TANITIM GÜNÜ',
                                      'subtitle': 'Konuşmacı Listesi',
                                      'lines': [('I', 'Dr. Selim Arslan — Tıp'),
                                                ('II', 'Prof. Leyla Yılmaz — Eğitim'),
                                                ('III', 'av. Mehmet Çetin — Hukuk'),
                                                ('IV', 'Mimar Canan Öztürk — Tasarım')]}},
                          {'id': 'lgs_v3_ks_16',
                           'difficulty': 'Zor',
                           'metin': "Aşağıdaki şemaya göre 'TSK', 'RTÜK' ve 'OTOBÜS' (kısaltma değil) içinde "
                                    "'RTÜK'e' doğru yazımını belirleyen kural hangisidir?",
                           'secenekler': ["Son harfin okunuşu ('ke') esas alınır.",
                                          'Kelime gibi okunabildiği için kısaltmanın okunuşu esas alınır.',
                                          'Açık hâlinin okunuşu esas alınır.',
                                          'Kesme işareti kullanılmaz.'],
                           'cevap': 'Kelime gibi okunabildiği için kısaltmanın okunuşu esas alınır.',
                           'aciklama': "'RTÜK' kelime gibi okunduğu için ('rütük') ek buna göre gelir: "
                                       "'RTÜK'e' (RTÜK'ü değil / ünlüsü uyumlu).",
                           'tur': 'diagram',
                           'visual': {'type': 'diagram',
                                      'title': 'RTÜK, BOTAŞ, ASELSAN Kuralı',
                                      'nodes': ['Harf harf okunmayan, kelime gibi okunan kısaltmalar:',
                                                "ASELSAN'a, BOTAŞ'ın, RTÜK'e, TÜBİTAK'ın",
                                                'Ek → Kısaltmanın bütün hâlinin okunuşuna göre!']}},
                          {'id': 'lgs_v3_ks_17',
                           'difficulty': 'Orta',
                           'metin': "Aşağıdaki okuma parçasında 'm' (metre) ve 'L' (litre) kısaltmalarından "
                                    'hangisinde hata yapılmıştır?',
                           'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                           'cevap': '2. satır',
                           'aciklama': "2. satırdaki '5 L.' yerine noktasız '5 L' yazılmalıdır. Uluslararası "
                                       'ölçü birimlerinin sonuna nokta konmaz.',
                           'tur': 'passage',
                           'visual': {'type': 'passage',
                                      'title': 'Okuma Parçası — Deney Raporu',
                                      'lines': ["1. Deney tüpüne 20 cm'lik bir cetvelle baktık.",
                                                '2. Kaba toplam 5 L. saf su eklendi.',
                                                '3. Tahta blok 3 kg ağırlığındaydı.',
                                                '4. Mesafe 2 m olarak kaydedildi.']}},
                          {'id': 'lgs_v3_ks_18',
                           'difficulty': 'Zor',
                           'metin': 'Aşağıdaki tabloda dört cümledeki kısaltmalara getirilen ekler '
                                    'gösterilmiştir. Hangi satırdaki cümlede birden fazla kısaltma hatası '
                                    'vardır?',
                           'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                           'cevap': '4. satır',
                           'aciklama': "4. satırda hem 'T.D.K.' (noktalı) hem de ''nın' (k → ke olmalıydı, "
                                       "yani TDK'nin) olmak üzere iki hata birden vardır.",
                           'tur': 'table',
                           'visual': {'type': 'table',
                                      'title': 'Cümle İnceleme Tablosu',
                                      'headers': ['Satır', 'Cümle'],
                                      'rows': [['1', "MEB'den yeni yazı geldi."],
                                               ['2', "Olimpiyatlara ABD'den sporcu katıldı."],
                                               ['3', "3 km'den fazla yürüdük."],
                                               ['4', "T.D.K.'nın sözlüğünü açtık."]]}},
                          {'id': 'lgs_v3_ks_19',
                           'difficulty': 'Orta',
                           'metin': "Aşağıdaki mesajlaşmada 'm' kısaltmasının üstel (metrekare) yazımını "
                                    'doğru yapan öğrenci kimdir?',
                           'secenekler': ['Tuna', 'İlayda', 'Rüzgar', 'Nil'],
                           'cevap': 'Nil',
                           'aciklama': 'Üslü ifadelerde (m², cm³) kesme işareti kullanılmaz, ek doğrudan '
                                       "üstel ifadenin okunuşuna göre yazılır: 'm²ye' (metrekareye).",
                           'tur': 'chat',
                           'visual': {'type': 'chat',
                                      'title': 'Mimari Proje Grubu',
                                      'messages': [('Tuna', "Salon yaklaşık 40 m²'lik bir alan."),
                                                   ('İlayda', "Bahçe 100 m².'yi geçiyor."),
                                                   ('Rüzgar', "Oda 15 m2'ye sığmıyor."),
                                                   ('Nil', 'Toplam 155 m²lik bir ev tasarladık.')]}},
                          {'id': 'lgs_v3_ks_20',
                           'difficulty': 'Orta',
                           'metin': "Aşağıdaki çizgi grafiğinde dört sınıfın 'Kısaltmaların Yazımı' başarı "
                                    'ortalamaları verilmiştir. En yüksek ve en düşük sınıf arasındaki fark '
                                    'kaçtır?',
                           'secenekler': ['15', '20', '25', '30'],
                           'cevap': '25',
                           'aciklama': 'Grafikte en yüksek %90 (8/D), en düşük %65 (8/A). Fark: 90 - 65 = '
                                       "25'tir.",
                           'tur': 'line_chart',
                           'visual': {'type': 'line_chart',
                                      'title': "Sınıfların 'Kısaltmalar' Başarı Ortalamaları",
                                      'xlabel': 'Sınıf',
                                      'ylabel': 'Başarı (%)',
                                      'labels': ['8/A', '8/B', '8/C', '8/D'],
                                      'values': [65, 75, 80, 90],
                                      'color': '#7C3AED'}}],
 'Sık Karıştırılan Sözcükler': [{'id': 'lgs_v3_sk_01',
                                 'difficulty': 'Kolay',
                                 'metin': "Aşağıdaki kelime kartlarının hangisindeki sözcük TDK'ye göre "
                                          'DOĞRU yazılmıştır?',
                                 'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                                 'cevap': 'Kart C',
                                 'aciklama': "'Orijinal' sözcüğü doğru yazılmıştır. Diğerlerinin doğru "
                                             "yazılışı: 'herkes', 'yalnız', 'şoför'.",
                                 'tur': 'word_cards',
                                 'visual': {'type': 'word_cards',
                                            'title': 'Sık Yanlış Yazılan Sözcükler',
                                            'cards': [('Kart A', 'herkez', 'Kontrol'),
                                                      ('Kart B', 'yanlız', 'Kontrol'),
                                                      ('Kart C', 'orijinal', 'Kontrol'),
                                                      ('Kart D', 'şöför', 'Kontrol')]}},
                                {'id': 'lgs_v3_sk_02',
                                 'difficulty': 'Orta',
                                 'metin': 'Aşağıdaki okul afişindeki hangi numaralı satırda sık karıştırılan '
                                          'bir sözcük YANLIŞ yazılmıştır?',
                                 'secenekler': ['I numaralı satır',
                                                'II numaralı satır',
                                                'III numaralı satır',
                                                'IV numaralı satır'],
                                 'cevap': 'II numaralı satır',
                                 'aciklama': "II numaralı satırdaki 'eşortman' yanlıştır; doğrusu 'eşofman' "
                                             'olmalıdır.',
                                 'tur': 'poster',
                                 'visual': {'type': 'poster',
                                            'title': 'BEDEN EĞİTİMİ DUYURUSU',
                                            'subtitle': 'Spor Salonu Kuralları',
                                            'lines': [('I', 'Yarışmaya herkes zamanında katılacaktır.'),
                                                      ('II', 'Öğrencilerin eşortman giymesi zorunludur.'),
                                                      ('III', 'Salonda yalnızca spor ayakkabı kullanılır.'),
                                                      ('IV', 'Programda sürpriz bir etkinlik vardır.')]}},
                                {'id': 'lgs_v3_sk_03',
                                 'difficulty': 'Orta',
                                 'metin': "Aşağıdaki tabloda dört öğrencinin yazdığı sözcükler ve TDK'ye "
                                          'göre doğrusu karşılaştırılmıştır. Hangi satırdaki eşleştirme '
                                          'YANLIŞTIR?',
                                 'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                 'cevap': '4. satır',
                                 'aciklama': "4. satırda 'tıraş' sözcüğü doğru hâli 'traş' olarak "
                                             "gösterilmiş; oysa TDK'ye göre doğru yazım 'tıraş'tır.",
                                 'tur': 'table',
                                 'visual': {'type': 'table',
                                            'title': 'Yanlış → Doğru Tablosu',
                                            'headers': ['Satır', 'Yaygın Hata', 'Verilen Doğru'],
                                            'rows': [['1', 'süpriz', 'sürpriz'],
                                                     ['2', 'kirbit', 'kibrit'],
                                                     ['3', 'yalnış', 'yanlış'],
                                                     ['4', 'tıraş', 'traş']]}},
                                {'id': 'lgs_v3_sk_04',
                                 'difficulty': 'Zor',
                                 'metin': 'Aşağıdaki sütun grafiğinde bir sınıfta en çok yanlış yazılan dört '
                                          'sözcük verilmiştir. Grafiğe göre öğrencilerin en çok hata yaptığı '
                                          'sözcüğün DOĞRU yazılışı hangisidir?',
                                 'secenekler': ['Sürpriz', 'Laboratuvar', 'Kılavuz', 'Antrenman'],
                                 'cevap': 'Laboratuvar',
                                 'aciklama': 'Grafiğe göre en çok hata yapılan sözcük (22 öğrenci) '
                                             "'Laboratuvar'dır ('labaratuar' veya 'laboratuar' yanlıştır).",
                                 'tur': 'bar_chart',
                                 'visual': {'type': 'bar_chart',
                                            'title': 'Sınıfta En Çok Yanlış Yazılan Sözcükler',
                                            'xlabel': 'Sözcük',
                                            'ylabel': 'Hata Sayısı',
                                            'labels': ['Sürpriz', 'Laboratuvar', 'Kılavuz', 'Antrenman'],
                                            'values': [9, 22, 13, 15],
                                            'color': '#EC4899'}},
                                {'id': 'lgs_v3_sk_05',
                                 'difficulty': 'Orta',
                                 'metin': 'Aşağıdaki mesajlaşmada yazım yanlışı yapan öğrencilerin tamamı '
                                          'hangi seçenekte verilmiştir?',
                                 'secenekler': ['Yalnız Kerem',
                                                'Kerem ve Melis',
                                                'Melis ve Sarp',
                                                'Kerem, Melis ve Sarp'],
                                 'cevap': 'Kerem ve Melis',
                                 'aciklama': "Kerem 'kıravat' (doğrusu: 'kravat'), Melis 'poğaça' yerine "
                                             "'puaça' (doğrusu: 'poğaça') yazmıştır. Sarp ('makine') ve Ela "
                                             "('çikolata') doğru yazmıştır.",
                                 'tur': 'chat',
                                 'visual': {'type': 'chat',
                                            'title': 'Doğum Günü Grubu',
                                            'messages': [('Kerem', 'Törende yeni kıravat takacağım.'),
                                                         ('Melis', 'Fırından taze puaça aldım, getiriyorum.'),
                                                         ('Sarp', 'Fotoğraf makinesi bende, unutmam.'),
                                                         ('Ela', 'Ben de bol çikolata alıyorum.')]}},
                                {'id': 'lgs_v3_sk_06',
                                 'difficulty': 'Kolay',
                                 'metin': "Aşağıdaki karar şemasına göre 'yalnız' (yalkın/tek) ve 'yanlış' "
                                          '(hatalı) sözcüklerini karıştırmamak için hangi kök bilgisi '
                                          'kullanılır?',
                                 'secenekler': ['yalnız ← yalın | yanlış ← yanılmak',
                                                'yalnız ← yanılmak | yanlış ← yalın',
                                                "İkisi de 'yan' kökünden gelir.",
                                                'İkisi de aynı anlama gelir.'],
                                 'cevap': 'yalnız ← yalın | yanlış ← yanılmak',
                                 'aciklama': "'Yalnız' sözcüğü 'yalın' (tek, sade) kökünden, 'yanlış' "
                                             "sözcüğü ise 'yanılmak' (hata yapmak) kökünden türemiştir.",
                                 'tur': 'diagram',
                                 'visual': {'type': 'diagram',
                                            'title': 'Köke Bak, Doğru Yaz!',
                                            'nodes': ['yalın → yal(ı)n + ız = YALNIZ (tek başına)',
                                                      'yanıl- → yan(ı)l + ış = YANLIŞ (hatalı)',
                                                      "İpucu: Önce 'l', sonra 'n' → YALNIZ | Önce 'n', sonra "
                                                      "'l' → YANLIŞ"]}},
                                {'id': 'lgs_v3_sk_07',
                                 'difficulty': 'Zor',
                                 'metin': 'Aşağıdaki okuma parçasının hangi satırında sık karıştırılan '
                                          'sözcük yazımı YANLIŞTIR?',
                                 'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                 'cevap': '3. satır',
                                 'aciklama': "3. satırdaki 'meyva' yazımı yanlıştır; TDK'ye göre doğru yazım "
                                             "'meyve'dir.",
                                 'tur': 'passage',
                                 'visual': {'type': 'passage',
                                            'title': 'Okuma Parçası — Pazar Alışverişi',
                                            'lines': ['1. Sabah erken saatte pazardan taze sebze aldık.',
                                                      '2. Satıcı poşetlere birer kilo patates ve soğan '
                                                      'koydu.',
                                                      '3. Ayrıca çocuklar için mevsimlik meyva seçtik.',
                                                      '4. Dönüşte yolumuzun üstündeki eczaneye uğradık.']}},
                                {'id': 'lgs_v3_sk_08',
                                 'difficulty': 'Orta',
                                 'metin': 'Aşağıdaki zaman çizelgesindeki hangi saatin notunda yazım yanlışı '
                                          'vardır?',
                                 'secenekler': ['08.00', '12.00', '15.30', '19.00'],
                                 'cevap': '15.30',
                                 'aciklama': "15.30 notundaki 'antreman' yanlıştır; doğrusu 'antrenman' "
                                             'olmalıdır.',
                                 'tur': 'timeline',
                                 'visual': {'type': 'timeline',
                                            'title': 'Sporcu Öğrencinin Günü',
                                            'events': [('08.00', 'Kahvaltıda bol protein tükettim.'),
                                                       ('12.00', 'Öğle arası dinlenme ve yürüyüş.'),
                                                       ('15.30', 'Sahada iki saatlik antreman yapıldı.'),
                                                       ('19.00', 'Egzersiz sonrası kitap okudum.')]}},
                                {'id': 'lgs_v3_sk_09',
                                 'difficulty': 'Zor',
                                 'metin': "Aşağıdaki çizgi grafiği bir öğrencinin 4 haftalık denemede 'Sık "
                                          "Karıştırılan Sözcükler' konusundaki başarı yüzdesini "
                                          'göstermektedir. En yüksek başarıya ulaştığı haftada çözdüğü doğru '
                                          'cümle hangisidir?',
                                 'secenekler': ['Maalesef biletler tükenmiş, çok üzgünüz.',
                                                'Malesef biletler tükenmiş, çok üzgünüz.',
                                                'Maalesef biletler tükenmiş, herkez üzgün.',
                                                'Malesef biletler tükenmiş, şöför gitti.'],
                                 'cevap': 'Maalesef biletler tükenmiş, çok üzgünüz.',
                                 'aciklama': "Doğru yazım çift 'a' ile 'maalesef'tir. Diğer seçeneklerde "
                                             "'malesef', 'herkez' ve 'şöför' hataları vardır.",
                                 'tur': 'line_chart',
                                 'visual': {'type': 'line_chart',
                                            'title': 'Haftalık Başarı Yüzdesi',
                                            'xlabel': 'Hafta',
                                            'ylabel': 'Başarı (%)',
                                            'labels': ['1. Hafta', '2. Hafta', '3. Hafta', '4. Hafta'],
                                            'values': [55, 65, 80, 95],
                                            'color': '#0EA5E9'}},
                                {'id': 'lgs_v3_sk_10',
                                 'difficulty': 'Orta',
                                 'metin': 'Aşağıdaki takvimde hangi tarihteki notta yazım yanlışı vardır?',
                                 'secenekler': ['3 Kasım', '10 Kasım', '17 Kasım', '24 Kasım'],
                                 'cevap': '17 Kasım',
                                 'aciklama': "17 Kasım notundaki 'klavuz' yanlıştır; doğrusu 'kılavuz' "
                                             'olmalıdır.',
                                 'tur': 'calendar',
                                 'visual': {'type': 'calendar',
                                            'title': 'Kasım Ayı Notları',
                                            'month': 'Kasım',
                                            'days': [('3', 'Tiyatro provası var'),
                                                     ('10', "Atatürk'ü anma töreni"),
                                                     ('17', 'Yeni sınav klavuzu yayımlandı'),
                                                     ('24', 'Öğretmenler Günü kutlaması')]}},
                                {'id': 'lgs_v3_sk_11',
                                 'difficulty': 'Zor',
                                 'metin': "Aşağıdaki karşılaştırmalı sütun grafiğinde iki sınıfın 'ünlü "
                                          "düşmesi/türemesi' ve 'yabancı kökenli sözcükler'deki başarıları "
                                          'verilmiştir. Yabancı kökenli sözcüklerde daha başarılı sınıfın '
                                          'doğru örneği hangisidir?',
                                 'secenekler': ['8/A — Aksessuar',
                                                '8/B — Aksesuar',
                                                '8/A — Kolleksiyon',
                                                '8/B — Entellektüel'],
                                 'cevap': '8/B — Aksesuar',
                                 'aciklama': "Grafikte 'Yabancı kökenli sözcükler'de 8/B (18) > 8/A (12). "
                                             "Doğru yazım 'aksesuar'dır ('koleksiyon' ve 'entelektüel' tek "
                                             "'l' ile yazılır).",
                                 'tur': 'grouped_bar',
                                 'visual': {'type': 'grouped_bar',
                                            'title': 'Sözcük Türlerine Göre Başarı',
                                            'labels': ['Türkçe Sözcükler', 'Yabancı Kökenli'],
                                            'series1_name': '8/A',
                                            'series1': [17, 12],
                                            'series2_name': '8/B',
                                            'series2': [15, 18]}},
                                {'id': 'lgs_v3_sk_12',
                                 'difficulty': 'Orta',
                                 'metin': 'Aşağıdaki tabloda dört sözcüğün doğru yazımları kontrol '
                                          'edilmiştir. Hangi satırdaki sözcük YANLIŞ yazılmıştır?',
                                 'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                 'cevap': '2. satır',
                                 'aciklama': "2. satırdaki 'dinazor' yanlıştır; doğrusu 'dinozor' olmalıdır.",
                                 'tur': 'table',
                                 'visual': {'type': 'table',
                                            'title': 'Sözcük Yazım Kontrol Tablosu',
                                            'headers': ['Satır', 'Sözcük', 'Kategori'],
                                            'rows': [['1', 'karnabahar', 'Yiyecek'],
                                                     ['2', 'dinazor', 'Tarih öncesi canlı'],
                                                     ['3', 'sarhoş', 'Sıfat'],
                                                     ['4', 'sarımsak', 'Yiyecek']]}},
                                {'id': 'lgs_v3_sk_13',
                                 'difficulty': 'Kolay',
                                 'metin': "Aşağıdaki kelime kartlarının hangisindeki 'sağlık / gündelik' "
                                          'sözcüğü YANLIŞ yazılmıştır?',
                                 'secenekler': ['Kart A', 'Kart B', 'Kart C', 'Kart D'],
                                 'cevap': 'Kart B',
                                 'aciklama': "Kart B'deki 'şarz' yanlıştır; doğru yazım 'şarj'dır.",
                                 'tur': 'word_cards',
                                 'visual': {'type': 'word_cards',
                                            'title': 'Günlük Hayatta Sık Kullanılanlar',
                                            'cards': [('Kart A', 'egzoz', 'Kontrol'),
                                                      ('Kart B', 'şarz', 'Kontrol'),
                                                      ('Kart C', 'staj', 'Kontrol'),
                                                      ('Kart D', 'alerji', 'Kontrol')]}},
                                {'id': 'lgs_v3_sk_14',
                                 'difficulty': 'Zor',
                                 'metin': 'Aşağıdaki afişte geçen sözcüklerden kaç tanesi YANLIŞ '
                                          'yazılmıştır?',
                                 'secenekler': ['1', '2', '3', '4'],
                                 'cevap': '2',
                                 'aciklama': "I: 'sürpriz' (doğru), II: 'pijama' (doğru). III: 'espiri' "
                                             "yanlıştır (doğrusu: 'espri'). IV: 'kirbit' yanlıştır (doğrusu: "
                                             "'kibrit'). Toplam 2 yazım yanlışı vardır.",
                                 'tur': 'poster',
                                 'visual': {'type': 'poster',
                                            'title': 'TİYATRO GECESİ',
                                            'subtitle': 'Okul Gösterisi',
                                            'lines': [('I', 'Finalde sürpriz bir oyun sahnelenecek.'),
                                                      ('II', 'Oyuncular pijama kostümüyle çıkacak.'),
                                                      ('III', 'Seyirciyi güldüren bol espiri olacak.'),
                                                      ('IV', 'Sahne ışığı için kirbit kullanılmayacak.')]}},
                                {'id': 'lgs_v3_sk_15',
                                 'difficulty': 'Orta',
                                 'metin': "Aşağıdaki okuma parçasının hangi satırında 'ünlü/ünsüz' hatası "
                                          'olan bir sözcük vardır?',
                                 'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                 'cevap': '4. satır',
                                 'aciklama': "4. satırdaki 'çember' yerine 'çenber' yazılmıştır; doğrusu "
                                             "'çember' olmalıdır ('b' sesi 'n'yi 'm'ye dönüştürür).",
                                 'tur': 'passage',
                                 'visual': {'type': 'passage',
                                            'title': 'Okuma Parçası — Geometri Dersi',
                                            'lines': ['1. Öğretmenimiz tahtaya büyük bir kare çizdi.',
                                                      '2. Ardından cetvelle paralel iki doğru gösterdi.',
                                                      '3. İç açıları toplamını birlikte hesapladık.',
                                                      '4. Son olarak pergel ile düzgün bir çenber '
                                                      'oluşturduk.']}},
                                {'id': 'lgs_v3_sk_16',
                                 'difficulty': 'Zor',
                                 'metin': "Aşağıdaki tabloda verilen 'eş sesli / yakın yazılışlı' "
                                          'sözcüklerden hangisinin açıklaması YANLIŞ verilmiştir?',
                                 'secenekler': ['1. satır', '2. satır', '3. satır', '4. satır'],
                                 'cevap': '3. satır',
                                 'aciklama': "3. satırdaki 'şevkat' sözcüğü yanlıştır; TDK'ye göre doğru "
                                             "yazım 'şefkat'tir. Diğer satırlardaki sözcükler doğru "
                                             'yazılmıştır.',
                                 'tur': 'table',
                                 'visual': {'type': 'table',
                                            'title': 'TDK Esas Yazım Tablosu',
                                            'headers': ['Satır', 'Sözcük', 'Verilen Durum'],
                                            'rows': [['1', 'pembe', 'Doğru'],
                                                     ['2', 'tembel', 'Doğru'],
                                                     ['3', 'şevkat', 'Doğru'],
                                                     ['4', 'süveter', 'Doğru']]}},
                                {'id': 'lgs_v3_sk_17',
                                 'difficulty': 'Orta',
                                 'metin': 'Aşağıdaki sütun grafiğinde bir sınıftaki öğrencilerin hangi '
                                          'konuda daha fazla soru çözdüğü gösterilmiştir. En az soru çözülen '
                                          'konuya uygun doğru sözcük hangisidir?',
                                 'secenekler': ['Sömestir', 'Sömestr', 'Pardösü', 'Tolerans'],
                                 'cevap': 'Pardösü',
                                 'aciklama': "Grafiğe göre en az soru çözülen kategori 'Giyim/Eşya' (20 "
                                             "soru). Bu gruba ait doğru yazım 'pardösü'dür.",
                                 'tur': 'bar_chart',
                                 'visual': {'type': 'bar_chart',
                                            'title': 'Çözülen Soru Sayıları',
                                            'xlabel': 'Kategori',
                                            'ylabel': 'Soru',
                                            'labels': ['Bilim', 'Spor', 'Giyim/Eşya', 'Yiyecek'],
                                            'values': [45, 35, 20, 40],
                                            'color': '#14B8A6'}},
                                {'id': 'lgs_v3_sk_18',
                                 'difficulty': 'Zor',
                                 'metin': "Aşağıdaki mesajlaşmada doğru yazılmış 'yabancı kökenli' sözcüğü "
                                          'kullanan tek öğrenci kimdir?',
                                 'secenekler': ['Berk', 'Ceyda', 'Ilgaz', 'Eda'],
                                 'cevap': 'Eda',
                                 'aciklama': "Berk 'komidin' (doğrusu: 'komodin'), Ceyda 'restorant' "
                                             "(doğrusu: 'restoran'), Ilgaz 'sandaviç' (doğrusu: 'sandviç') "
                                             "yazmıştır. Eda 'katalog' sözcüğünü doğru yazmıştır.",
                                 'tur': 'chat',
                                 'visual': {'type': 'chat',
                                            'title': 'Ev ve Alışveriş Grubu',
                                            'messages': [('Berk', 'Yatağın yanına yeni bir komidin aldık.'),
                                                         ('Ceyda',
                                                          'Akşam güzel bir restorantta yemek yiyelim.'),
                                                         ('Ilgaz', 'Yol için taze bir sandaviç hazırladım.'),
                                                         ('Eda',
                                                          'Ben de mağazanın yeni katalogunu inceledim.')]}},
                                {'id': 'lgs_v3_sk_19',
                                 'difficulty': 'Orta',
                                 'metin': "Aşağıdaki şemaya göre 'n-m çatışması' (dudak ünsüzü benzeşmesi) "
                                          'kuralına göre DOĞRU yazılmış sözcük çifti hangisidir?',
                                 'secenekler': ['saklambaç — kambur',
                                                'saklanbaç — kanbur',
                                                'pempe — tenbel',
                                                'çenber — anbar'],
                                 'cevap': 'saklambaç — kambur',
                                 'aciklama': "Dudak ünsüzü 'b', kendinden önceki 'n' sesini 'm'ye "
                                             "dönüştürür: 'saklambaç', 'kambur', 'pembe', 'tembel', "
                                             "'çember', 'ambar'.",
                                 'tur': 'diagram',
                                 'visual': {'type': 'diagram',
                                            'title': 'n → m Benzeşmesi Kuralı',
                                            'nodes': ["Türkçe sözcüklerde 'nb' yan yana gelmez.",
                                                      "'b' sesi kendinden önceki 'n'yi 'm' yapar.",
                                                      'İstisna: Özel adlar (İstanbul, Safranbolu) ve '
                                                      'birleşik sözcükler (binbaşı, onbaşı).']}},
                                {'id': 'lgs_v3_sk_20',
                                 'difficulty': 'Orta',
                                 'metin': "Aşağıdaki çizgi grafiğinde dört sınıfın 'Sık Karıştırılan "
                                          "Sözcükler' başarı ortalamaları verilmiştir. Sınıfların ortalaması "
                                          'kaçtır?',
                                 'secenekler': ['75', '80', '85', '90'],
                                 'cevap': '80',
                                 'aciklama': 'Grafik değerleri: 70 + 75 + 85 + 90 = 320. Sınıfların '
                                             "ortalaması 320 / 4 = 80'dir.",
                                 'tur': 'line_chart',
                                 'visual': {'type': 'line_chart',
                                            'title': 'Sınıfların Başarı Ortalamaları',
                                            'xlabel': 'Sınıf',
                                            'ylabel': 'Başarı (%)',
                                            'labels': ['8/A', '8/B', '8/C', '8/D'],
                                            'values': [70, 75, 85, 90],
                                            'color': '#6366F1'}}]}

# Otomatik bütünlük kontrolü (sadece ilk yüklemede 1 kez çalışır)
if not st.session_state.get("_bank_verified"):
    _all_ids = set()
    for _konu, _sorular in soru_bankasi.items():
        assert len(_sorular) == 20, f"{_konu} konusunda {len(_sorular)} soru var (20 olmalı)."
        for _s in _sorular:
            assert len(_s["secenekler"]) == 4
            assert _s["secenekler"].count(_s["cevap"]) == 1
            assert _s["id"] not in _all_ids
            _all_ids.add(_s["id"])
    assert len(_all_ids) == 160
    st.session_state["_bank_verified"] = True

# =========================================================
# 5. GÖRSEL VE GRAFİK ÇİZİM MOTORU
# =========================================================

VISUAL_TYPE_LABELS = {
    "bar_chart": "Sütun Grafiği",
    "line_chart": "Çizgi Grafiği",
    "grouped_bar": "Karşılaştırmalı Grafik",
    "table": "Veri Tablosu",
    "calendar": "Takvim",
    "timeline": "Zaman Çizelgesi",
    "word_cards": "Kelime Kartları",
    "diagram": "Karar Şeması",
    "poster": "Afiş / Duyuru",
    "chat": "Diyalog / Mesajlaşma",
    "passage": "Metin Yorumlama",
}


@st.cache_data(show_spinner=False, max_entries=128)
def _render_chart_png(visual_json):
    visual = json.loads(visual_json)
    vtype = visual.get("type", "")
    fig, ax = plt.subplots(figsize=(6.8, 3.0), dpi=120)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#F8FAFC")

    if vtype == "bar_chart":
        labels = visual.get("labels", [])
        values = visual.get("values", [])
        color = visual.get("color", "#2563EB")
        bars = ax.bar(labels, values, color=color, width=0.56, edgecolor="#0F172A", linewidth=0.4)
        ax.set_title(visual.get("title", ""), fontsize=11, fontweight="bold", color="#0F2547", pad=10)
        ax.set_xlabel(visual.get("xlabel", ""), fontsize=9, color="#334155")
        ax.set_ylabel(visual.get("ylabel", ""), fontsize=9, color="#334155")
        ax.grid(axis="y", linestyle="--", alpha=0.45, color="#94A3B8")
        ax.set_axisbelow(True)
        ymax = max(values) if values else 10
        ax.set_ylim(0, ymax * 1.24)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        for bar, val in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width() / 2, val + ymax * 0.03,
                    str(val), ha="center", va="bottom", fontsize=9, fontweight="bold", color="#0F2547")

    elif vtype == "line_chart":
        labels = visual.get("labels", [])
        values = visual.get("values", [])
        color = visual.get("color", "#0EA5E9")
        ax.plot(labels, values, marker="o", linewidth=2.6, markersize=8, color=color)
        ax.fill_between(range(len(labels)), values, color=color, alpha=0.10)
        ax.set_title(visual.get("title", ""), fontsize=11, fontweight="bold", color="#0F2547", pad=10)
        ax.set_xlabel(visual.get("xlabel", ""), fontsize=9, color="#334155")
        ax.set_ylabel(visual.get("ylabel", ""), fontsize=9, color="#334155")
        ax.grid(axis="y", linestyle="--", alpha=0.45, color="#94A3B8")
        ymin = min(values) if values else 0
        ymax = max(values) if values else 10
        span = max(ymax - ymin, 4)
        ax.set_ylim(max(0, ymin - span * 0.3), ymax + span * 0.35)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        for i, val in enumerate(values):
            ax.text(i, val + span * 0.08, str(val), ha="center", fontsize=9,
                    fontweight="bold", color="#0F2547")

    elif vtype == "grouped_bar":
        labels = visual.get("labels", [])
        s1 = visual.get("series1", [])
        s2 = visual.get("series2", [])
        n1 = visual.get("series1_name", "Grup 1")
        n2 = visual.get("series2_name", "Grup 2")
        x = list(range(len(labels)))
        width = 0.35
        b1 = ax.bar([i - width / 2 for i in x], s1, width, label=n1, color="#1654A4")
        b2 = ax.bar([i + width / 2 for i in x], s2, width, label=n2, color="#F59E0B")
        ax.set_title(visual.get("title", ""), fontsize=11, fontweight="bold", color="#0F2547", pad=10)
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=9)
        ax.grid(axis="y", linestyle="--", alpha=0.45, color="#94A3B8")
        ax.set_axisbelow(True)
        ymax = max(s1 + s2) if (s1 or s2) else 10
        ax.set_ylim(0, ymax * 1.28)
        ax.legend(frameon=False, fontsize=9)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        for bars in (b1, b2):
            for bar in bars:
                h = bar.get_height()
                ax.text(bar.get_x() + bar.get_width() / 2, h + ymax * 0.03,
                        str(int(h)), ha="center", fontsize=9, fontweight="bold", color="#0F2547")

    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=120, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


@st.cache_data(show_spinner=False, max_entries=32)
def _render_home_progress_png(names_tuple, pcts_tuple):
    fig, ax = plt.subplots(figsize=(10.2, 3.0), dpi=115)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#F8FAFC")
    bars = ax.bar(list(names_tuple), list(pcts_tuple), color="#1654A4", width=0.58)
    ax.set_ylim(0, 115)
    ax.set_ylabel("Tamamlama (%)", fontsize=9)
    ax.set_title("8 Konuda Soru Çözüm İlerlemen (%)", fontsize=11, fontweight="bold", color="#0F2547")
    ax.grid(axis="y", linestyle="--", alpha=0.45)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.xticks(rotation=15, ha="right", fontsize=8)
    for bar, pct in zip(bars, pcts_tuple):
        ax.text(bar.get_x() + bar.get_width() / 2, pct + 3, f"%{pct}",
                ha="center", fontsize=8.5, fontweight="bold", color="#0F2547")
    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=115, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


@st.cache_data(show_spinner=False, max_entries=32)
def _render_pie_png(correct_count, wrong_count):
    fig, ax = plt.subplots(figsize=(4.4, 3.0), dpi=115)
    ax.pie(
        [correct_count, wrong_count],
        labels=["Doğru", "Yanlış"],
        colors=["#10B981", "#EF4444"],
        autopct="%1.0f%%",
        startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    ax.set_title("Genel Doğru/Yanlış", fontsize=11, fontweight="bold")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=115, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


@st.cache_data(show_spinner=False, max_entries=32)
def _render_topic_stats_png(labels_tuple, cors_tuple, wrgs_tuple):
    x = list(range(len(labels_tuple)))
    w = 0.36
    fig, ax = plt.subplots(figsize=(7.2, 3.2), dpi=115)
    ax.bar([i - w / 2 for i in x], list(cors_tuple), w, label="Doğru", color="#10B981")
    ax.bar([i + w / 2 for i in x], list(wrgs_tuple), w, label="Yanlış", color="#EF4444")
    ax.set_xticks(x)
    ax.set_xticklabels(list(labels_tuple), rotation=20, ha="right", fontsize=8)
    ax.legend(frameon=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=115, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


def render_question_visual(visual):
    if not visual:
        return

    vtype = visual.get("type", "")
    title = html.escape(str(visual.get("title", "")))

    if vtype in ("bar_chart", "line_chart", "grouped_bar") and HAS_MATPLOTLIB:
        v_json = json.dumps(visual, ensure_ascii=False, sort_keys=True)
        st.image(_render_chart_png(v_json), use_container_width=False)

    elif vtype == "table":
        headers_html = "".join(f"<th>{html.escape(str(h))}</th>" for h in visual.get("headers", []))
        rows_html = ""
        for row in visual.get("rows", []):
            cells = "".join(f"<td>{html.escape(str(c))}</td>" for c in row)
            rows_html += f"<tr>{cells}</tr>"
        st.markdown(f"""
        <div class="vis-box">
            <div class="vis-title">📊 {title}</div>
            <table class="vis-table">
                <thead><tr>{headers_html}</tr></thead>
                <tbody>{rows_html}</tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)

    elif vtype == "poster":
        sub = html.escape(str(visual.get("subtitle", "")))
        lines_html = ""
        for num, txt in visual.get("lines", []):
            lines_html += (
                f'<div class="vis-poster-line"><strong>{html.escape(str(num))}.</strong> '
                f'{html.escape(str(txt))}</div>'
            )
        st.markdown(f"""
        <div class="vis-poster">
            <div class="vis-poster-title">📌 {title}</div>
            <div class="vis-poster-sub">{sub}</div>
            {lines_html}
        </div>
        """, unsafe_allow_html=True)

    elif vtype == "word_cards":
        cards_html = ""
        for ctitle, cbody, ctag in visual.get("cards", []):
            cards_html += (
                f'<div class="vis-card">'
                f'<div class="vis-card-title">{html.escape(str(ctitle))}</div>'
                f'<div class="vis-card-body">{html.escape(str(cbody))}</div>'
                f'<div class="vis-card-tag">{html.escape(str(ctag))}</div>'
                f'</div>'
            )
        st.markdown(f"""
        <div class="vis-box">
            <div class="vis-title">🗂️ {title}</div>
            <div class="vis-cards-grid">{cards_html}</div>
        </div>
        """, unsafe_allow_html=True)

    elif vtype == "chat":
        msgs_html = ""
        for sender, txt in visual.get("messages", []):
            msgs_html += (
                f'<div class="vis-msg">'
                f'<div class="vis-msg-sender">{html.escape(str(sender))}</div>'
                f'<div class="vis-msg-text">{html.escape(str(txt))}</div>'
                f'</div>'
            )
        st.markdown(f"""
        <div class="vis-box">
            <div class="vis-title">💬 {title}</div>
            <div class="vis-chat">{msgs_html}</div>
        </div>
        """, unsafe_allow_html=True)

    elif vtype == "timeline":
        items_html = ""
        for t, desc in visual.get("events", []):
            items_html += (
                f'<div class="vis-timeline-item">'
                f'<span class="vis-time-badge">{html.escape(str(t))}</span>'
                f'<span>{html.escape(str(desc))}</span>'
                f'</div>'
            )
        st.markdown(f"""
        <div class="vis-box">
            <div class="vis-title">🕒 {title}</div>
            {items_html}
        </div>
        """, unsafe_allow_html=True)

    elif vtype == "calendar":
        month = html.escape(str(visual.get("month", "")))
        days_html = ""
        for d, note in visual.get("days", []):
            days_html += (
                f'<div class="vis-cal-day">'
                f'<div class="vis-cal-num">{html.escape(str(d))} {month}</div>'
                f'<div>{html.escape(str(note))}</div>'
                f'</div>'
            )
        st.markdown(f"""
        <div class="vis-box">
            <div class="vis-title">📅 {title}</div>
            <div class="vis-cal-grid">{days_html}</div>
        </div>
        """, unsafe_allow_html=True)

    elif vtype == "passage":
        lines_html = "<br>".join(html.escape(str(ln)) for ln in visual.get("lines", []))
        st.markdown(f"""
        <div class="vis-box">
            <div class="vis-title">📖 {title}</div>
            <div class="vis-passage">{lines_html}</div>
        </div>
        """, unsafe_allow_html=True)

    elif vtype == "diagram":
        nodes = visual.get("nodes", [])
        parts = []
        for idx, node in enumerate(nodes):
            parts.append(f'<div class="vis-diagram-node">{html.escape(str(node))}</div>')
            if idx < len(nodes) - 1:
                parts.append('<div class="vis-arrow">↓</div>')
        st.markdown(f"""
        <div class="vis-box">
            <div class="vis-title">🧭 {title}</div>
            {"".join(parts)}
        </div>
        """, unsafe_allow_html=True)

    else:
        # Matplotlib yoksa veya bilinmeyen grafik tipi için tablo fallback
        labels = visual.get("labels", [])
        values = visual.get("values", [])
        if labels and values:
            rows = "".join(
                f"<tr><td>{html.escape(str(l))}</td><td><strong>{html.escape(str(v))}</strong></td></tr>"
                for l, v in zip(labels, values)
            )
            st.markdown(f"""
            <div class="vis-box">
                <div class="vis-title">📊 {title}</div>
                <table class="vis-table">
                    <thead><tr><th>Öğe</th><th>Değer</th></tr></thead>
                    <tbody>{rows}</tbody>
                </table>
            </div>
            """, unsafe_allow_html=True)


# =========================================================
# 6. OTURUM DURUMLARI & NAVİGASYON YÖNETİMİ
# =========================================================

MENU_ITEMS = [
    "Ana Sayfa",
    "Konu Listesi",
    "Soru Çöz",
    "Deneme Sınavı",
    "İstatistikler",
    "Yanlışlarım",
    "Favorilerim",
    "İşaretlilerim",
    "Profil",
]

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
    "exam_size": 10,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, (dict, list, set)) else value

if st.session_state.daily_date != str(date.today()):
    st.session_state.daily_date = str(date.today())
    st.session_state.daily_count = 0


def _cb_set_topic(t):
    st.session_state.topic = t
    st.session_state.question_index = 0


def _cb_set_qidx(i):
    st.session_state.question_index = i


def _cb_set_ans(qid, opt):
    st.session_state.answers[qid] = opt


def _cb_toggle_fav(qid):
    if qid in st.session_state.favorites:
        st.session_state.favorites.discard(qid)
    else:
        st.session_state.favorites.add(qid)


def _cb_toggle_mark(qid):
    if qid in st.session_state.marked:
        st.session_state.marked.discard(qid)
    else:
        st.session_state.marked.add(qid)


def _cb_step_q(delta):
    st.session_state.question_index += delta


def _cb_set_exam_ans(idx, opt):
    st.session_state.exam_answers[idx] = opt


def _cb_step_exam(delta):
    st.session_state.exam_index += delta


def _cb_finish_exam():
    st.session_state.exam_finished = True


def go_to(target_page):
    st.session_state.page = target_page
    st.rerun()


# =========================================================
# 7. HESAP FONKSİYONLARI (SUPABASE KORUNDU)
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
        st.session_state[key] = value.copy() if isinstance(value, (dict, list, set)) else value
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
            "password": password,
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
            "options": {"data": {"username": username}},
        })
        if result.session:
            save_session(result.session)
            st.success("Hesabın oluşturuldu.")
            st.rerun()
        else:
            st.success("Kayıt başarılı. E-postana gelen doğrulama bağlantısına tıkla.")
    except Exception:
        st.error("Kayıt başarısız. Bilgilerini kontrol et.")


# =========================================================
# 8. OTURUMU GERİ YÜKLE
# =========================================================

if st.session_state.access_token and st.session_state.refresh_token:
    try:
        supabase.auth.set_session(
            st.session_state.access_token,
            st.session_state.refresh_token,
        )
    except Exception:
        st.session_state.access_token = None
        st.session_state.refresh_token = None
        st.session_state.user_id = None

# =========================================================
# 9. GİRİŞ EKRANI
# =========================================================

if not st.session_state.user_id:
    st.markdown("""
    <div class="hero">
        <h1>🎓 LGS Akademi</h1>
        <p>160 özgün, gerçek görselli ve grafikli yeni nesil Türkçe yazım kuralları sorusuyla hedefine ulaş.</p>
        <p>Öğren • Çöz • Analiz Et • Geliş</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote-card">
        <div class="quote-label">ATATÜRK'ÜN SÖZÜ</div>
        <h3>“Hayatta en hakiki mürşit ilimdir.”</h3>
        <p class="quote-author">— Mustafa Kemal Atatürk</p>
    </div>
    """, unsafe_allow_html=True)

    login_tab, signup_tab = st.tabs(["Giriş Yap", "Hesap Oluştur"])

    with login_tab:
        st.subheader("Tekrar hoş geldin!")
        email = st.text_input("E-posta", key="login_email")
        password = st.text_input("Şifre", type="password", key="login_password")
        if st.button("Giriş Yap", use_container_width=True, type="primary"):
            if email and password:
                login(email, password)
            else:
                st.warning("E-posta ve şifreni gir.")

    with signup_tab:
        st.subheader("LGS Akademi'ye katıl")
        username_in = st.text_input("Kullanıcı adı", key="signup_username")
        email2 = st.text_input("E-posta adresi", key="signup_email")
        password2 = st.text_input("Şifre", type="password", key="signup_password")
        if st.button("Hesap Oluştur", use_container_width=True, type="primary"):
            if not username_in or not email2 or not password2:
                st.warning("Tüm alanları doldur.")
            elif len(password2) < 6:
                st.warning("Şifre en az 6 karakter olmalı.")
            else:
                signup(username_in, email2, password2)

    st.stop()

# =========================================================
# 10. PROFİL VE İSTATİSTİK VERİLERİ (SUPABASE KORUNDU)
# =========================================================

def refresh_user_data():
    st.session_state["cached_profile"] = get_profile()
    try:
        res = (
            supabase.table("question_attempts")
            .select("question_id,is_correct")
            .eq("user_id", st.session_state.user_id)
            .execute()
        )
        st.session_state["cached_attempts"] = res.data or []
    except Exception:
        st.session_state["cached_attempts"] = []
    st.session_state["cached_user_id"] = st.session_state.user_id


if (
    "cached_profile" not in st.session_state
    or "cached_attempts" not in st.session_state
    or st.session_state.get("cached_user_id") != st.session_state.user_id
):
    refresh_user_data()

profile = st.session_state.get("cached_profile") or {}
username = html.escape(str(profile.get("username") or "Öğrenci"))
points = int(profile.get("points") or 0)
solved_count = int(profile.get("solved_count") or 0)
attempts = st.session_state.get("cached_attempts") or []

correct_count = sum(1 for a in attempts if a.get("is_correct") is True)
wrong_count = sum(1 for a in attempts if a.get("is_correct") is False)
attempt_count = len(attempts)
success_rate = round(correct_count / attempt_count * 100) if attempt_count else 0

attempt_map = {
    a.get("question_id"): a.get("is_correct")
    for a in attempts
}


def question_id(topic, index):
    return soru_bankasi[topic][index]["id"]


def get_question(topic, index):
    return soru_bankasi[topic][index]


# =========================================================
# 11. SORU CEVAPLAMA (record_answer KORUNDU — ÇİFT PUAN YOK)
# =========================================================

def answer_question(topic, index, answer):
    q = get_question(topic, index)
    qid = question_id(topic, index)

    if not answer:
        st.warning("Önce bir cevap seç.")
        return

    # Aynı soruya ikinci kez puan kazandırma
    if qid in attempt_map:
        st.session_state.results[qid] = {
            "correct": bool(attempt_map[qid]),
            "already": True,
        }
        st.rerun()

    is_correct = (answer == q["cevap"])

    try:
        result = supabase.rpc("record_answer", {
            "p_question_id": qid,
            "p_is_correct": is_correct,
        }).execute()

        if result.data is True:
            st.session_state.results[qid] = {
                "correct": is_correct,
                "already": False,
            }
            st.session_state.daily_count += 1
            refresh_user_data()
            st.rerun()
        elif result.data is False:
            st.session_state.results[qid] = {
                "correct": is_correct,
                "already": True,
            }
            refresh_user_data()
            st.rerun()
        else:
            st.error("Cevap kaydedilemedi. Tekrar dene.")
    except Exception as e:
        st.error(f"Kayıt hatası: {e}")


# =========================================================
# 12. SOL MENÜ
# =========================================================

if st.session_state.page not in MENU_ITEMS:
    st.session_state.page = "Ana Sayfa"

with st.sidebar:
    st.markdown("## 🎓 LGS Akademi")
    st.caption("Yeni Nesil LGS Hazırlık Platformu")
    st.divider()

    st.markdown(f"**👤 {username}**")
    st.markdown(f"⭐ **{points} puan**  •  📊 **%{success_rate}** başarı")
    st.progress(min(st.session_state.daily_count / max(st.session_state.daily_goal, 1), 1.0))
    st.caption(f"Günlük hedef: {st.session_state.daily_count} / {st.session_state.daily_goal}")

    st.divider()

    def _cb_nav_change():
        st.session_state.page = st.session_state.main_navigation

    current_idx = MENU_ITEMS.index(st.session_state.page)
    st.radio(
        "MENÜ",
        MENU_ITEMS,
        index=current_idx,
        key="main_navigation",
        on_change=_cb_nav_change,
    )

    st.divider()
    st.caption("“Hayatta en hakiki mürşit ilimdir.”")
    st.caption("— Mustafa Kemal Atatürk")

    if st.button("🚪 Çıkış Yap", use_container_width=True):
        logout()

page = st.session_state.page

# =========================================================
# 13. ANA SAYFA
# =========================================================

if page == "Ana Sayfa":
    st.markdown(f"""
    <div class="hero">
        <h1>Merhaba, {username}!</h1>
        <p>Bugün hedeflerine bir adım daha yaklaşmaya hazır mısın? 160 görselli ve grafikli LGS sorusu seni bekliyor.</p>
    </div>
    """, unsafe_allow_html=True)

    # Atatürk'ün sözü ana ekranda sürekli görünür
    st.markdown("""
    <div class="quote-card">
        <div class="quote-label">GÜNÜN VE HER GÜNÜN İLKESİ</div>
        <h3>“Hayatta en hakiki mürşit ilimdir.”</h3>
        <p class="quote-author">— Mustafa Kemal Atatürk</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.markdown(f'<div class="kpi-card"><div class="kpi-label">Toplam Puan</div><div class="kpi-val">⭐ {points}</div></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="kpi-card"><div class="kpi-label">Çözülen Soru</div><div class="kpi-val">📝 {solved_count}</div></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="kpi-card"><div class="kpi-label">Doğru Cevap</div><div class="kpi-val">✅ {correct_count}</div></div>', unsafe_allow_html=True)
    c4.markdown(f'<div class="kpi-card"><div class="kpi-label">Başarı Oranı</div><div class="kpi-val">🎯 %{success_rate}</div></div>', unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.45, 1])

    with left:
        with st.container(border=True):
            st.markdown('<div class="panel-title">📅 Günlük Hedefin</div>', unsafe_allow_html=True)
            goal = st.session_state.daily_goal
            done = st.session_state.daily_count
            st.progress(min(done / max(goal, 1), 1.0))
            st.write(f"Bugün **{done} / {goal}** soru çözdün.")
            new_goal = st.select_slider(
                "Günlük soru hedefini ayarla",
                options=[5, 10, 15, 20, 30, 40, 50],
                value=goal,
            )
            st.session_state.daily_goal = new_goal
            if done >= goal:
                st.success("🎉 Harika! Bugünkü hedefini tamamladın!")

    with right:
        with st.container(border=True):
            st.markdown('<div class="panel-title">⚡ Hızlı İşlemler</div>', unsafe_allow_html=True)
            if st.button("🚀 Soru Çözmeye Başla", use_container_width=True, type="primary"):
                go_to("Soru Çöz")
            if st.button("⏱️ Karışık Mini Deneme", use_container_width=True):
                go_to("Deneme Sınavı")
            if st.button("📈 İstatistiklerimi Gör", use_container_width=True):
                go_to("İstatistikler")
            if st.button("❌ Yanlışlarımı İncele", use_container_width=True):
                go_to("Yanlışlarım")

    st.divider()
    st.markdown('<div class="panel-title">📊 Konu Bazlı İlerleme Özeti</div>', unsafe_allow_html=True)

    topic_names = list(soru_bankasi.keys())
    topic_pcts = []
    for t in topic_names:
        t_ids = [q["id"] for q in soru_bankasi[t]]
        t_done = sum(1 for tid in t_ids if tid in attempt_map)
        topic_pcts.append(round(t_done / len(t_ids) * 100))

    if HAS_MATPLOTLIB:
        short_names = tuple(
            t.replace("'nin Yazımı", "").replace("'nın Yazımı", "").replace("Ekinin Yazımı", "").replace("Kullanımı", "").strip()
            for t in topic_names
        )
        st.image(_render_home_progress_png(short_names, tuple(topic_pcts)), use_container_width=True)
    else:
        st.bar_chart({t: p for t, p in zip(topic_names, topic_pcts)})


# =========================================================
# 14. KONU LİSTESİ
# =========================================================

elif page == "Konu Listesi":
    st.title("📚 Türkçe Yazım Kuralları Konuları")
    st.caption("8 konu • Her konuda 20 özgün görselli/grafikli soru • Toplam 160 soru")

    cols = st.columns(2)
    for i, (topic, questions) in enumerate(soru_bankasi.items()):
        t_ids = [q["id"] for q in questions]
        done = sum(1 for tid in t_ids if tid in attempt_map)
        t_correct = sum(1 for tid in t_ids if attempt_map.get(tid) is True)
        with cols[i % 2]:
            with st.container(border=True):
                st.subheader(topic)
                st.caption(f"Çözülen: {done} / {len(questions)}  •  Doğru: {t_correct}")
                st.progress(done / len(questions))
                if st.button("Konuya Başla", key=f"topic_btn_{i}", use_container_width=True, type="primary"):
                    st.session_state.topic = topic
                    st.session_state.question_index = 0
                    go_to("Soru Çöz")


# =========================================================
# 15. SORU ÇÖZ (AÇILIR LİSTE YOK — BUTONLU SORU HARİTASI)
# =========================================================

elif page == "Soru Çöz":
    st.title("✏️ Soru Çöz")

    topics = list(soru_bankasi.keys())
    selected_topic = st.session_state.topic
    if selected_topic not in topics:
        selected_topic = topics[0]
        st.session_state.topic = selected_topic

    # Konu seçimi için butonlu çubuk
    t_cols = st.columns(4)
    for i, t in enumerate(topics):
        with t_cols[i % 4]:
            is_active = (t == selected_topic)
            st.button(
                t,
                key=f"tchip_{i}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
                on_click=_cb_set_topic,
                args=(t,),
            )

    questions = soru_bankasi[selected_topic]
    total = len(questions)
    index = max(0, min(st.session_state.question_index, total - 1))
    st.session_state.question_index = index

    q = questions[index]
    qid = q["id"]

    # İlerleme çubuğu ve başlık
    p_left, p_right = st.columns([3, 1])
    with p_left:
        st.progress((index + 1) / total)
    with p_right:
        st.markdown(f"**Soru {index + 1} / {total}**")

    # Soru numarası seçmek için AÇILIR LİSTE KULLANMADAN 1-20 buton ızgarası
    with st.expander("Soru Numaraları (1–20)", expanded=True):
        nav_cols = st.columns(10)
        for i in range(total):
            nid = questions[i]["id"]
            if i == index:
                label = f"▶ {i + 1}"
            elif nid in attempt_map:
                label = f"✅ {i + 1}" if attempt_map[nid] else f"❌ {i + 1}"
            elif nid in st.session_state.marked:
                label = f"🚩 {i + 1}"
            elif nid in st.session_state.favorites:
                label = f"⭐ {i + 1}"
            else:
                label = f"{i + 1}"
            with nav_cols[i % 10]:
                st.button(
                    label,
                    key=f"qnav_{selected_topic}_{i}",
                    type="primary" if i == index else "secondary",
                    use_container_width=True,
                    on_click=_cb_set_qidx,
                    args=(i,),
                )

    # Soru paneli
    vis_label = VISUAL_TYPE_LABELS.get(q["tur"], q["tur"])
    st.markdown(f"""
    <div class="question-panel">
        <div class="q-meta">
            <span class="q-badge">SORU {index + 1} / {total}</span>
            <span class="q-badge q-badge-diff">{html.escape(q['difficulty'])}</span>
            <span class="q-badge q-badge-type">{html.escape(vis_label)}</span>
        </div>
        <div class="question-text">{html.escape(q['metin'])}</div>
    </div>
    """, unsafe_allow_html=True)

    # Gerçek görsel / grafik / tablo / afiş / takvim
    render_question_visual(q.get("visual"))

    st.markdown('<div class="abcd-label">Cevabını seç (A / B / C / D):</div>', unsafe_allow_html=True)
    previous_answer = st.session_state.answers.get(qid)
    selected_answer = previous_answer
    letters = ["A", "B", "C", "D"]
    for i, opt in enumerate(q["secenekler"]):
        is_sel = (previous_answer == opt)
        prefix = f"● {letters[i]})" if is_sel else f"{letters[i]})"
        st.button(
            f"{prefix}  {opt}",
            key=f"opt_{qid}_{letters[i]}",
            type="primary" if is_sel else "secondary",
            use_container_width=True,
            on_click=_cb_set_ans,
            args=(qid, opt),
        )

    already_answered = qid in attempt_map

    if already_answered:
        st.info("Bu soruyu daha önce cevaplamışsın. Tekrar puan kazanamazsın.")
        if attempt_map[qid]:
            st.success("Önceki denemende **DOĞRU** cevap vermiştin.")
        else:
            st.error("Önceki denemende **YANLIŞ** cevap vermiştin.")

    if qid in st.session_state.results:
        res = st.session_state.results[qid]
        if res["correct"]:
            st.success("🎉 Doğru cevap!")
        else:
            st.error("❌ Yanlış cevap!")

    b_check, b_fav, b_mark = st.columns([2, 1, 1])
    with b_check:
        if st.button("✅ Cevabımı Kontrol Et", use_container_width=True, type="primary"):
            answer_question(selected_topic, index, selected_answer)
    with b_fav:
        is_fav = qid in st.session_state.favorites
        st.button(
            "⭐ Favoriden Çıkar" if is_fav else "☆ Favoriye Ekle",
            key=f"fav_btn_{qid}",
            use_container_width=True,
            on_click=_cb_toggle_fav,
            args=(qid,),
        )
    with b_mark:
        is_mark = qid in st.session_state.marked
        st.button(
            "🚩 İşareti Kaldır" if is_mark else "🏳️ Soruyu İşaretle",
            key=f"mark_btn_{qid}",
            use_container_width=True,
            on_click=_cb_toggle_mark,
            args=(qid,),
        )

    if qid in st.session_state.results or already_answered:
        with st.container(border=True):
            st.markdown("### 💡 Ayrıntılı Çözüm")
            _cidx = q["secenekler"].index(q["cevap"]) if q["cevap"] in q["secenekler"] else 0
            _cletter = ["A", "B", "C", "D"][_cidx]
            st.success(f"**Doğru cevap:** {_cletter}) {q['cevap']}")
            st.write(q["aciklama"])

    st.divider()
    col_prev, col_mid, col_next = st.columns([1, 2, 1])
    with col_prev:
        st.button(
            "⬅️ Önceki Soru",
            key="q_prev_btn",
            disabled=(index == 0),
            use_container_width=True,
            on_click=_cb_step_q,
            args=(-1,),
        )
    with col_mid:
        st.caption(f"Konu: **{selected_topic}**  •  Soru Kimliği: `{qid}`")
    with col_next:
        st.button(
            "Sonraki Soru ➡️",
            key="q_next_btn",
            disabled=(index == total - 1),
            use_container_width=True,
            on_click=_cb_step_q,
            args=(1,),
        )


# =========================================================
# 16. KARIŞIK MİNİ DENEME SINAVI
# =========================================================

elif page == "Deneme Sınavı":
    st.title("⏱️ Karışık Mini Deneme Sınavı")

    all_questions = []
    for topic, questions in soru_bankasi.items():
        for i, q in enumerate(questions):
            all_questions.append({"topic": topic, "index": i, "question": q})

    if not st.session_state.exam_started:
        st.markdown("""
        <div class="hero">
            <h1>Mini LGS Denemesi</h1>
            <p>8 konudan rastgele seçilen görselli ve grafikli sorularla kendini gerçek sınav gibi test et.</p>
        </div>
        """, unsafe_allow_html=True)

        exam_size = st.radio(
            "Deneme soru sayısı seç:",
            [10, 15, 20],
            horizontal=True,
            index=0,
        )
        st.session_state.exam_size = exam_size

        if st.button("🚀 Denemeyi Başlat", use_container_width=True, type="primary"):
            st.session_state.exam_questions = random.sample(all_questions, min(exam_size, len(all_questions)))
            st.session_state.exam_index = 0
            st.session_state.exam_answers = {}
            st.session_state.exam_finished = False
            st.session_state.exam_started = True
            st.rerun()

    elif st.session_state.exam_finished:
        exam_questions = st.session_state.exam_questions
        correct = sum(
            1 for i, item in enumerate(exam_questions)
            if st.session_state.exam_answers.get(i) == item["question"]["cevap"]
        )
        wrong = sum(
            1 for i, item in enumerate(exam_questions)
            if st.session_state.exam_answers.get(i) not in (None, item["question"]["cevap"])
        )
        empty = len(exam_questions) - correct - wrong
        rate = round(correct / len(exam_questions) * 100)

        st.success("🎉 Mini deneme sınavı tamamlandı!")
        a, b, c, d = st.columns(4)
        a.metric("Doğru", correct)
        b.metric("Yanlış", wrong)
        c.metric("Boş", empty)
        d.metric("Başarı", f"%{rate}")
        st.progress(rate / 100)

        st.subheader("Cevap Anahtarı ve Çözümler")
        for i, item in enumerate(exam_questions):
            q = item["question"]
            ans = st.session_state.exam_answers.get(i)
            status = "✅" if ans == q["cevap"] else ("⚪" if ans is None else "❌")
            with st.expander(f"{status} Soru {i + 1} — {item['topic']}"):
                st.write(q["metin"])
                st.write(f"**Senin cevabın:** {ans or 'Boş'}")
                st.write(f"**Doğru cevap:** {q['cevap']}")
                st.info(q["aciklama"])

        if st.button("🔄 Yeni Deneme Başlat", type="primary"):
            st.session_state.exam_started = False
            st.session_state.exam_finished = False
            st.session_state.exam_answers = {}
            st.rerun()

    else:
        exam_questions = st.session_state.exam_questions
        idx = st.session_state.exam_index
        item = exam_questions[idx]
        q = item["question"]

        st.progress((idx + 1) / len(exam_questions))
        st.caption(f"Soru {idx + 1} / {len(exam_questions)}  •  {item['topic']}")

        st.markdown(f"""
        <div class="question-panel">
            <div class="question-text">{html.escape(q['metin'])}</div>
        </div>
        """, unsafe_allow_html=True)

        render_question_visual(q.get("visual"))

        st.markdown('<div class="abcd-label">Cevabını seç (A / B / C / D):</div>', unsafe_allow_html=True)
        old = st.session_state.exam_answers.get(idx)
        letters = ["A", "B", "C", "D"]
        for i, opt in enumerate(q["secenekler"]):
            is_sel = (old == opt)
            prefix = f"● {letters[i]})" if is_sel else f"{letters[i]})"
            st.button(
                f"{prefix}  {opt}",
                key=f"exam_opt_{idx}_{letters[i]}",
                type="primary" if is_sel else "secondary",
                use_container_width=True,
                on_click=_cb_set_exam_ans,
                args=(idx, opt),
            )

        left, right = st.columns(2)
        with left:
            st.button(
                "⬅️ Önceki Soru",
                key="exam_prev_btn",
                disabled=(idx == 0),
                use_container_width=True,
                on_click=_cb_step_exam,
                args=(-1,),
            )
        with right:
            if idx < len(exam_questions) - 1:
                st.button(
                    "Sonraki Soru ➡️",
                    key="exam_next_btn",
                    use_container_width=True,
                    on_click=_cb_step_exam,
                    args=(1,),
                )
            else:
                st.button(
                    "🏁 Denemeyi Bitir",
                    key="exam_finish_btn",
                    type="primary",
                    use_container_width=True,
                    on_click=_cb_finish_exam,
                )


# =========================================================
# 17. İSTATİSTİKLER
# =========================================================

elif page == "İstatistikler":
    st.title("📈 Öğrenci İstatistikleri")

    a, b, c, d = st.columns(4)
    a.metric("Toplam Cevaplanan", attempt_count)
    b.metric("Doğru", correct_count)
    c.metric("Yanlış", wrong_count)
    d.metric("Başarı Yüzdesi", f"%{success_rate}")

    st.divider()

    g1, g2 = st.columns([1, 1.8])
    with g1:
        st.subheader("Doğru / Yanlış Dağılımı")
        if HAS_MATPLOTLIB and (correct_count + wrong_count) > 0:
            st.image(_render_pie_png(correct_count, wrong_count), use_container_width=True)
        else:
            st.bar_chart({"Soru Sayısı": {"Doğru": correct_count, "Yanlış": wrong_count}})

    topic_stats = []
    for topic in soru_bankasi:
        ids = [q["id"] for q in soru_bankasi[topic]]
        t_attempts = [x for x in attempts if x.get("question_id") in ids]
        t_cor = sum(1 for x in t_attempts if x.get("is_correct") is True)
        t_wrg = sum(1 for x in t_attempts if x.get("is_correct") is False)
        t_tot = t_cor + t_wrg
        t_rate = round(t_cor / t_tot * 100) if t_tot else 0
        topic_stats.append({
            "Konu": topic,
            "Doğru": t_cor,
            "Yanlış": t_wrg,
            "Başarı": t_rate,
            "Toplam": len(ids),
        })

    with g2:
        st.subheader("Konu Bazlı Doğru ve Yanlış")
        if HAS_MATPLOTLIB:
            labels = tuple(s["Konu"].replace("'nin Yazımı", "").replace("'nın Yazımı", "").replace("Ekinin Yazımı", "").strip() for s in topic_stats)
            cors = tuple(s["Doğru"] for s in topic_stats)
            wrgs = tuple(s["Yanlış"] for s in topic_stats)
            st.image(_render_topic_stats_png(labels, cors, wrgs), use_container_width=True)

    st.subheader("Konu Bazlı Başarı Yüzdeleri")
    for s in topic_stats:
        st.write(f"**{s['Konu']}** — Doğru: {s['Doğru']} | Yanlış: {s['Yanlış']} | Başarı: **%{s['Başarı']}**")
        st.progress(s["Başarı"] / 100)


# =========================================================
# 18. YANLIŞLARIM
# =========================================================

elif page == "Yanlışlarım":
    st.title("❌ Yanlış Cevaplanan Sorular")
    st.caption("Yanlış yaptığın soruları inceleyerek eksiklerini kapat.")

    wrong_ids = {a.get("question_id") for a in attempts if a.get("is_correct") is False}
    found = []
    for topic, questions in soru_bankasi.items():
        for i, q in enumerate(questions):
            if q["id"] in wrong_ids:
                found.append((topic, i, q))

    if not found:
        st.success("🎉 Harika! Kayıtlı yanlış sorun bulunmuyor.")
    else:
        st.write(f"Toplam yanlış soru: **{len(found)}**")
        for topic, idx, q in found:
            with st.container(border=True):
                st.markdown(f"**{topic}**  •  Soru {idx + 1}")
                st.write(q["metin"])
                st.success(f"Doğru cevap: **{q['cevap']}**")
                st.caption(q["aciklama"])
                if st.button("Bu Soruyu Aç", key=f"wrong_{q['id']}"):
                    st.session_state.topic = topic
                    st.session_state.question_index = idx
                    go_to("Soru Çöz")


# =========================================================
# 19. FAVORİLERİM
# =========================================================

elif page == "Favorilerim":
    st.title("⭐ Favorilerim")
    favorites = st.session_state.favorites

    if not favorites:
        st.info("Henüz favorilerine soru eklemedin.")
    else:
        for topic, questions in soru_bankasi.items():
            for i, q in enumerate(questions):
                if q["id"] in favorites:
                    with st.container(border=True):
                        st.markdown(f"**{topic}**  •  Soru {i + 1}")
                        st.write(q["metin"])
                        if st.button("Soruyu Aç", key=f"fav_{q['id']}"):
                            st.session_state.topic = topic
                            st.session_state.question_index = i
                            go_to("Soru Çöz")


# =========================================================
# 20. İŞARETLİLERİM
# =========================================================

elif page == "İşaretlilerim":
    st.title("🚩 İşaretlenen Sorular")
    marked = st.session_state.marked

    if not marked:
        st.info("Tekrar bakmak üzere işaretlediğin soru bulunmuyor.")
    else:
        for topic, questions in soru_bankasi.items():
            for i, q in enumerate(questions):
                if q["id"] in marked:
                    with st.container(border=True):
                        st.markdown(f"**{topic}**  •  Soru {i + 1}")
                        st.write(q["metin"])
                        if st.button("Soruyu Aç", key=f"mark_{q['id']}"):
                            st.session_state.topic = topic
                            st.session_state.question_index = i
                            go_to("Soru Çöz")


# =========================================================
# 21. PROFİL
# =========================================================

elif page == "Profil":
    st.title("👤 Profilim")
    st.markdown(f"""
    <div class="hero">
        <h1>{username}</h1>
        <p>LGS Akademi öğrencisi</p>
    </div>
    """, unsafe_allow_html=True)

    a, b, c = st.columns(3)
    a.metric("Toplam Puan", points)
    b.metric("Çözülen Soru", solved_count)
    c.metric("Başarı Oranı", f"%{success_rate}")

    st.divider()
    st.write("**Kullanıcı adı:**", username)
    st.write("**Hesap yönetimi:** Supabase tarafından güvenli biçimde yönetilir.")

    if st.button("🚪 Güvenli Çıkış Yap", use_container_width=True):
        logout()


# =========================================================
# 22. ALT BİLGİ
# =========================================================

st.divider()
st.caption("LGS Akademi by Mert • Hayatta en hakiki mürşit ilimdir.")
