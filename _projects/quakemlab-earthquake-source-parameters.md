---
layout: project
lang: tr
title: "Makine Öğrenmesi Tabanlı Deprem Odak Parametrelerinin Belirlenmesine Yönelik Bir Sistemin Geliştirilmesi (QuakeMLab)"
description: Sismik faz belirleme, deprem konumu ve büyüklük kestirimi ile gerçek zamanlı sonuç yayımlamayı birleştiren QuakeMLab sistemi.
project_id: quakemlab-earthquake-source-parameters
project_status: completed
status_label: Tamamlandı
program: TÜBİTAK 1001-UDAP Ulusal Deprem Araştırmaları Programı Ortak Çağrısı
project_number: 124E294
role: Araştırmacı
thumbnail: /assets/img/news/udap-quakemlab.webp
permalink: /projects/quakemlab-earthquake-source-parameters/
---

QuakeMLab; sismik faz belirleme, deprem okumalarını ilişkilendirme, odak parametrelerini hesaplama ve sonuçları gerçek zamanlı yayımlama adımlarını bir araya getiren bir sistemdir. Projede araştırmacı olarak görev aldım.

### Proje Künyesi

| | |
|---|---|
| **Program** | TÜBİTAK 1001-UDAP Ulusal Deprem Araştırmaları Programı Ortak Çağrısı |
| **Proje No** | 124E294 |
| **Yürütücü** | Doç. Dr. Timur Tezel |
| **Araştırmacılar** | Prof. Dr. Murat Utkucu, Doç. Dr. Caner Erden, Dr. Öğr. Üyesi Muhammed Yusuf Küçükkara, Kenan Yanık |

### Proje Hakkında

Projede sismik fazların (P ve S) derin öğrenmeyle otomatik belirlenmesine, okumaların ilişkilendirilmesine, deprem konumu ve büyüklüğünün hesaplanmasına ve sonuçların gerçek zamanlı yayımlanmasına dayanan bütünleşik bir sistem (QuakeMLab) geliştirildi.

- **Faz okuma:** SeisBench kütüphanesindeki PhaseNet
- **İlişkilendirme:** PyOcto
- **Konum:** Bölgesel hız modelleriyle HYPOINVERSE
- **Büyüklük:** Wood–Anderson benzetimiyle yerel büyüklük; büyük olaylarda spektral yöntemle moment büyüklüğü

Sekiz model ailesine ait 67 hazır ağırlık; geleneksel STA/LTA + AR-AIC yöntemi ve AFAD analist okumalarıyla karşılaştırıldı. P fazında yöntemler benzer performans gösterirken (F1 0,51–0,60), S fazında derin öğrenme açıkça üstün bulundu.

### Öne Çıkan Sonuçlar

- Marmara Bölgesi'nde 2015–2025 döneminde M≥3 olan 385 depremde QuakeMLab episantrları AFAD'dan ortanca 2,1 km, KOERI'den 1,7 km, ISC'den 1,6 km uzakta bulundu. Bu değerler kurumlar arasındaki farkla (1,3–2,0 km) aynı düzeyde.
- Türkiye'de M≥5 olan 188 depremde AFAD ile ortanca fark 4,0 km oldu.
- Sistem Güney Ege'de 144,5 gün (9 istasyon) ve Marmara'da 81,3 gün (8 istasyon) boyunca 7/24 canlı işletildi ve **680 deprem** kataloglandı.
- Canlı olayların %71,8'i bağımsız kataloglarla eşleşti; Marmara'da ortanca konum farkı 4,0 km, oluştan bildirime ortanca süre **49 saniye** oldu.

Sonuçlar, yöntemin yoğun istasyon kapsamında kurum düzeyinde katalog üretebildiğini; canlı sistemde doğruluğu sınırlayan ana etkenin gerçek zamanlı erişilebilen istasyon sayısı ve ağ geometrisi olduğunu gösteriyor.
