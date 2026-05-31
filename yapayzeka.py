import pandas as pd
import re
 
print("=" * 60)
print("   MÜLAKAT HAZIRLIK SİSTEMİ   ")
print("=" * 60)
 
# ─── DATASET YÜKLEME ──────────────────────────────────────────
try:
    print("[Sistem] Dataset yükleniyor...")
    df = pd.read_csv("job_summary.csv", usecols=["job_link", "job_summary"], nrows=100_000)
    df = df.dropna()
    df["pozisyon"] = df["job_link"].str.extract(r'jobs/view/([^/]+)-at-', expand=False)
    df["pozisyon"] = df["pozisyon"].fillna("genel-pozisyon").str.replace("-", " ").str.title()
    print(f"[Sistem] ✅ {len(df):,} ilan yüklendi.\n")
except FileNotFoundError:
    print("❌ job_summary.csv bulunamadı!")
    exit()
 
# ─── KULLANICI GİRİŞİ ─────────────────────────────────────────
print("CV'nizdeki bilgileri Türkçe yazın.")
print("Örnek: 'Python, SQL, veri analizi, 3 yıl deneyim'\n")
kullanici_cv = input("CV Metniniz: ").strip()
 
if not kullanici_cv:
    print("❌ Boş giriş.")
    exit()
 
# ─── POZİSYON EŞLEŞTIRME ──────────────────────────────────────
TERCUME = {
    "yazılım": "software", "geliştirici": "developer", "mühendis": "engineer",
    "veri": "data", "analist": "analyst", "makine öğrenmesi": "machine learning",
    "doktor": "physician", "cerrah": "surgeon", "cerrahi": "surgery",
    "hemşire": "nurse", "hasta": "patient", "tıbbi": "medical",
    "pazarlama": "marketing", "muhasebe": "accounting", "finans": "finance",
    "yönetici": "manager", "tasarım": "design", "güvenlik": "security",
    "öğretmen": "teacher", "eğitim": "education", "hukuk": "legal",
    "mimar": "architect", "inşaat": "construction", "elektrik": "electrical",
    "sushi": "chef", "aşçı": "chef", "mutfak": "kitchen",
    "avukat": "attorney", "danışman": "consultant", "satış": "sales",
}
 
arama_metni = kullanici_cv.lower()
for tr, en in TERCUME.items():
    arama_metni = arama_metni.replace(tr, en)
 
STOPWORDS = {"and", "with", "your", "that", "this", "from", "have", "will",
             "için", "ile", "bir", "bu", "ve", "de", "da", "the", "of", "in"}
kelimeler = [k for k in re.findall(r'\b[a-zçğışöü]{3,20}\b', arama_metni)
             if k not in STOPWORDS]
 
print("\n[Sistem] En uygun pozisyon aranıyor...")
en_uygun = None
 
for kelime in kelimeler:
    filtre = df[df["job_summary"].str.lower().str.contains(kelime, na=False, regex=False)]
    if not filtre.empty:
        en_uygun = filtre.iloc[0]
        break
 
if en_uygun is None:
    en_uygun = df.iloc[0]
 
pozisyon_adi = str(en_uygun["pozisyon"])
ilan_metni   = str(en_uygun["job_summary"])[:1000]
 
print(f"[Sistem] ✅ Eşleşen pozisyon: {pozisyon_adi.upper()}")
 
# ─── SORULARI OLUŞTUR ─────────────────────────────────────────
cv_becerileri = [k.strip() for k in re.split(r'[,،]', kullanici_cv) if len(k.strip()) > 2]
 
TEKNIK_SORULAR = [
    "'{beceri}' konusundaki deneyiminizi detaylı anlatır mısınız?",
    "'{beceri}' kullanarak tamamladığınız en başarılı projenizi paylaşır mısınız?",
    "'{beceri}' alanında kendinizi geliştirmek için ne tür çalışmalar yapıyorsunuz?",
    "'{beceri}' konusunda karşılaştığınız en zorlu sorunu nasıl çözdünüz?",
    "'{beceri}' ile ilgili en son öğrendiğiniz yenilik veya gelişme nedir?",
]
 
