# Mülakat Hazırlık Sistemi
### Yapay Zeka Temelleri — Dönem Sonu Projesi

---

## Slayt 1 — Problem

**Neden bu projeyi yaptım?**

İş başvurularında mülakat aşaması çoğu kişi için en stresli süreçtir.

- Mülakata nasıl hazırlanacağını bilmemek
- CV'de hangi eksikliklerin olduğunu geç fark etmek
- Pratik yapacak bir ortam bulamamak

**Hedef:** CV'ye göre kişiselleştirilmiş mülakat soruları üretmek ve cevapları değerlendirmek.

---

## Slayt 2 — Veri Seti

**1.3M LinkedIn Jobs & Skills (2024)**

- Kaynak: Kaggle (asaniczka)
- İçerik: 1.3 milyon LinkedIn iş ilanı
- Boyut: ~2-3 GB
- Kullanılan sütunlar: `job_link`, `job_summary`
- Kodda ilk 100.000 satır kullanıldı (performans için)

> Dataset daha önce iş piyasası analizi, NLP ve skill extraction projelerinde kullanılmış popüler bir kaynaktır.

---

## Slayt 3 — Yöntem

**NLP Tabanlı 4 Adımlı Sistem:**

1. **CV Girişi** → Kullanıcı CV özetini Türkçe girer
2. **Pozisyon Eşleştirme** → TF-IDF mantığıyla anahtar kelime çıkarımı + dataset taraması
3. **Soru Üretimi** → CV becerilerine özel Türkçe mülakat soruları
4. **Cevap Değerlendirme** → Kural tabanlı puanlama sistemi

**Teknik detaylar:**
- `pandas` ile büyük veri işleme
- `re` (regex) ile metin temizleme ve kelime çıkarımı
- Türkçe → İngilizce çeviri tablosu ile cross-language eşleştirme

---

## Slayt 4 — Sonuçlar

**Sistem çıktıları:**

| Çıktı | Açıklama |
|-------|----------|
| Pozisyon | CV'ye en uygun iş ilanı |
| 5 Mülakat Sorusu | 3 teknik + 2 davranışsal, Türkçe |
| Cevap Puanı | Her soru için 0-7 puan |
| Başarı Oranı | Genel yüzde skoru |
| Eksik Kavramlar | CV'de bulunmayan teknik terimler |

**Örnek test:**
- Giriş: `Python, SQL, veri analizi, 3 yıl deneyim`
- Eşleşen pozisyon: `Senior Data Engineer`
- Başarı oranı: Cevaplara göre %57-85 arası

---

## Slayt 5 — Çıkarımlar ve Geliştirme

**Projenin güçlü yanları:**
- API'ye bağımlı değil, tamamen offline çalışıyor
- Gerçek iş ilanları üzerinden kişiselleştirilmiş sorular
- Anlık geri bildirim

**Sınırlılıklar:**
- Dataset İngilizce, Türkçe meslekler için eşleştirme çeviri tablosuna dayanıyor
- Cevap değerlendirmesi kural tabanlı, derin anlayış yok

**Geliştirme önerileri:**
- BERT / sentence-transformers ile semantik eşleştirme
- Türkçe iş ilanı dataseti kullanmak
- Gradio ile web arayüzü
- LLM entegrasyonu ile gerçek anlamsal cevap değerlendirmesi
