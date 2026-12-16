---
layout: project
lang: tr
title: "Nitel Araştırmalarda Örneklem Büyüklüğü Belirleme Sorunsalı: Makine Öğrenmesi Tabanlı Bir Model Tasarımı"
description: Nitel araştırmalarda örneklem büyüklüğü belirleme sürecini makine öğrenmesiyle destekleyen ve araştırmacıların kullanımına yönelik bir web uygulaması sunan TÜBİTAK 3005 projesi.
project_id: qualitative-sample-size
project_status: completed
status_label: Tamamlandı
program: TÜBİTAK 3005 Sosyal ve Beşeri Bilimlerde Yenilikçi Çözümler Araştırma Projeleri
project_number: 124K233
role: Araştırmacı
period: 25.10.2024 – 25.07.2026
thumbnail: /assets/img/news/3005-nitel-orneklem.webp
permalink: /projects/qualitative-sample-size/
---

Bu proje, nitel araştırmalarda örneklem büyüklüğü belirleme sürecini makine öğrenmesiyle destekleyen bir karar aracı geliştirdi. Projede araştırmacı olarak görev aldım.

### Proje Künyesi

| | |
|---|---|
| **Program** | TÜBİTAK 3005 Sosyal ve Beşeri Bilimlerde Yenilikçi Çözümler Araştırma Projeleri |
| **Proje No** | 124K233 |
| **Yürütücü** | Hasan Tutar |
| **Araştırmacılar** | Doç. Dr. Caner Erden, Ümit Şentürk |
| **Süre** | 25.10.2024 – 25.07.2026 |

### Proje Hakkında

Proje, nitel araştırma metodolojisinde örneklem büyüklüğü belirleme sürecini yapay zekâ teknolojileriyle desteklemeyi amaçladı. Beş nitel araştırma deseni (fenomenoloji, etnografik araştırma, gömülü kuram, anlatı araştırması ve örnek olay) için 721 veri noktasından oluşan kapsamlı bir veri seti analiz edildi.

Geleneksel makine öğrenmesi modelleri (Decision Tree, Random Forest, Gradient Boosting, Extra Trees, Neural Network), topluluk yöntemleri (Stacking Regression, Mixture of Experts) ve derin öğrenme yaklaşımlarıyla tahmin modelleri geliştirildi. En yüksek performansı **Decision Tree** modeli gösterdi (R² = 0,7329; RMSE = 16,42; MAE = 4,56). Neural Network (R² = 0,7259) ve Random Forest (R² = 0,7257) benzer sonuçlar verirken, Stacking Regression (R² = 0,7130) temel modellerin gerisinde kaldı; topluluk yöntemlerinin her zaman daha iyi sonuç vermediği görüldü.

Geliştirilen model, Flask ile hazırlanan kullanıcı dostu bir **web uygulamasına** entegre edildi. Testlerde fenomenoloji deseni için 13, örnek olay deseni için 33 ve etnografik araştırma deseni için yaklaşık 33 katılımcılık örneklem büyüklüğü tahmin edildi. Sistem, nitel araştırmacılar için kullanışlı bir karar destek aracı sunuyor; daha büyük veri setleri ve gelişmiş meta-model seçimleriyle performansın artırılması planlanıyor.
