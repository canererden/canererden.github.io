# Google Scholar indeksleme notları

## Scholar neyi indeksler, neyi indekslemez

Scholar'ın webmaster kurallarına göre uygun içerik: *dergi makaleleri, konferans
bildirileri, teknik raporlar veya taslakları, tezler, ön/son baskılar ve özetler.*
Kitaplar için Google Book Search'e yönlendiriliyor. Dolayısıyla:

| İçerik | Scholar'da çıkar mı | Yol |
|---|---|---|
| Kitap tanıtım sayfası (`/buyuk-dil-modellerinin-insasi/` vb.) | **Hayır** | Google Books + Scholar profiline elle ekleme |
| CRC / Springer kitapları ve bölümleri | Evet, zaten | Yayıncının DOI'leri üzerinden |
| Açık erişimli web kitabı (`/veri-analizi-python/`) | Evet, koşullu | Tam metin PDF + citation etiketleri |
| Ders notu (PDF, teknik rapor niteliğinde) | Evet, koşullu | Aşağıya bakın |
| Ders tanıtım sayfası | Hayır | — |

PDF koşulları: metin aranabilir olmalı (taranmış görüntü değil), 5 MB'ı geçmemeli,
ilk sayfada başlık ve yazar adı açıkça yer almalı, sonda kaynakça bulunmalı.
Sayfa, anasayfadan en fazla on basit HTML bağlantısıyla erişilebilir olmalı ve
`robots.txt` engellememelidir. İkisi de bu sitede sağlanıyor.

## Yayın kayıtlarının ayrı sayfaları

Jekyll-Scholar, `_bibliography/papers.bib` içindeki her kayıt için
`/bibliography/<citation-key>/` adresinde ayrı bir yayın sayfası üretir.
`_layouts/bibtex.html` bu sayfada başlığı, tüm yazarları, yayının künyesini,
varsa özeti ve tam metin/yayıncı bağlantılarını görünür olarak sunar.
`_includes/scholar_entry_metadata.html` Highwire Press, Dublin Core ve
schema.org metadata'sını aynı kayıttan üretir.

Bir kayıt yalnızca başlık, yıl ve en az bir yazarı varsa; ayrıca özeti veya
Scholar için onaylanmış PDF'si mevcutsa indekslenebilir. Scholar PDF'si
`scholar_pdf` alanıyla belirtilmeli, yerel dosya `assets/pdf/` altında
bulunmalı ve 5 MB'ı aşmamalıdır. Sadece dosya adı yazılır; derleme sırasında
PDF yayın sayfasının kendi dizinine de kopyalanır ve `citation_pdf_url` bu
kopyayı gösterir. Yayındaki eski `pdf` alanı kullanıcıya
indirme bağlantısı verir; tek başına Scholar PDF'si olarak beyan edilmez.
Bu alanlardan biri eksikse sayfa `noindex, follow` alır. Eksik yayın bilgisini
veya özeti tahmin ederek tamamlamayın; yayıncı/yazar kaynağından doğrulayın.
`noindex` alan yayın detayları sitemap'e eklenmez; tam metadata ve özet veya
Scholar PDF'si olan kayıtlar sitemap'te yer alır. `noindex` alan etiket,
kategori ve yönlendirme sayfaları da sitemap'e eklenmez.
Kayıt anahtarları benzersiz ve URL için güvenli olmalıdır;
`scripts/sync_orcid.py` yeni ORCID kayıtlarında çakışmaları önler;
`bib-checker.yml` yinelenen anahtarları ve DOI kayıtlarını CI'da reddeder.

## Diğer sayfalar için hazır metadata altyapısı

`_includes/metadata.html`, `citation_title` tanımlı sayfalar için de Highwire
Press, Dublin Core ve schema.org etiketleri üretir. Tanınan front matter alanları:

```yaml
citation_title:        "Başlık"
citation_authors:                      # liste
  - Caner Erden
citation_publication_date: 2026        # yıl veya yyyy/aa
citation_type:         Report          # Book | Report | Thesis | Article
citation_language:     tr
citation_keywords:     "a; b; c"
citation_pdf_url:      /sayfa/dosya.pdf        # sayfanın alt dizinindeki tam metin
scholar_pdf_file:      dosya.pdf               # kaynak: assets/pdf/dosya.pdf
citation_abstract:     "Bir paragraf özet."
citation_abstract_html_url: /sayfa/

# türe göre
citation_isbn:, citation_publisher:                       # kitap
citation_technical_report_institution:, citation_technical_report_number:
citation_dissertation_institution:                        # tez
citation_journal_title:, citation_issn:, citation_volume:, citation_issue:,
citation_firstpage:, citation_lastpage:                   # makale
citation_doi:
```

`scholar_pdf_file` kullanıldığında derleme, kaynak PDF'yi sayfanın kendi
dizinine kopyalar. `citation_pdf_url` aynı kopyayı göstermelidir; CI dosyanın
varlığını, boyutunu, dizinini ve sayfadaki bağlantısını denetler. Yalnızca
yayınlama hakkınız olan, metni aranabilir tam metinleri kullanın.
`citation_pdf_url` verildiğinde künyeli bir indirme kartı da görünür.

Ders notu için hazır şablon: `_teaching/TEMPLATE.md`.

## Açık web kitabı

Kitap ayrı bir depoda: `github.com/canererden/veri-analizi-python` (dal: `master`),
Jupyter Book ile üretiliyor ve `canererden.com/veri-analizi-python/` altında
yayınlanıyor.

Bu depodaki `/kitaplar/veri-analizi-python/` sayfası künye ve özeti sunar.
Kaynak PDF `assets/pdf/veri-analizi-python.pdf` dosyasıdır; derleme onu
kitap sayfasının altına da yerleştirir. İnternet kitabının kendisi ayrı depoda
kalmaya devam eder. Google Scholar'ın bir kitabı kabul edeceği veya belirli bir
sürede indeksleyeceği garanti değildir.

## Yayın sonrası kontrol

Google Search Console'da alan adını doğrulayın, `sitemap.xml` gönderin ve
URL Denetimi ile önemli sayfaları kontrol edin. Scholar ayrı bir hizmettir;
Search Console'a sitemap göndermek Scholar'da indekslenmeyi garanti etmez.
Scholar, yalnızca kısa tanıtım metinleri yerine erişilebilir tam metin veya
yazarın yazdığı eksiksiz özeti ister. Mevcut kısa özetleri yayın kayıtlarıyla
tek tek karşılaştırın; eksik özetleri yalnızca güvenilir bir kaynaktan ve
kullanım hakkını gözeterek tamamlayın. Tarama ve indekslenme kararları
Google'a aittir.

## Kitaplar için gerçek yol

1. **Scholar profiline elle ekleme** — profilde "Add" → "Add article manually" →
   tür olarak *Book*. Anında görünür, en hızlı yol.
2. **Google Books** — Türkçe yayıncı kitapları için (Seçkin, Kodlab) yayıncı
   Google Books'a gönderebilir; *Python ile Veri Madenciliği* zaten Google Books'ta
   (`books.google.com/books?id=wx9MEAAAQBAJ`).
3. **CRC ve Springer kitapları** DOI'leri üzerinden zaten indeksli.

## Kaynak

Google Scholar, Inclusion Guidelines for Webmasters:
https://scholar.google.com/intl/en/scholar/inclusion.html
