---
layout: post
lang: tr
title: "ADEP Projemiz Kabul Edildi: Transformer Tabanlı Açıklanabilir Kuraklık Erken Uyarı Çerçevesi"
description: Sakarya ili için Transformer mimarileri ve açıklanabilir yapay zekâ ile çok adımlı kuraklık tahmini yapacak projemiz, Araştırma Üniversitesi Destek Programı (ADEP 2026 2. Dönem) kapsamında desteklenmeye hak kazandı.
date: 2026-10-20 10:00:00 +0300
author: Caner Erden
categories:
- Haberler
tags:
- proje
- ADEP
- kuraklık tahmini
- Transformer
- açıklanabilir yapay zekâ
thumbnail: /assets/img/news/adep-kuraklik.webp
permalink: /haberler/adep-kuraklik-erken-uyari-projesi/
---

![ADEP 2026 – Transformer ile açıklanabilir kuraklık erken uyarı çerçevesi](/assets/img/news/adep-kuraklik.webp){: .img-fluid .rounded .mb-4}

**Sakarya İli İçin Kuraklık Tahmininde Transformer Mimarisi Kullanılarak Açıklanabilir Yapay Zekâ Tabanlı Bir Erken Uyarı Çerçevesi** başlıklı projemiz, Araştırma Üniversitesi Destek Programı (ADEP 2026 2. Dönem) kapsamında desteklenmeye hak kazandı. Projede araştırmacı olarak görev alıyorum.

### Proje Künyesi

| | |
|---|---|
| **Program** | Araştırma Üniversitesi Destek Programı (ADEP 2026 2. Dönem) |
| **Yürütücü** | Beytullah Eren |
| **Araştırmacılar** | Doç. Dr. Caner Erden, Dr. Öğr. Üyesi Emin Güney, Dr. Muhammad Yaqub |
| **Başlangıç** | 15 Kasım 2026 |
| **Süre** | 18 ay |
| **Bütçe** | 988.000 ₺ |

### Proje Hakkında

Kuraklık, çoğu zaman öngörülemez başlangıcı ve geniş yayılım alanı nedeniyle tarımsal üretim, su kaynakları yönetimi ve ekosistem dengesi üzerinde en yıkıcı etkiye sahip iklim afetlerinden biridir. İklim değişikliğinin Akdeniz ve Karadeniz geçiş kuşağındaki etkileri, Sakarya ili gibi yoğun tarımsal üretim yapan ve hızlı kentleşen havzalar için güvenilir kuraklık tahmininin önemini artırmaktadır.

Proje, Standartlaştırılmış Yağış İndeksi (SPI) temelinde Sakarya ili için çok adımlı (t+6, t+12, t+24 ay) meteorolojik kuraklık tahmini gerçekleştirmeyi amaçlamaktadır. Çalışmada NASA POWER veri tabanından elde edilecek 1983–2026 dönemine ait günlük yağış, sıcaklık, bağıl nem, rüzgâr hızı ve yüzey basıncı verileri kullanılacak; bu veriler aylık ölçeğe indirgenerek SPI-6, SPI-8 ve SPI-12 zaman ölçeklerinde kuraklık serileri üretilecektir.

Projenin özgün katkısı, uzun süreli zaman serisi tahmininde öne çıkan Transformer tabanlı mimarilerin (Temporal Fusion Transformer, Informer, Autoformer) kuraklık tahmini bağlamında sistematik biçimde değerlendirilmesi ve yinelemeli derin öğrenme modelleri (RNN, LSTM, GRU) ile hibrit modellere (CNN-LSTM, LSTM-GRU) karşı kıyaslanmasıdır. Modeller farklı geriye bakış pencereleri (12, 18, 24 ay), çoklu tahmin ufukları ve farklı girdi kombinasyonları altında MAE, RMSE, R² ve Nash–Sutcliffe Verimliliği (NSE) ile değerlendirilecektir.

SHAP analizi ve dikkat (attention) ağırlıklarının yorumlanmasıyla açıklanabilir yapay zekâ yaklaşımı benimsenecek, kuraklığı yönlendiren meteorolojik etkenler belirlenecektir. Bulgular, tarımsal planlama ve su yönetimi için bir karar destek sistemine ve erken uyarı çerçevesine dönüştürülecektir. Proje, en az iki yüksek etkili (Q1) uluslararası yayın üretmeyi hedeflemektedir.

İlgili proje: [ADEP kuraklık erken uyarı projesi]({{ '/projects/#project-adep-drought-early-warning' | relative_url }}).
