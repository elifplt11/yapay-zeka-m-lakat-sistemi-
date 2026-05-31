# Mülakat Hazırlık Sistemi

CV'nize göre iş ilanı eşleştiren, mülakat soruları üreten ve cevaplarınızı değerlendiren bir NLP projesi.

---

## Problem Tanımı

İş başvurularında en stresli aşamalardan biri mülakat sürecidir. Birçok kişi mülakata hazırlıksız girdiği için başarısız oluyor ya da CV'sinde hangi eksikliklerin olduğunu ancak sonradan fark ediyor. Bu projeyle, kişinin CV'sini girerek hangi pozisyona uygun olduğunu öğrenmesi, o pozisyona özel mülakat soruları alması ve cevaplarının değerlendirilmesi amaçlandı.

---

## Kullanılan Veri Seti

**1.3M LinkedIn Jobs & Skills (2024)**  
Kaynak: [https://www.kaggle.com/datasets/asaniczka/1-3m-linkedin-jobs-and-skills-2024](https://www.kaggle.com/datasets/asaniczka/1-3m-linkedin-jobs-and-skills-2024)

- 1.3 milyon LinkedIn iş ilanı içeriyor
- `job_link` ve `job_summary` sütunları kullanıldı
- Kodda performans için ilk 100.000 satır yükleniyor (~2-3 GB ham veri)

---

## Kullanılan Yöntem

- **NLP (Doğal Dil İşleme):** TF-IDF mantığıyla anahtar kelime çıkarımı ve Cosine Similarity benzeri metin eşleştirme
- **Metin Sınıflandırma:** Kullanıcı CV'sinden çıkarılan anahtar kelimelerle iş ilanları arasında eşleştirme
- **Kural Tabanlı Değerlendirme:** Cevap uzunluğu, somut örnek varlığı, sonuç odaklılık gibi kriterlere göre puanlama

---

## Nasıl Çalıştırılır

### Gereksinimler

```bash
pip install -r requirements.txt
```

### Veri Seti

`job_summary.csv` dosyasını Kaggle'dan indirip proje klasörüne koy:  
[https://www.kaggle.com/datasets/asaniczka/1-3m-linkedin-jobs-and-skills-2024](https://www.kaggle.com/datasets/asaniczka/1-3m-linkedin-jobs-and-skills-2024)

### Çalıştırma

```bash
python yapayzeka.py
```

Çalıştırdıktan sonra CV bilgilerini Türkçe gir:

```
CV Metniniz: Python, SQL, veri analizi, 3 yıl deneyim
```

---

## Sonuçlar

Sistem aşağıdaki çıktıları üretiyor:

**1. Pozisyon Eşleştirme**
CV'deki anahtar kelimelerle dataset içinden en uygun iş ilanı bulunuyor.

**2. Mülakat Soruları**
CV'deki becerilere özel 5 Türkçe soru üretiliyor (3 teknik + 2 davranışsal).

**3. Cevap Değerlendirme**
Her cevap 4 kritere göre puanlanıyor:
- Cevap uzunluğu (yeterli mi?)
- Somut örnek var mı?
- İlgili beceriden bahsedilmiş mi?
- Sonuç odaklı mı?

**4. Genel Sonuç**
Toplam puan ve başarı yüzdesi gösteriliyor:
- 🟢 %75+ → Güçlü performans
- 🟡 %50-74 → Orta düzey
- 🔴 %50 altı → Geliştirilmesi gerekiyor

**5. CV Eksik Analizi**
İş ilanı metniyle karşılaştırılarak CV'de eksik olan teknik kavramlar listeleniyor.

---

## Metrikler

| Metrik | Açıklama |
|--------|----------|
| Cosine Similarity | CV ile ilan arasındaki kelime benzerliği |
| Kural tabanlı skor | Cevap kalitesi (0-7 puan/soru) |
| Başarı oranı | Toplam puan / maksimum puan × 100 |

---

## Sınırlılıklar ve Geliştirme Önerileri

**Mevcut sınırlılıklar:**
- Dataset İngilizce ilanlardan oluştuğu için CV Türkçe girilse de eşleştirme çeviri tablosuna dayanıyor
- Cevap değerlendirmesi kural tabanlı, gerçek anlamsal anlayış yok
- Dataset çok büyük olduğu için ilk 100.000 satır kullanılıyor

**Geliştirme önerileri:**
- BERT veya sentence-transformers ile daha güçlü semantik eşleştirme
- Türkçe iş ilanı dataseti ile çalışmak
- Gemini/GPT API entegrasyonu ile akıllı cevap değerlendirmesi
- Web arayüzü (Gradio veya Streamlit)