DAVRANISSAL_SORULAR = [
    "Bir ekip projesinde anlaşmazlık yaşadığınızda nasıl bir yol izlersiniz?",
    "Kendinizi 5 yıl sonra nerede görüyorsunuz?",
    "Baskı altında çalışırken verimliliğinizi nasıl korursunuz?",
    "Şimdiye kadar yaptığınız en büyük hata neydi ve ne öğrendiniz?",
    "Neden bu pozisyon için başvurdunuz, bizi neden tercih ettiniz?",
]
 
sorular = []
for i, beceri in enumerate(cv_becerileri[:3]):
    kalip = TEKNIK_SORULAR[i % len(TEKNIK_SORULAR)]
    sorular.append(kalip.format(beceri=beceri.strip()))
 
sorular.append(DAVRANISSAL_SORULAR[0])
sorular.append(DAVRANISSAL_SORULAR[1])
 
# ─── CEVAP DEĞERLENDİRME FONKSİYONU ──────────────────────────
def cevabi_degerlendir(soru, cevap, beceri):
    cevap_lower = cevap.lower()
    puan = 0
    geri_bildirim = []
 
    # 1. Uzunluk kontrolü
    kelime_sayisi = len(cevap.split())
    if kelime_sayisi < 10:
        geri_bildirim.append("⚠️  Cevabınız çok kısa. Daha fazla detay verin.")
    elif kelime_sayisi >= 30:
        puan += 2
        geri_bildirim.append("✅ Cevap uzunluğu iyi.")
    else:
        puan += 1
        geri_bildirim.append("💡 Cevabınızı biraz daha detaylandırabilirsiniz.")
 
    # 2. Somut örnek kontrolü
    ornek_kelimeler = ["örneğin", "mesela", "projede", "çalışırken", "yaptım",
                       "kullandım", "geliştirdim", "başardım", "sonucunda",
                       "example", "project", "worked", "developed", "achieved"]
    if any(k in cevap_lower for k in ornek_kelimeler):
        puan += 2
        geri_bildirim.append("✅ Somut örnek verdiniz, bu çok iyi!")
    else:
        geri_bildirim.append("⚠️  Somut bir örnek veya proje ekleyin. (Örn: 'X projesinde...')")
 
    # 3. Beceri kelimesi geçiyor mu
    if beceri.lower() in cevap_lower:
        puan += 1
        geri_bildirim.append("✅ İlgili beceriden bahsettiniz.")
    else:
        geri_bildirim.append(f"💡 Cevabınızda '{beceri}' kelimesini veya ilgili kavramları kullanın.")
 
    # 4. Sonuç/çıktı var mı
    sonuc_kelimeler = ["sonuç", "başardım", "tamamladım", "iyileştirdim", "arttırdım",
                       "azalttım", "çözdüm", "result", "achieved", "improved", "reduced"]
    if any(k in cevap_lower for k in sonuc_kelimeler):
        puan += 2
        geri_bildirim.append("✅ Sonuç odaklı cevap verdiniz, harika!")
    else:
        geri_bildirim.append("💡 Cevabınıza bir sonuç ekleyin. (Örn: 'Bu sayede %20 iyileşme sağladım')")
 
    # 5. Puan hesapla
    if puan >= 6:
        seviye = "🟢 GÜÇLÜ CEVAP"
    elif puan >= 3:
        seviye = "🟡 ORTA SEVİYE CEVAP"
    else:
        seviye = "🔴 GELİŞTİRİLMESİ GEREKEN CEVAP"
 
    return seviye, puan, geri_bildirim
 
 
# ─── MÜLAKATı BAŞLAT ──────────────────────────────────────────
print("\n" + "=" * 60)
print(f"📋 MÜLAKAT BAŞLIYOR — Pozisyon: {pozisyon_adi.upper()}")
print("=" * 60)
print("Her soruyu okuyun ve cevabınızı yazın. Hazır olunca Enter'a basın.\n")
 
toplam_puan = 0
maks_puan = len(sorular) * 7
 
