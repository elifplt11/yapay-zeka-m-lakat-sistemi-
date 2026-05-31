# Proje Günlüğü — Mülakat Hazırlık Sistemi

---

## 17.05.2026

Projeye başladım. Hocayla görüşüp konu onayı aldım. Mülakat stresini azaltmaya yönelik bir sistem yapmak istiyordum, bunu NLP projesi olarak yapabileceğimi fark ettim. Kaggle'da uygun bir veri seti aradım. 1.3M LinkedIn iş ilanı içeren bir dataset buldum ama önce küçük bir veriyle deneme yapmak istedim.

**Kullanılan kaynak:** Claude'a proje fikri için danıştım, Kaggle'da "linkedin job postings" araması yaptım.

**Karşılaştığım sorun:** İlk baktığım birkaç dataset ya çok küçüktü ya da linki çalışmıyordu. Sonunda asaniczka'nın 1.3M ilanını içeren dataseti uygun gördüm.

**Sonraki adım:** Veriyi indirip incelemek, sütun yapısını anlamak.

---

## 19.05.2026

Veri setini Kaggle'dan indirdim. `job_summary.csv` dosyasını açıp ilk incelemeyi yaptım. Sadece iki sütun var: `job_link` ve `job_summary`. Pozisyon ismi yok, linkten çıkarmak gerekiyor. pandas ile sütunları yazdırdım.

**Kullanılan kaynak:** Claude'a sütun yapısını nasıl inceleyeceğimi sordum (`df.columns`, `df.head()`).

**Karşılaştığım sorun:** Dataset 2-3 GB olduğu için tamamını yüklemek bilgisayarı yavaşlattı. `nrows=100_000` parametresiyle sadece ilk 100.000 satırı yükleyerek çözdüm. Ayrıca `usecols` ile sadece gerekli sütunları alınca çok daha hızlı oldu.

**Sonraki adım:** CV girişi alıp iş ilanı eşleştirmesi yapmak.

---

## 22.05.2026

Temel eşleştirme sistemini yazdım. Kullanıcı CV metnini giriyor, sistem CV'deki kelimeleri çıkarıp dataset içinde arıyor. Türkçe kelimeler için çeviri tablosu ekledim çünkü dataset İngilizce. "yazılım → software", "veri → data" gibi çeviriler yaptım.

**Kullanılan kaynak:** Claude ile regex kullanımını konuştum, `re.findall` ile kelime çıkarma mantığını öğrendim.

**Karşılaştığım sorun:** İlk denemede pozisyon adı olarak URL çıkıyordu çünkü dataset'te pozisyon sütunu yok, sadece link var. `str.extract` ile linkten pozisyon adını regex ile çıkarmayı öğrendim. `r'jobs/view/([^/]+)-at-'` pattern'i kullandım.

**Sonraki adım:** Eşleşen ilana göre mülakat soruları üretmek.

---

## 26.05.2026

Mülakat soruları üretme sistemini tamamladım. CV'deki becerilere özel Türkçe sorular geliyor. Önce Gemini API kullanmayı denedim ama ücretsiz kota dolduğu için kural tabanlı bir sistem yazdım. Her beceri için farklı soru kalıpları oluşturdum, teknik ve davranışsal sorular karıştırdım.

**Kullanılan kaynak:** Claude ile soru kalıplarını oluştururken mülakat teknikleri hakkında konuştum. STAR metodu (Situation, Task, Action, Result) çerçevesinde sorular tasarladım.

**Karşılaştığım sorun:** Gemini API'nin ücretsiz kotası çok hızlı doldu, birden fazla hesap denesem de çözüm olmadı. Kural tabanlı sistem daha güvenilir oldu ve API'ye bağımlılığı ortadan kaldırdı.

**Sonraki adım:** Cevap değerlendirme modülü eklemek.

---

## 29.05.2026

Cevap değerlendirme sistemini ekledim. Kullanıcı soruya cevap veriyor, sistem 4 kritere göre puanlıyor: cevap uzunluğu, somut örnek varlığı, beceri kelimesi geçiyor mu, sonuç odaklı mı. Her soru 7 puan üzerinden değerlendiriliyor, en sonda genel başarı yüzdesi çıkıyor.

**Kullanılan kaynak:** Claude ile puanlama mantığını tartıştım. Stop word listeleri için Stack Overflow araştırması yaptım.

**Karşılaştığım sorun:** İlk başta eksik kavramlar listesinde "began, accessories, grove" gibi anlamsız kelimeler çıkıyordu. Çok daha kapsamlı bir stop word listesi oluşturarak bu kelimeleri filtreledim. Filtre listesi uzadıkça sonuçlar anlamlı hale geldi.

**Sonraki adım:** README ve günlük yazıp GitHub'a yüklemek.

---

## 31.05.2026

Projeyi tamamladım. README.md, gunluk.md ve requirements.txt dosyalarını hazırladım. GitHub repo'sunu oluşturup tüm dosyaları yükledim. Son test olarak birkaç farklı CV girişiyle sistemi denedim: veri analizi, pazarlama ve genel cerrahi. Sistem her birinde farklı pozisyon buluyor ve o alana uygun sorular üretiyor.

**Kullanılan kaynak:** Claude ile README içeriği ve proje dokümantasyonu üzerine çalıştım.

**Karşılaştığım sorun:** Dataset İngilizce olduğu için bazı Türkçe meslekler (doktor, aşçı gibi) için uygun ilan bulunamıyordu. Çeviri tablosunu genişleterek kısmen çözdüm ama bu sistemin en önemli sınırlılığı olarak kaldı.

**Sonraki adım:** Sunum hazırlamak ve savunmaya hazırlanmak.
