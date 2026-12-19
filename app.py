import streamlit as st
from supabase import create_client
import html
import random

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
# Her soru: soru, seçenekler, doğru cevap numarası, açıklama, görsel

soru_bankasi = {
    "De / Da'nın Yazımı": [
        ("Aşağıdaki cümlelerin hangisinde de bağlacı doğru yazılmıştır?",
         ["A) Bende seninle geleceğim.", "B) Ben de seninle geleceğim.", "C) Ev de kimse yok.", "D) Kitap ta masada."], 1,
         "Bağlaç olan de ayrı yazılır.", None),

        ("Hangi cümlede -de bulunma eki kullanılmıştır?",
         ["A) Ben de geldim.", "B) Sen de biliyorsun.", "C) Evde kimse yok.", "D) O da gelecek."], 2,
         "Evde sözcüğündeki -de bulunma hâl ekidir ve bitişik yazılır.", None),

        ("Hangi cümlede yazım yanlışı vardır?",
         ["A) Bahçede oyun oynadık.", "B) Ben de kitap aldım.", "C) Sende bizimle gel.", "D) Okulda tören vardı."], 2,
         "Buradaki de bağlaçtır: Sen de şeklinde ayrı yazılmalıdır.", None),

        ("Hangi cümlede de'nin yazımı doğrudur?",
         ["A) Kitap da masada duruyor.", "B) Sınıf ta kimse yok.", "C) Ayşe'de bizimle geldi.", "D) Benimde kalemim var."], 0,
         "Kitap da ifadesindeki de bağlaçtır ve ayrı yazılır.", None),

        ("Aşağıdaki cümlelerin hangisinde de ayrı yazılmalıdır?",
         ["A) Çantada kalem var.", "B) Sokakta yürüdük.", "C) Sen de haklısın.", "D) Masada defter var."], 2,
         "Sen de ifadesinde de bağlaçtır.", None),

        ("'Evdeki hesap çarşıya uymaz.' cümlesindeki de nasıl yazılmıştır?",
         ["A) Bağlaç olarak ayrı", "B) Bulunma eki olarak bitişik", "C) Yanlış yazılmış", "D) Soru eki olarak"], 1,
         "Evdeki sözcüğünde bulunma eki vardır ve bitişik yazılır.", None),

        ("Hangi seçenekte de bağlaç olarak kullanılmıştır?",
         ["A) Okulda bekledim.", "B) Bahçede oynadık.", "C) Ben de geleceğim.", "D) Evde oturuyorum."], 2,
         "Ben de ifadesinde de, cümleye ekleme anlamı katan bağlaçtır.", None),

        ("Hangi cümlede yazım yanlışı yoktur?",
         ["A) Sende bunu biliyorsun.", "B) Kitap da çok güzeldi.", "C) Bahçede çiçekler açmış.", "D) Bizimde evimiz var."], 2,
         "Bahçede sözcüğündeki -de bulunma ekidir.", None),

        ("'Ben de sınava hazırlanıyorum.' cümlesinde de'nin görevi nedir?",
         ["A) Bulunma eki", "B) Bağlaç", "C) Yapım eki", "D) Çoğul eki"], 1,
         "Ben de ifadesinde de bağlaçtır ve ayrı yazılır.", None),

        ("Hangi cümlede de bitişik yazılmalıdır?",
         ["A) O da gelecek.", "B) Sen de oku.", "C) Sınıfta öğrenciler var.", "D) Ben de gördüm."], 2,
         "Sınıfta sözcüğündeki -ta bulunma hâl ekidir.", None),

        ("Aşağıdaki cümlelerden hangisi doğrudur?",
         ["A) Bende seni bekledim.", "B) Ben de seni bekledim.", "C) Ben'de seni bekledim.", "D) Ben de' seni bekledim."], 1,
         "Bağlaç olan de ayrı yazılır.", None),

        ("Hangi cümlede de'nin yazımı yanlıştır?",
         ["A) Evde yemek yaptık.", "B) Ben de katıldım.", "C) Okul da tören var.", "D) Parkta yürüdük."], 2,
         "Okulda bulunma anlamındadır; bitişik yazılmalıdır.", None),

        ("'Annem de babam da geldi.' cümlesinde kaç tane de bağlacı vardır?",
         ["A) 1", "B) 2", "C) 3", "D) 4"], 1,
         "Annem de ve babam da ifadelerinde iki ayrı bağlaç vardır.", None),

        ("Hangi cümlede de eki çıkarıldığında cümlenin anlamı bozulmaz?",
         ["A) Evde oturuyorum.", "B) Bahçede oynadım.", "C) Ben de geldim.", "D) Okulda kaldım."], 2,
         "Bağlaç olan de çıkarıldığında cümlenin temel anlamı korunur.", None),

        ("Hangi seçenekte bağlaç olan de yanlış yazılmıştır?",
         ["A) Sen de gel.", "B) O da biliyor.", "C) Bizde katılacağız.", "D) Ben de gördüm."], 2,
         "Biz de şeklinde ayrı yazılmalıdır.", None),

        ("Aşağıdaki cümlelerin hangisinde bulunma eki vardır?",
         ["A) Ali de geldi.", "B) Kitap da güzeldi.", "C) Masada telefon var.", "D) Ben de okudum."], 2,
         "Masada sözcüğündeki -da bulunma ekidir.", None),

        ("Hangi cümlede de'nin yazımı doğrudur?",
         ["A) Arkadaşımda gelecek.", "B) Arkadaşım da gelecek.", "C) Arkadaşım da' gelecek.", "D) Arkadaşım-da gelecek."], 1,
         "Burada de bağlaçtır ve ayrı yazılır.", None),

        ("'Çocuklar okulda bekliyor.' cümlesindeki -da hangi anlamı verir?",
         ["A) Ayrılma", "B) Bulunma", "C) Yönelme", "D) Belirtme"], 1,
         "Okulda sözcüğü bulunma anlamı taşır.", None),

        ("Hangi cümlede de ayrı yazılması gerekir?",
         ["A) Dolapta kıyafet var.", "B) Yolda araba gördüm.", "C) Kardeşim de gelecek.", "D) Bahçede top oynadık."], 2,
         "Kardeşim de ifadesinde de bağlaçtır.", None),

        ("Aşağıdaki cümlelerin hangisinde yazım yanlışı yoktur?",
         ["A) Bende kitap okuyacağım.", "B) Sınıf da sessizdi.", "C) O da bizimle gelecek.", "D) Ev de kimse yok."], 2,
         "O da ifadesindeki de bağlaç olduğu için ayrı yazılır.", None)
    ],

    "Ki'nin Yazımı": [
        ("Aşağıdakilerden hangisi doğru yazılmıştır?",
         ["A) Duydumki gelmişsin.", "B) Evde ki kitap benim.", "C) Biliyorum ki başaracaksın.", "D) Halbuki çok kolaydı."], 2,
         "Bağlaç olan ki ayrı yazılır.", None),

        ("Hangisinde ki bitişik yazılmalıdır?",
         ["A) Öyle ki şaşırdım.", "B) Yarınki sınav zor.", "C) Dedi ki gelmeyecek.", "D) İnanıyorum ki başarır."], 1,
         "Sıfat yapan -ki eki bitişik yazılır.", None),

        ("Hangi cümlede yazım yanlışı vardır?",
         ["A) Dünkü maç güzeldi.", "B) Belli ki yorulmuşsun.", "C) Evdeki hesap tutmadı.", "D) Anladımki haklısın."], 3,
         "Anladım ki şeklinde ayrı yazılmalıdır.", None),

        ("Hangi sözcükte ki eki bitişik yazılmıştır?",
         ["A) Demek ki", "B) Öyle ki", "C) Sınıftaki", "D) Bilirim ki"], 2,
         "Sınıftaki sözcüğünde -ki ektir ve bitişik yazılır.", None),

        ("Hangi cümlede ki ayrı yazılmalıdır?",
         ["A) Masadaki kalem", "B) Duvardaki saat", "C) Öyle güzel ki", "D) Bugünkü ders"], 2,
         "Öyle ki ifadesinde ki bağlaçtır.", None),

        ("'Benimki daha yeni.' cümlesindeki ki nedir?",
         ["A) Bağlaç", "B) İlgi zamiri", "C) Soru eki", "D) Bulunma eki"], 1,
         "Benimki sözcüğündeki -ki ilgi zamiridir ve bitişik yazılır.", None),

        ("Hangisinin yazımı doğrudur?",
         ["A) Oysaki", "B) Oysa ki", "C) Madem ki", "D) Halbuki değil"], 0,
         "Oysaki kalıplaşmış bağlaçtır ve bitişik yazılır.", None),

        ("Hangi cümlede ki yanlış yazılmıştır?",
         ["A) Sanki beni gördü.", "B) Evdeki eşyalar eski.", "C) Duydum ki taşınmışsın.", "D) Öyleki çok şaşırdım."], 3,
         "Öyle ki şeklinde ayrı yazılmalıdır.", None),

        ("Aşağıdakilerden hangisi bitişik yazılır?",
         ["A) Ne var ki", "B) İyi ki", "C) Mademki", "D) O kadar ki"], 2,
         "Mademki bitişik yazılır.", None),

        ("'Sokaktaki çocuklar oynuyor.' cümlesinde ki'nin görevi nedir?",
         ["A) Bağlaç", "B) Sıfat yapan ek", "C) Soru eki", "D) Zamir"], 1,
         "Sokaktaki sözcüğünde -ki, çocukları belirten sıfat yapar.", None),

        ("Hangi seçenekte ki ayrı yazılmıştır?",
         ["A) Dünkü", "B) Evdeki", "C) Seninki", "D) Demek ki"], 3,
         "Demek ki ifadesinde ki bağlaçtır.", None),

        ("Hangi cümle doğrudur?",
         ["A) Baktımki gelmiş.", "B) Öyle ki herkes şaşırdı.", "C) Yarın ki gezi iptal.", "D) Evde ki kitap kayıp."], 1,
         "Öyle ki bağlacı ayrı yazılır.", None),

        ("'Bahçedeki ağaç büyümüş.' cümlesinde ki neden bitişiktir?",
         ["A) Bağlaç olduğu için", "B) Sıfat yapan ek olduğu için", "C) Soru anlamı kattığı için", "D) Ünlem olduğu için"], 1,
         "Bahçedeki sözcüğünde -ki ektir.", None),

        ("Hangi sözcük yanlış yazılmıştır?",
         ["A) Bugünkü", "B) Dünkü", "C) Yarınki", "D) Ev deki"], 3,
         "Evdeki şeklinde bitişik yazılır.", None),

        ("Hangi cümlede bağlaç olan ki vardır?",
         ["A) Bahçedeki çiçek", "B) Sıradaki öğrenci", "C) Biliyorum ki gelecek", "D) Benimki kırıldı"], 2,
         "Biliyorum ki ifadesindeki ki bağlaçtır.", None),

        ("Aşağıdaki ifadelerden hangisi yanlış yazılmıştır?",
         ["A) İyi ki geldin.", "B) Sanki biliyor.", "C) Halbuki kolaydı.", "D) Madem ki geldin."], 3,
         "Mademki bitişik yazılır.", None),

        ("'Duvardaki tablo çok güzel.' cümlesinde ki hangi sözcüğe bağlıdır?",
         ["A) Tablo", "B) Güzel", "C) Duvardaki", "D) Çok"], 2,
         "Duvardaki sözcüğü tabloyu nitelemektedir.", None),

        ("Hangi cümlede yazım yanlışı yoktur?",
         ["A) Anladımki doğruymuş.", "B) Sınıftaki öğrenciler geldi.", "C) Ev deki ışık açık.", "D) Öyleki şaşırdım."], 1,
         "Sınıftaki sözcüğünde -ki doğru biçimde bitişik yazılmıştır.", None),

        ("'Ne yazık ki geç kaldık.' cümlesinde ki nasıl yazılır?",
         ["A) Bitişik", "B) Ayrı", "C) Kesme işaretiyle", "D) Tireyle"], 1,
         "Ne yazık ki ifadesinde ki bağlaçtır.", None),

        ("Hangi seçenekte ki'nin yazımı doğrudur?",
         ["A) Duydumki", "B) Evde ki", "C) Seninki", "D) Yarın ki"], 2,
         "Seninki sözcüğündeki -ki bitişik yazılır.", None)
    ],

    "Mi Soru Ekinin Yazımı": [
        ("Hangisinde soru eki doğru yazılmıştır?",
         ["A) Geldinmi?", "B) Geliyor musun?", "C) Yaparmısın?", "D) Güzelmi?"], 1,
         "Mi soru eki ayrı yazılır.", None),

        ("Aşağıdakilerden hangisi yanlıştır?",
         ["A) Biliyor musun?", "B) Güzel mi?", "C) Gelecek misin?", "D) Geldinmi?"], 3,
         "Geldin mi şeklinde ayrı yazılmalıdır.", None),

        ("Bu kitabı okudun ____?",
         ["A) mu", "B) mü", "C) mi", "D) mı"], 0,
         "Okudun sözcüğünün son ünlüsü u olduğu için mu kullanılır.", None),

        ("Hangi cümlede soru eki yanlış yazılmıştır?",
         ["A) Sen de gelecek misin?", "B) Hazır mısın?", "C) Bunu gördün mü?", "D) Evdemisin?"], 3,
         "Evde misin şeklinde ayrı yazılmalıdır.", None),

        ("'Çok güzelmiş.' sözcüğündeki mi ayrı yazılır mı?",
         ["A) Evet, her zaman", "B) Hayır, burada mi yoktur", "C) Kesme işaretiyle", "D) Tireyle"], 1,
         "Güzelmiş sözcüğünde mi soru eki değil, birleşik bir ek yapısı vardır.", None),

        ("Hangi cümlede mi doğru kullanılmıştır?",
         ["A) Geliyormusun?", "B) Beni duydun mu?", "C) Güzelmi?", "D) Okudunmu?"], 1,
         "Soru eki kendinden önceki kelimeden ayrı yazılır.", None),

        ("Çocuklar dışarı çıkacak ____?",
         ["A) mi", "B) mı", "C) mu", "D) mü"], 2,
         "Çıkacak sözcüğünün son ünlüsü a olduğu için mı değil mi? Soru ekinde büyük ünlü uyumuna göre 'mı' kullanılır.", None),

        ("Hangi cümlede soru eki doğru yazılmıştır?",
         ["A) Seninle gelirmisin?", "B) Bunu yapabilir mi?", "C) Güzelmi acaba?", "D) Geldinmi?"], 1,
         "Yapabilir mi ifadesinde soru eki ayrı yazılmıştır.", None),

        ("'Yarın bizimle gelecek misin?' cümlesinde mi'nin görevi nedir?",
         ["A) Soru anlamı katmak", "B) Zaman bildirmek", "C) Çoğul yapmak", "D) İsim türetmek"], 0,
         "Mi soru eki cümleye soru anlamı katar.", None),

        ("Hangi seçenekte yazım yanlışı vardır?",
         ["A) Biliyor musun?", "B) Sen de mi geldin?", "C) Güzel mi güzel bir gün.", "D) Hazırmısın?"], 3,
         "Hazır mısın şeklinde ayrı yazılmalıdır.", None),

        ("'Okula gidecek miyiz?' cümlesinde soru eki nasıl yazılmıştır?",
         ["A) Bitişik", "B) Ayrı", "C) Kesme işaretiyle", "D) Yanlış"], 1,
         "Mi soru eki ayrı yazılmıştır.", None),

        ("Hangi cümlede mi yanlış kullanılmıştır?",
         ["A) Sen de mi geldin?", "B) Bunu alır mısın?", "C) Evdemi kaldın?", "D) Biliyor musun?"], 2,
         "Evde mi şeklinde ayrı yazılmalıdır.", None),

        ("Bu kalem senin ____?",
         ["A) mi", "B) mı", "C) mu", "D) mü"], 3,
         "Senin sözcüğünün son ünlüsü i olduğu için mi kullanılır.", None),

        ("Hangi cümle doğru yazılmıştır?",
         ["A) Neden gelmedinmi?", "B) Beni anladın mı?", "C) Güzelmi güzel.", "D) Senmisin?"], 1,
         "Anladın mı ifadesinde soru eki ayrı yazılmıştır.", None),

        ("'Çalışıyor muydu?' ifadesinde mi nasıl yazılmıştır?",
         ["A) Ayrı", "B) Bitişik", "C) Yanlış", "D) Kesme işaretiyle"], 0,
         "Soru eki ayrı yazılır; ardından gelen ekler mi'ye bitişebilir.", None),

        ("Hangisinde mi soru eki yoktur?",
         ["A) Geldin mi?", "B) Güzel mi?", "C) Bir mi iki mi?", "D) Mimik"], 3,
         "Mimik sözcüğündeki mi, soru eki değildir.", None),

        ("Hangi cümlede yazım yanlışı yoktur?",
         ["A) Bunu biliyormusun?", "B) Senin mi?", "C) Hazırmı?", "D) Okudunmu?"], 1,
         "Senin mi ifadesinde soru eki ayrı yazılmıştır.", None),

        ("'Gelecek miydin?' sözcüğünde mi'den sonra gelen ek nasıl yazılır?",
         ["A) Ayrı", "B) Mi'ye bitişik", "C) Kesme işaretiyle", "D) Tireyle"], 1,
         "Soru ekinden sonra gelen ekler soru ekine bitişik yazılır.", None),

        ("Hangi cümlede soru eki doğru kullanılmıştır?",
         ["A) Bakar mısın?", "B) Bakarmısın?", "C) Bakar mı sın?", "D) Bakarmı sın?"], 0,
         "Bakar mısın şeklinde yazılır.", None),

        ("Aşağıdakilerden hangisi doğru yazılmıştır?",
         ["A) Geldimi?", "B) Gelmişmi?", "C) Gelmiş mi?", "D) Gelmişmı?"], 2,
         "Gelmiş mi şeklinde ayrı yazılır.", None)
    ],

    "Birleşik Kelimeler": [
        ("Hangisi bitişik yazılır?",
         ["A) Her şey", "B) Bir şey", "C) Kahvaltı", "D) Hiç bir"], 2,
         "Kahvaltı bitişik yazılır.", None),

        ("Hangisinin yazımı doğrudur?",
         ["A) Baş ucu", "B) Bilinç altı", "C) Hanımeli", "D) Ön söz"], 2,
         "Hanımeli bitişik yazılır.", None),

        ("Aşağıdakilerden hangisi ayrı yazılır?",
         ["A) Bilgisayar", "B) Gecekondu", "C) Her şey", "D) Kahvaltı"], 2,
         "Her şey ayrı yazılır.", None),

        ("Hangi sözcüğün yazımı yanlıştır?",
         ["A) Birçok", "B) Birkaç", "C) Hiçbir", "D) Herkez"], 3,
         "Herkez değil herkes yazılır.", None),

        ("Hangisi bitişik yazılan birleşik kelimedir?",
         ["A) Ön söz", "B) İş birliği", "C) Bilgisayar", "D) Her gün"], 2,
         "Bilgisayar bitişik yazılır.", None),

        ("Hangi ifade doğru yazılmıştır?",
         ["A) Bir çok insan", "B) Birçok insan", "C) Bir-çok insan", "D) Bir çokinsan"], 1,
         "Birçok bitişik yazılır.", None),

        ("Hangisi ayrı yazılır?",
         ["A) Akşamüstü", "B) Olağanüstü", "C) Pek çok", "D) Çekyat"], 2,
         "Pek çok ayrı yazılır.", None),

        ("Hangi sözcük bitişik yazılır?",
         ["A) Baş öğretmen", "B) Akşam üzeri", "C) Aslanağzı", "D) Ön yargı"], 2,
         "Aslanağzı bitişik yazılır.", None),

        ("Aşağıdakilerden hangisi doğru yazılmıştır?",
         ["A) Hiç bir", "B) Hiçbir", "C) Hiç-bir", "D) Hiç,bir"], 1,
         "Hiçbir bitişik yazılır.", None),

        ("Hangi kelime ayrı yazılır?",
         ["A) Kaptıkaçtı", "B) Hanımeli", "C) Ayaküstü", "D) Ön yargı"], 3,
         "Ön yargı ayrı yazılır.", None),

        ("Hangisi bitişik yazılır?",
         ["A) İş adamı", "B) Su böreği", "C) Bilinçaltı", "D) Ana dili"], 2,
         "Bilinçaltı bitişik yazılır.", None),

        ("Hangi seçenekte yazım yanlışı vardır?",
         ["A) Birkaç kişi", "B) Her gün", "C) Hiçbir şey", "D) Bir kaç kişi"], 3,
         "Birkaç bitişik yazılır.", None),

        ("Hangisi ayrı yazılması gereken bir ifadedir?",
         ["A) Çekyat", "B) Gökdelen", "C) Ön söz", "D) Kahvaltı"], 2,
         "Ön söz ayrı yazılır.", None),

        ("Aşağıdaki kelimelerden hangisi bitişik yazılır?",
         ["A) Pek çok", "B) Art arda", "C) Olağanüstü", "D) Yanı sıra"], 2,
         "Olağanüstü bitişik yazılır.", None),

        ("Hangi cümlede yazım yanlışı vardır?",
         ["A) Birçok öğrenci katıldı.", "B) Her şey hazır.", "C) Hiç bir şey bilmiyorum.", "D) Pek çok kitap okudum."], 2,
         "Hiçbir şey şeklinde yazılmalıdır.", None),

        ("Hangisi bitişik yazılır?",
         ["A) Göz yaşı", "B) Gözyaşı", "C) Göz-yaşı", "D) Göz,yaşı"], 1,
         "Gözyaşı bitişik yazılır.", None),

        ("Hangi ifade doğru yazılmıştır?",
         ["A) Artarda", "B) Ardı sıra", "C) Art arda", "D) Ard arda"], 2,
         "Art arda ayrı yazılır.", None),

        ("Hangisi bitişik yazılır?",
         ["A) Baş başa", "B) Yanı sıra", "C) Birdenbire", "D) Peş peşe"], 2,
         "Birdenbire bitişik yazılır.", None),

        ("Hangi kelime ayrı yazılır?",
         ["A) Sütlaç", "B) Hanımeli", "C) Ana sınıfı", "D) Gecekondu"], 2,
         "Ana sınıfı ayrı yazılır.", None),

        ("Hangi seçenekte tüm kelimeler doğru yazılmıştır?",
         ["A) Herşey - bir kaç", "B) Birçok - hiçbir", "C) Pekçok - önsöz", "D) Herkez - birşey"], 1,
         "Birçok ve hiçbir doğru yazılmıştır.", None)
    ],

    "Büyük Harflerin Kullanımı": [
        ("Hangisinde büyük harf kullanımı doğrudur?",
         ["A) ankara'ya gittim.", "B) Türkçe dersini seviyorum.", "C) pazartesi günü geldim.", "D) türkiye çok güzel."], 1,
         "Dil adları büyük harfle başlar.", None),

        ("Hangisi yanlış yazılmıştır?",
         ["A) Mustafa Kemal Atatürk", "B) Akdeniz Bölgesi", "C) istanbul Boğazı", "D) Türk Dil Kurumu"], 2,
         "İstanbul özel adı büyük harfle başlamalıdır.", None),

        ("Hangi cümlede özel ad doğru yazılmıştır?",
         ["A) ayşe kitap okuyor.", "B) Mehmet Ankara'ya gitti.", "C) türkiye büyüktür.", "D) ali geldi."], 1,
         "Mehmet ve Ankara özel adları büyük harfle başlar.", None),

        ("Hangi kelime cümle başında büyük yazılmalıdır?",
         ["A) kalem", "B) kitap", "C) bugün", "D) hepsi"], 3,
         "Cümleler büyük harfle başlar.", None),

        ("Hangi seçenekte bayram adı doğru yazılmıştır?",
         ["A) cumhuriyet bayramı", "B) Cumhuriyet Bayramı", "C) cumhuriyet Bayramı", "D) Cumhuriyet bayramı"], 1,
         "Ulusal bayram adlarının her kelimesi büyük harfle başlar.", None),

        ("Hangi cümlede büyük harf yanlışı vardır?",
         ["A) Türkçe konuşuyoruz.", "B) Van Gölü büyüktür.", "C) yaz tatili başladı.", "D) Türkiye'yi seviyorum."], 2,
         "Cümle başındaki Yaz sözcüğü büyük harfle başlamalıdır.", None),

        ("Hangi seçenekte kurum adı doğru yazılmıştır?",
         ["A) türk dil kurumu", "B) Türk Dil Kurumu", "C) Türk dil kurumu", "D) türk Dil Kurumu"], 1,
         "Kurum ve kuruluş adlarının kelimeleri büyük harfle başlar.", None),

        ("Hangi cümlede yön adı büyük harfle yazılmalıdır?",
         ["A) Türkiye'nin batısı", "B) Kuzey Anadolu", "C) evin güneyi", "D) şehrin doğusu"], 1,
         "Bölge ve özel coğrafi adlarda yön adları büyük harfle başlar.", None),

        ("Hangi cümle doğru yazılmıştır?",
         ["A) 29 ekim Cumhuriyet Bayramı", "B) 29 Ekim Cumhuriyet Bayramı", "C) 29 Ekim cumhuriyet bayramı", "D) 29 ekim cumhuriyet bayramı"], 1,
         "Tarih ve bayram adı doğru biçimde büyük harfle yazılmıştır.", None),

        ("Hangi sözcük özel ad değildir?",
         ["A) İzmir", "B) Türkiye", "C) kalem", "D) Atatürk"], 2,
         "Kalem tür adıdır, özel ad değildir.", None),

        ("Hangi cümlede kitap adı doğru yazılmıştır?",
         ["A) küçük prens'i okudum.", "B) Küçük Prens'i okudum.", "C) Küçük prens'i okudum.", "D) küçük Prens'i okudum."], 1,
         "Kitap adının kelimeleri büyük harfle başlar.", None),

        ("Hangi cümlede büyük harf kullanımı yanlıştır?",
         ["A) Ege Denizi", "B) Sakarya Nehri", "C) kızılırmak Nehri", "D) Marmara Denizi"], 2,
         "Kızılırmak özel adı büyük harfle başlamalıdır.", None),

        ("Hangi seçenekte millet adı doğru yazılmıştır?",
         ["A) türk", "B) Türk", "C) TÜrk", "D) tüRK"], 1,
         "Millet adları büyük harfle başlar.", None),

        ("Hangi cümle doğrudur?",
         ["A) Dün pazartesi günüydü.", "B) Dün Pazartesi günüydü.", "C) Dün PAZARTESİ günüydü.", "D) dün pazartesi günüydü."], 0,
         "Gün adları özel bir tarih belirtmiyorsa küçük harfle başlar.", None),

        ("Hangi cümlede büyük harf yanlışı yoktur?",
         ["A) ankara Kalesi", "B) Ankara Kalesi", "C) Ankara kalesi", "D) ankara kalesi"], 1,
         "Ankara Kalesi özel ad olarak büyük yazılır.", None),

        ("Hangi kelime dinî bayram adında büyük yazılmalıdır?",
         ["A) kurban", "B) bayramı", "C) Kurban Bayramı", "D) bayram"], 2,
         "Kurban Bayramı özel bayram adıdır.", None),

        ("Hangi cümlede kişi adı doğru yazılmıştır?",
         ["A) zeynep bugün geldi.", "B) Zeynep bugün geldi.", "C) zeynep Bugün geldi.", "D) ZEynep bugün geldi."], 1,
         "Kişi adları büyük harfle başlar.", None),

        ("Hangi cümlede büyük harf kullanımı doğrudur?",
         ["A) Atatürk 1881'de doğdu.", "B) atatürk 1881'de doğdu.", "C) Atatürk 1881'de Doğdu.", "D) atatürk 1881'de Doğdu."], 0,
         "Atatürk özel addır; cümle ortasındaki doğdu küçük yazılır.", None),

        ("Hangi seçenekte coğrafi ad doğru yazılmıştır?",
         ["A) karadeniz", "B) Karadeniz", "C) karaDeniz", "D) KARAd eniz"], 1,
         "Karadeniz özel coğrafi addır.", None),

        ("Aşağıdakilerden hangisi doğru yazılmıştır?",
         ["A) Türkçe Öğretmeni", "B) türkçe öğretmeni", "C) Türkçe öğretmeni", "D) TÜRKÇE öğretmeni"], 2,
         "Dil adı büyük, meslek adı küçük harfle yazılır.", None)
    ],

    "Sayıların Yazımı": [
        ("Hangisinin yazımı doğrudur?",
         ["A) 8 inci", "B) 8'inci", "C) 8.'inci", "D) 8 inci."], 1,
         "Sıra sayıları rakamla yazıldığında kesme işareti kullanılır.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) 5 inci", "B) beşinci", "C) 5'inci", "D) 5 ci"], 2,
         "Rakamla yazılan sıra sayılarında kesme işareti kullanılır.", None),

        ("Hangisinde sayı yanlış yazılmıştır?",
         ["A) 3'üncü", "B) 2'nci", "C) 1'inci", "D) 4'cü"], 3,
         "4'üncü şeklinde yazılmalıdır.", None),

        ("Aşağıdakilerden hangisi yazıyla doğru yazılmıştır?",
         ["A) Yanlız", "B) Yirmi üç", "C) Yirmiüç", "D) Yirmi-üç"], 1,
         "Yirmi üç ayrı yazılır.", None),

        ("Saat hangi seçenekte doğru yazılmıştır?",
         ["A) 14.30'da", "B) 14,30 da", "C) 14:30 da", "D) 14-30'da"], 0,
         "Saat bildiren sayılara gelen ekler kesme işaretiyle ayrılır.", None),

        ("Hangi sayı doğru yazılmıştır?",
         ["A) 2'nci", "B) 2 inci", "C) 2.'nci", "D) 2 ci"], 0,
         "İkinci şeklindeki sıra sayısı 2'nci olarak yazılabilir.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) 10'ar", "B) 10'şar", "C) 10'ar tane", "D) 10 ar"], 2,
         "Üleşme sayıları rakamla yazıldığında ek kesme işaretiyle ayrılır.", None),

        ("Hangi seçenekte sayı yazımı yanlıştır?",
         ["A) 15'inci", "B) 20'nci", "C) 3'üncü", "D) 5.'inci"], 3,
         "Sıra sayısında noktadan sonra ek getirilmez.", None),

        ("Hangi cümlede sayı doğru yazılmıştır?",
         ["A) 2026'da mezun olacağım.", "B) 2026 da mezun olacağım.", "C) 2026-da mezun olacağım.", "D) 2026da mezun olacağım."], 0,
         "Rakamla yazılan tarihe gelen ek kesme işaretiyle ayrılır.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) üç yüz elli", "B) üçyüzelli", "C) üç yüzelli", "D) üçyüz elli"], 0,
         "Sayılar sözcüklerle yazıldığında ayrı yazılır.", None),

        ("Hangi seçenekte sıra sayısı doğru gösterilmiştir?",
         ["A) 1.'inci", "B) 1'inci", "C) 1 inci", "D) 1-inci"], 1,
         "Birinci, 1'inci biçiminde yazılabilir.", None),

        ("Hangisinde saat yazımı doğrudur?",
         ["A) Saat 09.15'te buluşalım.", "B) Saat 09.15 te buluşalım.", "C) Saat 09:15 te buluşalım.", "D) Saat 09,15'te buluşalım."], 0,
         "Saat ve dakika arasına nokta konur; ek kesme işaretiyle ayrılır.", None),

        ("Hangi cümlede sayıların yazımı doğrudur?",
         ["A) 5'er kişi geldi.", "B) 5'er tane aldım.", "C) 5 er kişi geldi.", "D) 5'şer kişi geldi."], 1,
         "Beşer, 5'er biçiminde yazılır.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) 1 milyon", "B) 1milyon", "C) 1-milyon", "D) 1,milyon"], 0,
         "Sayı ile milyon sözcüğü ayrı yazılır.", None),

        ("Hangi seçenekte tarih doğru yazılmıştır?",
         ["A) 19 Mayıs 1919", "B) 19mayıs1919", "C) 19 Mayıs, 1919", "D) 19-Mayıs-1919"], 0,
         "Tarih bildiren gün, ay ve yıl bu biçimde yazılabilir.", None),

        ("Hangi sayı yazıyla doğru yazılmıştır?",
         ["A) kırkbeş", "B) kırk beş", "C) kırk-beş", "D) kırk,beş"], 1,
         "Sayılar ayrı yazılır.", None),

        ("Hangisinde yazım yanlışı vardır?",
         ["A) 7'nci sınıf", "B) 8'inci sınıf", "C) 6'ıncı sınıf", "D) 5'inci sınıf"], 2,
         "Altıncı, 6'ncı biçiminde yazılır.", None),

        ("Hangi seçenekte yüzde ifadesi doğru yazılmıştır?",
         ["A) %25", "B) % 25", "C) 25%", "D) yüzde%25"], 0,
         "Yüzde işareti sayının önüne bitişik yazılır.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) 3 kat", "B) 3kat", "C) 3-kat", "D) 3,kat"], 0,
         "Sayı ile ölçü veya miktar bildiren sözcükler ayrı yazılır.", None),

        ("Hangi cümlede sayı yazımı doğrudur?",
         ["A) Sınav 12.00'de başlayacak.", "B) Sınav 12,00'de başlayacak.", "C) Sınav 12:00 de başlayacak.", "D) Sınav 12.00 de başlayacak."], 0,
         "Saat yazımında nokta kullanılır ve ek kesmeyle ayrılır.", None)
    ],

    "Kısaltmaların Yazımı": [
        ("Hangisinin yazımı doğrudur?",
         ["A) T.D.K.", "B) TDK", "C) T-D-K", "D) T d k"], 1,
         "Kurum ve kuruluş kısaltmaları genellikle noktasız yazılır.", None),

        ("Hangisi doğrudur?",
         ["A) TBMM'ye", "B) TBMM ye", "C) T.B.M.M.'ye", "D) Tbmm'ye"], 0,
         "Büyük harfli kısaltmalara gelen ekler kesme işaretiyle ayrılır.", None),

        ("Hangisinin kısaltması yanlıştır?",
         ["A) Türkiye - TR", "B) Türk Dil Kurumu - TDK", "C) Türkiye Büyük Millet Meclisi - TBMM", "D) Millî Eğitim Bakanlığı - MEB"], 0,
         "Türkiye'nin yaygın ülke kodu TR'dir; diğerleri kurum kısaltmalarıdır.", None),

        ("Hangi kısaltmaya gelen ek doğru yazılmıştır?",
         ["A) TDK nın", "B) TDK'nın", "C) T.D.K'nın", "D) TDK-nın"], 1,
         "Kısaltmaya gelen ek kesme işaretiyle ayrılır.", None),

        ("Hangisi ölçü biriminin doğru kısaltmasıdır?",
         ["A) kg.", "B) kg", "C) Kğ", "D) k.g."], 1,
         "Kilogramın kısaltması kg şeklindedir ve nokta kullanılmaz.", None),

        ("Hangisinin kısaltması doğru yazılmıştır?",
         ["A) Dr", "B) Dr.", "C) D.R.", "D) d.r"], 1,
         "Doktor unvanının kısaltması Dr. biçimindedir.", None),

        ("Hangi kısaltma noktasız yazılır?",
         ["A) Cad.", "B) Sok.", "C) Prof.", "D) TBMM"], 3,
         "Büyük harflerden oluşan kurum kısaltmaları genellikle noktasızdır.", None),

        ("Hangi kullanım doğrudur?",
         ["A) ABD'ye", "B) ABD ye", "C) A.B.D.'ye", "D) AbD'ye"], 0,
         "ABD kısaltmasına gelen ek kesme işaretiyle ayrılır.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) cm", "B) Cm.", "C) c.m.", "D) CM."], 0,
         "Santimetrenin kısaltması cm şeklindedir.", None),

        ("Hangi seçenekte kısaltma yanlıştır?",
         ["A) T.C.", "B) TDK", "C) TBMM", "D) T.D.K."], 3,
         "TDK genellikle noktasız yazılır.", None),

        ("'Prof. Dr. Ahmet Yılmaz' ifadesinde kısaltmalar neyi belirtir?",
         ["A) Kurum adını", "B) Unvanları", "C) Ölçüleri", "D) Ülkeleri"], 1,
         "Prof. ve Dr. unvan kısaltmalarıdır.", None),

        ("Hangi kullanım doğrudur?",
         ["A) MEB'de", "B) MEB de", "C) M.E.B.'de", "D) meb'de"], 0,
         "MEB kısaltmasına gelen ek kesme işaretiyle ayrılır.", None),

        ("Hangisi uzunluk ölçüsünün kısaltmasıdır?",
         ["A) km", "B) Km.", "C) k.m.", "D) KM."], 0,
         "Kilometrenin kısaltması km'dir.", None),

        ("Hangi cümlede kısaltma doğru kullanılmıştır?",
         ["A) TDK'ye başvurdum.", "B) TDK ye başvurdum.", "C) T.D.K'ye başvurdum.", "D) Tdk'ye başvurdum."], 0,
         "Kısaltmaya gelen ek kesme işaretiyle ayrılır.", None),

        ("Hangi kısaltma bir kurum adını karşılar?",
         ["A) cm", "B) kg", "C) TBMM", "D) km"], 2,
         "TBMM, Türkiye Büyük Millet Meclisinin kısaltmasıdır.", None),

        ("Hangi kısaltmanın sonunda nokta bulunur?",
         ["A) TDK", "B) TBMM", "C) Prof.", "D) MEB"], 2,
         "Profesör unvanının kısaltması Prof. şeklindedir.", None),

        ("Hangi kullanım yanlıştır?",
         ["A) ABD'den", "B) TDK'nin", "C) TBMM'nin", "D) MEB nin"], 3,
         "MEB'nin şeklinde kesme işareti kullanılmalıdır.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) Litre - lt", "B) Litre - L", "C) Litre - ltr.", "D) Litre - Lt."], 1,
         "Litre için L veya l simgesi kullanılır.", None),

        ("Hangi kısaltma ülke adını belirtir?",
         ["A) TDK", "B) TBMM", "C) ABD", "D) MEB"], 2,
         "ABD, Amerika Birleşik Devletleri'nin kısaltmasıdır.", None),

        ("Aşağıdakilerden hangisi doğru yazılmıştır?",
         ["A) T.C. vatandaşı", "B) T.C vatandaşı", "C) T.C.. vatandaşı", "D) Tc vatandaşı"], 0,
         "Türkiye Cumhuriyeti kısaltması T.C. şeklindedir.", None)
    ],

    "Sık Karıştırılan Sözcükler": [
        ("Hangisinin yazımı doğrudur?",
         ["A) Yanlız", "B) Yalnız", "C) Herkez", "D) Kirbit"], 1,
         "Doğru yazım yalnız şeklindedir.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) Şöför", "B) Eşortman", "C) Orijinal", "D) Traş"], 2,
         "Doğru yazım orijinal şeklindedir.", None),

        ("Hangi sözcük yanlış yazılmıştır?",
         ["A) Yanlış", "B) Eşofman", "C) Herkes", "D) Yanlız"], 3,
         "Yalnız sözcüğü y-a-l-n-ı-z şeklinde yazılır.", None),

        ("Hangisinin yazımı doğrudur?",
         ["A) Kirpik", "B) Kiprik", "C) Kirbik", "D) Kirbik"], 0,
         "Doğru yazım kirpik şeklindedir.", None),

        ("Hangi sözcük doğru yazılmıştır?",
         ["A) Laboratuvar", "B) Labaratuvar", "C) Laboratuar", "D) Labaratuar"], 0,
         "Doğru yazım laboratuvar şeklindedir.", None),

        ("Hangisinin yazımı yanlıştır?",
         ["A) Egzoz", "B) Egsoz", "C) Orijinal", "D) Şemsiye"], 1,
         "Doğru yazım egzoz şeklindedir.", None),

        ("Hangi sözcük doğru yazılmıştır?",
         ["A) Şoför", "B) Şöför", "C) Şofor", "D) Şöfor"], 0,
         "Doğru yazım şoför şeklindedir.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) Tıraş", "B) Traş", "C) Tıraşş", "D) Tiraş"], 0,
         "Doğru yazım tıraş şeklindedir.", None),

        ("Hangi sözcük yanlış yazılmıştır?",
         ["A) Mütevazı", "B) Sürpriz", "C) Kirbit", "D) Şemsiye"], 2,
         "Doğru yazım kibrit şeklindedir.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) Herkez", "B) Herkes", "C) Herkesler", "D) Herkezler"], 1,
         "Doğru yazım herkes şeklindedir.", None),

        ("Hangi sözcüğün yazımı doğrudur?",
         ["A) İddaa", "B) İddia", "C) İdia", "D) İddea"], 1,
         "Doğru yazım iddia şeklindedir.", None),

        ("Hangisinin yazımı yanlıştır?",
         ["A) Şemsiye", "B) Makine", "C) Meyva", "D) Kılavuz"], 2,
         "Doğru yazım meyve şeklindedir.", None),

        ("Hangi sözcük doğru yazılmıştır?",
         ["A) Kılavuz", "B) Klavuz", "C) Kılavız", "D) Klavız"], 0,
         "Doğru yazım kılavuz şeklindedir.", None),

        ("Hangisinin yazımı doğrudur?",
         ["A) Süpriz", "B) Sürpriz", "C) Sürpiz", "D) Süpriz"], 1,
         "Doğru yazım sürpriz şeklindedir.", None),

        ("Hangi sözcük yanlış yazılmıştır?",
         ["A) Makine", "B) Eşofman", "C) Meyve", "D) Müsade"], 3,
         "Doğru yazım müsaade şeklindedir.", None),

        ("Hangisi doğru yazılmıştır?",
         ["A) Şarz", "B) Şarj", "C) Şarş", "D) Şarç"], 1,
         "Doğru yazım şarj şeklindedir.", None),

        ("Hangi sözcük doğru yazılmıştır?",
         ["A) Antreman", "B) Antrenman", "C) Antıreman", "D) Antraman"], 1,
         "Doğru yazım antrenman şeklindedir.", None),

        ("Hangisinin yazımı yanlıştır?",
         ["A) İnisiyatif", "B) Orijinal", "C) Eşofman", "D) İnsiyatif"], 3,
         "Doğru yazım inisiyatif şeklindedir.", None),

        ("Hangi sözcük doğru yazılmıştır?",
         ["A) Poğaça", "B) Poğaçağ", "C) Poğaçha", "D) Poğaca"], 0,
         "Doğru yazım poğaça şeklindedir.", None),

        ("Hangi seçenekte tüm sözcükler doğru yazılmıştır?",
         ["A) Yalnız - herkes - şoför", "B) Yanlız - herkez - şöför", "C) Yalnız - herkez - şoför", "D) Yanlış - herkes - şöför"], 0,
         "Yalnız, herkes ve şoför doğru yazımlardır.", None)
    ]
}


