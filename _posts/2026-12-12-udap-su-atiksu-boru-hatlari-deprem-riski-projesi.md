---
layout: post
lang: tr
title: "TÜBİTAK 1001-UDAP Projemiz Desteklenmeye Hak Kazandı: Kentsel Su ve Atıksu Boru Hatlarının Deprem Riski"
description: Sakarya ili içme suyu ve atıksu şebekelerinin deprem riskini güncel sismik tehlike modeli, gerçek deprem hasarları ve açıklanabilir makine öğrenmesiyle değerlendirecek 226M811 numaralı projemiz TÜBİTAK 1001-UDAP kapsamında desteklenecek.
date: 2026-12-12 10:00:00 +0300
author: Caner Erden
categories:
- Haberler
tags:
- proje
- TÜBİTAK 1001
- UDAP
- deprem riski
- açıklanabilir makine öğrenmesi
thumbnail: /assets/img/news/udap-boru-hatlari.webp
permalink: /haberler/udap-su-atiksu-boru-hatlari-deprem-riski/
---

![TÜBİTAK 1001-UDAP – Su ve atıksu boru hatlarında deprem riski](/assets/img/news/udap-boru-hatlari.webp){: .img-fluid .rounded .mb-4}

**Güncel Sismik Tehlike Modeli, Gerçek Deprem Hasarları ve Açıklanabilir Makine Öğrenmesi ile Kentsel Su ve Atıksu Boru Hatlarının Risk Değerlendirmesi: Sakarya İli Uygulaması** başlıklı projemiz, 1001-UDAP Ulusal Deprem Araştırmaları Programı Ortak Çağrısı kapsamında desteklenmeye hak kazandı. Sonuçlar 12 Aralık 2026'da açıklandı. Projede araştırmacı olarak görev alıyorum.

### Proje Künyesi

| | |
|---|---|
| **Program** | TÜBİTAK 1001-UDAP Ulusal Deprem Araştırmaları Programı Ortak Çağrısı |
| **Proje No** | 226M811 |
| **Yürütücü** | Osman Kırtel |
| **Araştırmacılar** | Elif Toplu, Rüstem Keleş, Doç. Dr. Caner Erden |
| **Süre** | 24 ay |

### Proje Hakkında

Kentsel içme suyu ve atıksu boru hatları; deprem sonrasında acil müdahale, yangınla mücadele, hijyen, sağlık ve temel kentsel hizmetlerin sürekliliği açısından kritik yaşam hatlarıdır. Mevcut boru hasar modelleri sismik performansı çoğunlukla tek değişkenli ampirik kırılganlık ilişkileriyle değerlendirmekte; boru malzemesi, çapı, yaşı ve yerel zemin koşullarından kaynaklanan çok değişkenli hasar davranışını yeterince temsil edememektedir.

Proje, Sakarya ili şebekelerinin deprem riskini güncel sismik tehlike modelleri, yerel zemin koşulları, çok kaynaklı gerçek hasar/onarım gözlemleri ve açıklanabilir makine öğrenmesi (ML/XAI) yöntemleriyle bütünleşik bir çerçevede ele almaktadır. Temel özgün değeri, en büyük yer hızı (PGV), yerel zemin özellikleri ve boru hatlarının fiziksel niteliklerini birlikte değerlendiren çok değişkenli modellerin sentetik etiketler yerine **gerçek deprem hasar ve onarım gözlemleriyle** geliştirilmesidir.

Bu kapsamda 6 Şubat 2023 Kahramanmaraş depremleri sonrasında Malatya altyapı şebekelerinde sayısallaştırılan boru hasarları, American Lifelines Alliance (ALA) veri tabanı ve literatürdeki diğer gerçek hasar verileriyle ortak bir veri sözlüğünde standardize edilecektir. Sismik tehlike bileşeninde güncel tehlike modeli girdileri OpenQuake ortamında Sakarya'ya ait sürekli Vs30 dağılımıyla bütünleştirilecek ve PGV esas alınacaktır.

Rassal orman ve XGBoost gibi topluluk öğrenmesi algoritmaları, olay, kurum ve mekânsal blok sızıntısını önleyen iç içe grup çapraz doğrulamayla geliştirilecek; SHAP analizleriyle modellerin mühendislik tutarlılığı incelenecektir.

### İş Paketleri

1. Sismik tehlike ve Vs30 modelinin bütünleştirilmesi
2. Çok kaynaklı hasar verilerinin standardizasyonu ve altyapı envanterinin CBS ortamına aktarılması
3. Klasik kırılganlık ve risk analizleri
4. ML/XAI modellerinin geliştirilmesi ve doğrulanması
5. Web-CBS karar destek sisteminin oluşturulması

Geliştirilecek Web-CBS platformunda sismik tehlike, zemin özellikleri, boru envanteri, kırılganlık sonuçları ve makine öğrenmesi tabanlı risk tahminleri görselleştirilebilecek ve sorgulanabilecektir.

İlgili proje: [TÜBİTAK 1001-UDAP su ve atıksu boru hatları (Proje No: 226M811)]({{ '/projects/#project-tubitak-1001-udap-water-pipeline' | relative_url }}).