for i, soru in enumerate(sorular, 1):
    print(f"\n{'─'*60}")
    print(f"SORU {i}/{len(sorular)}: {soru}")
    print('─'*60)
    cevap = input("Cevabınız: ").strip()
 
    if not cevap:
        print("⚠️  Cevap verilmedi, sonraki soruya geçiliyor.")
        continue
 
    # Beceriyi bul
    if i <= len(cv_becerileri):
        beceri = cv_becerileri[i-1]
    else:
        beceri = pozisyon_adi
 
    seviye, puan, geri_bildirim = cevabi_degerlendir(soru, cevap, beceri)
    toplam_puan += puan
 
    print(f"\n📊 DEĞERLENDİRME: {seviye} ({puan}/7 puan)")
    print("\nGeri Bildirim:")
    for g in geri_bildirim:
        print(f"  {g}")
 
# ─── GENEL SONUÇ ──────────────────────────────────────────────
print("\n" + "=" * 60)
print("🏆 MÜLAKAT SONUCU")
print("=" * 60)
 
oran = (toplam_puan / maks_puan) * 100 if maks_puan > 0 else 0
 
print(f"\nToplam Puan: {toplam_puan}/{maks_puan}")
print(f"Başarı Oranı: %{oran:.0f}\n")
 
if oran >= 75:
    print("🟢 Tebrikler! Mülakat performansınız çok iyi.")
    print("   Bu pozisyon için hazır görünüyorsunuz!")
elif oran >= 50:
    print("🟡 Orta düzey performans.")
    print("   Somut örnekler ve sonuç odaklı cevaplar üzerinde çalışın.")
else:
    print("🔴 Geliştirilmesi gereken alanlar var.")
    print("   Her cevaba somut proje ve sonuç eklemeye odaklanın.")
 
# ─── EKSİK ANALİZİ ────────────────────────────────────────────
print("\n" + "=" * 60)
print("🔍 CV'NİZDEKİ EKSİK KAVRAMLAR")
print("=" * 60)
 
GENEL_STOP = {
    "that", "with", "your", "from", "have", "will", "about", "their",
    "also", "must", "able", "work", "team", "good", "role", "strong",
    "using", "well", "each", "more", "than", "which", "into", "both",
    "such", "this", "some", "over", "when", "then", "been", "they",
    "them", "were", "please", "apply", "join", "position", "candidate",
    "experience", "required", "preferred", "including", "responsibilities",
    "requirements", "opportunity", "looking", "seeking", "help", "make",
    "need", "great", "like", "time", "year", "years", "working",
    "provide", "support", "manage", "skills", "ability", "additional",
    "across", "follow", "high", "level", "based", "under", "other",
    "related", "within", "between", "began", "accessories", "grove",
    "since", "collecting", "labor", "during", "after", "before",
    "every", "another", "however", "although", "whether", "through",
    "without", "against", "because", "always", "never", "often",
    "still", "already", "again", "around", "along", "behind", "below",
    "above", "until", "unless", "except", "beyond", "these", "those",
    "there", "where", "while", "would", "could", "should", "their"
}
 
ilan_kelimeleri = set(re.findall(r'\b[a-z]{4,15}\b', ilan_metni.lower()))
cv_kelimeleri   = set(re.findall(r'\b[a-zçğışöü]{3,20}\b', kullanici_cv.lower()))
cv_kelimeleri.update(re.findall(r'\b[a-z]{3,15}\b', arama_metni.lower()))
 
eksikler = sorted(ilan_kelimeleri - cv_kelimeleri - GENEL_STOP)
anlamli_eksikler = [e for e in eksikler if len(e) > 5][:8]
 
print(f"\n'{pozisyon_adi}' pozisyonu için CV'nizde eksik görünen kavramlar:\n")
 
if anlamli_eksikler:
    for i, eksik in enumerate(anlamli_eksikler, 1):
        print(f"  {i}. ❌  {eksik.upper()}")
    print("\n💡 Bu kavramları CV'nize ve LinkedIn profilinize eklemeyi düşünün.")
else:
    print("  ✅ CV'niz bu pozisyon için oldukça kapsamlı görünüyor!")
 
print("\n" + "=" * 60)
print("İyi şanslar! 🚀")
print("=" * 60)
 
 