# ---------------- GÖRSEL SORULAR ----------------

gorseller = {
    "De / Da'nın Yazımı": {
        12: """
        <div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3">
        <b>Cümle:</b><br><br>
        <span style="font-size:20px;color:#1555b5">Annem de babam da bugün gelecek.</span>
        <hr>
        <small>Cümledeki bağlaçları incele.</small>
        </div>
        """
    },
    "Ki'nin Yazımı": {
        9: """
        <div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3">
        <b>Örnekler:</b>
        <table style="width:100%;border-collapse:collapse">
        <tr><th style="padding:8px;border:1px solid #ddd">Sözcük</th><th style="padding:8px;border:1px solid #ddd">Yazım</th></tr>
        <tr><td style="padding:8px;border:1px solid #ddd">Evdeki</td><td style="padding:8px;border:1px solid #ddd">Bitişik</td></tr>
        <tr><td style="padding:8px;border:1px solid #ddd">Duydum ki</td><td style="padding:8px;border:1px solid #ddd">Ayrı</td></tr>
        <tr><td style="padding:8px;border:1px solid #ddd">Seninki</td><td style="padding:8px;border:1px solid #ddd">Bitişik</td></tr>
        </table>
        </div>
        """
    },
    "Büyük Harflerin Kullanımı": {
        8: """
        <div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3">
        <b>Tarih bilgisi</b>
        <div style="font-size:24px;color:#1555b5;text-align:center;padding:15px">
        29 Ekim 1923
        </div>
        <p style="text-align:center">Cumhuriyet'in ilan edildiği tarih</p>
        </div>
        """
    },
    "Sayıların Yazımı": {
        14: """
        <div style="background:white;padding:15px;border-radius:12px;border:1px solid #dce5f3">
        <b>Sıra sayıları</b>
        <table style="width:100%;border-collapse:collapse">
        <tr><th style="padding:8px;border:1px solid #ddd">Sayı</th><th style="padding:8px;border:1px solid #ddd">Yazılışı</th></tr>
        <tr><td style="padding:8px;border:1px solid #ddd">1</td><td style="padding:8px;border:1px solid #ddd">1'inci</td></tr>
        <tr><td style="padding:8px;border:1px solid #ddd">2</td><td style="padding:8px;border:1px solid #ddd">2'nci</td></tr>
        <tr><td style="padding:8px;border:1px solid #ddd">3</td><td style="padding:8px;border:1px solid #ddd">3'üncü</td></tr>
        </table>
        </div>
        """
    }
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

toplam_soru = sum(len(s) for s in soru_bankasi.values())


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
    st.session_state.soru_konu_secimi = list(soru_bankasi.keys())[0]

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


def soru_kimligi(konu, index):
    return f"lgs_v2_{list(soru_bankasi.keys()).index(konu)}_{index + 1}"


def soru_goster(konu, index):
    sorular = soru_bankasi[konu]
    soru = sorular[index]
    qid = soru_kimligi(konu, index)

    metin, secenekler, dogru_index, aciklama, _ = soru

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

    gorsel = gorseller.get(konu, {}).get(index)
    if gorsel:
        st.markdown(gorsel, unsafe_allow_html=True)

    onceki_cevap = st.session_state.cevaplar.get(qid)

    cevap = st.radio(
        "Cevabını seç:",
        secenekler,
        index=onceki_cevap,
        key=f"cevap_radio_{qid}",
        disabled=st.session_state.kontrol_edilenler.get(qid, False)
    )

    if cevap is not None:
        st.session_state.cevaplar[qid] = secenekler.index(cevap)

    kontrol_edildi = st.session_state.kontrol_edilenler.get(qid, False)

    if not kontrol_edildi:
        if st.button(
            "✅ Cevabımı Kontrol Et",
            key=f"kontrol_{qid}",
            use_container_width=True
        ):
            if cevap is None:
                st.warning("Önce bir seçenek işaretlemelisin.")
            else:
                secilen_index = secenekler.index(cevap)
                dogru_mu = secilen_index == dogru_index

                try:
                    sonuc = supabase.rpc(
                        "record_answer",
                        {
                            "p_question_id": qid,
                            "p_is_correct": dogru_mu
                        }
                    ).execute()

                    yeni_kayit = sonuc.data is True

                    st.session_state.kontrol_edilenler[qid] = True
                    st.session_state.soru_sonuc[qid] = {
                        "dogru": dogru_mu,
                        "aciklama": aciklama,
                        "yeni_kayit": yeni_kayit
                    }
                    st.rerun()

                except Exception as e:
                    st.error("Cevap kaydedilemedi.")
                    st.code(f"{type(e).__name__}: {str(e)[:400]}")

    if kontrol_edildi:
        sonuc = st.session_state.soru_sonuc.get(qid, {})

        st.divider()

        if sonuc.get("dogru"):
            if sonuc.get("yeni_kayit"):
                st.success("🎉 Harika! Doğru cevap! +10 puan")
            else:
                st.success("🎉 Doğru cevap!")
                st.info("Bu soruyu daha önce çözdüğün için tekrar puan kazanmadın.")
        else:
            st.error("❌ Yanlış cevap. Bir sonraki soruda daha dikkatli ol!")

        st.info(sonuc.get("aciklama", aciklama))

    st.divider()

    onceki, bosluk, sonraki = st.columns([1, 1, 1])

    with onceki:
        st.button(
            "⬅️ Önceki Soru",
            key=f"onceki_{qid}",
            disabled=index == 0,
            use_container_width=True,
            on_click=soru_degistir,
            args=(index - 1,)
        )

    with sonraki:
        st.button(
            "Sonraki Soru ➡️",
            key=f"sonraki_{qid}",
            disabled=index == len(sorular) - 1,
            use_container_width=True,
            on_click=soru_degistir,
            args=(index + 1,)
        )


def soru_degistir(yeni_index):
    st.session_state.soru_index = yeni_index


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

            ilerleme = min(cozulen / toplam_soru, 1.0)

            st.markdown("""
            <div class="message-card">
                <h3>💡 Günün Mesajı</h3>
                <p><i>“Başarı bir günde gelmez. Her gün attığın küçük adımlar seni hedefine yaklaştırır.”</i></p>
                <p><b>Hayallerine bir adım daha yakınsın!</b> 🚀</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="section-title">🎯 Soru Bankası İlerlemen</div>', unsafe_allow_html=True)
            st.progress(ilerleme)
            st.write(f"Toplam {toplam_soru} Türkçe sorusundan {min(cozulen, toplam_soru)} tanesini çözdün.")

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
                            st.button("Türkçe Sorularına Git", key="ders_turkce",
                                      use_container_width=True, on_click=sayfaya_git,
                                      args=("✏️ Soru Çöz",))
                        else:
                            st.button("Yakında Eklenecek", key=f"ders_{index}",
                                      disabled=True, use_container_width=True)

        # ---------------- SORU ÇÖZ ----------------

        elif secilen_sayfa == "✏️ Soru Çöz":

            sayfa_basligi("✏️ Soru Çöz", "Bilgini test et, doğru cevaplarla puan kazan!")

            ders = st.selectbox("Ders seç:", dersler, key="soru_ders")

            if ders != "Türkçe":
                st.info("Bu dersin soruları çok yakında eklenecek.")

            else:
                st.markdown("### 📘 Türkçe - Yazım Kuralları")

                konular = list(soru_bankasi.keys())
                konu = st.selectbox(
                    "Konu seç:",
                    konular,
                    key="soru_konu"
                )

                if konu != st.session_state.soru_konu_secimi:
                    st.session_state.soru_konu_secimi = konu
                    st.session_state.soru_index = 0
                    st.rerun()

                sorular = soru_bankasi[konu]
                soru_index = st.session_state.soru_index

                st.caption(f"Bu konuda {len(sorular)} soru bulunuyor.")

                soru_goster(konu, soru_index)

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

            ilerleme = min(cozulen / toplam_soru, 1.0)
            st.progress(ilerleme)

            st.write(f"Mevcut Türkçe soru bankasında {toplam_soru} soru bulunuyor.")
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
