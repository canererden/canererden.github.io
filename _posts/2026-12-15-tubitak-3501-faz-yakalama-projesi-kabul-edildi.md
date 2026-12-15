---
layout: post
lang: tr
title: "TÜBİTAK 3501 Projem Kabul Edildi: Türkiye Sismik Ağına Özgü Transformer Tabanlı Faz Yakalama Modeli"
description: Yürütücülüğünü üstlendiğim 226E279 numaralı TÜBİTAK 3501 Kariyer Geliştirme Programı projem, bilimsel değerlendirme sonucunda desteklenmeye hak kazandı.
date: 2026-12-15 10:00:00 +0300
author: Caner Erden
categories:
- Haberler
tags:
- proje
- TÜBİTAK 3501
- sismoloji
- faz yakalama
- Transformer
- derin öğrenme
thumbnail: /assets/img/news/3501-faz-yakalama.webp
permalink: /haberler/tubitak-3501-faz-yakalama-projesi/
---

![TÜBİTAK 3501 – Türkiye sismik ağına özgü Transformer tabanlı faz yakalama](/assets/img/news/3501-faz-yakalama.webp){: .img-fluid .rounded .mb-4}

Yürütücülüğünü üstlendiğim **Türkiye Sismik Ağına Özgü Transformer Tabanlı Alan-Genellenebilir Faz Yakalama Modelinin Geliştirilmesi** başlıklı projem, TÜBİTAK 3501 Kariyer Geliştirme Programı kapsamında **desteklenmeye hak kazandı**. Konunun uzmanı danışmanların değerlendirmeleri sonucunda alınan destek kararı 15 Aralık 2026'da bildirildi. Proje sözleşme süreci devam ediyor.

### Proje Künyesi

| | |
|---|---|
| **Program** | TÜBİTAK 3501 Kariyer Geliştirme Programı |
| **Proje No** | 226E279 |
| **Destek Grubu** | Elektrik, Elektronik ve Enformatik Araştırma Destek Grubu (EEEAG) |
| **Yürütücü** | Doç. Dr. Caner Erden |
| **Karar Tarihi** | 15 Aralık 2026 |

### Proje Hakkında

Faz yakalama, sismolojide en önemli ve en çok emek gerektiren işlemlerden biridir. Sismik kayıtlardaki P ve S fazlarının güvenilir biçimde belirlenmesi; deprem köken zamanı, hiposantr ve büyüklük hesaplarının temel girdisidir. Bu işlem günümüzde birçok ülkede otomatik olarak yapılıp uzman denetiminden geçirilmektedir. Ancak hazır derin öğrenme modellerinin başarımı, farklı ağ, sensör, tektonik bölge ve gürültü koşullarına aktarıldıklarında belirgin biçimde değişmektedir.

Araştırmacı olarak yer aldığım [124E294 numaralı TÜBİTAK 1001-UDAP projesi]({{ '/haberler/udap-quakemlab-deprem-odak-parametreleri/' | relative_url }}) kapsamında yayımlanan çalışmamız (Tezel vd., 2026) bu sorunu nicel olarak ortaya koydu. Marmara Bölgesi sismik ağında 2015–2025 arasında kaydedilen 389 depreme ait yaklaşık 1,7 milyon faz seçimi üzerinde yedi model ve çok sayıda ön-eğitim kontrol noktası, bölgesel yeniden eğitim olmaksızın karşılaştırıldı:

- P seçimlerinin güveni 0,85–1,00 aralığında yoğunlaşırken S seçimlerinin büyük bölümü 0,60'ın altında kaldı.
- P-fazı MAE değerleri çoğu kontrol noktasında 2 saniyenin altındayken, bazı yapılandırmalarda S-fazı MAE değeri 4–6 saniyeyi aştı.
- Operasyonel başarımın yalnızca mimariye değil, seçilen ön-eğitim kontrol noktasına da bağlı olduğu; kapsama ile güvenilirlik arasında bir ödünleşim bulunduğu ve S-fazı tespitinin istasyon koşullarından belirgin biçimde etkilendiği görüldü.

Aynı proje kapsamında ulusal ölçeğe genişletilen ve 209 adet M≥5 olaya ait 881.206 tahmini içeren ikinci çalışma hazırlanmaktadır. Bu projenin amacı, Türkiye sismik ağlarındaki **ağ, bölge, sensör ve gürültü kaynaklı dağılım değişimini** hedef alan yeni bir model geliştirmektir.

### Yöntem

- **Model omurgası:** Çok ölçekli 1B-CNN ve doğrusal dikkat mekanizmalı Transformer omurgasından P- ve S-uzman temsilleri türetilecek.
- **Alan ayrıştırma:** Bu temsiller ağ, sismotektonik bölge ve sensör ailesi için ayrı gradyan-terslemeli ayrıştırıcılara verilecek. P/S görev bilgisiyle koşullandırılan ayrıştırma, iki fazın farklı morfolojilerini korurken alana özgü kısayol (shortcut) özellikleri bastıracak.
- **Sinyal-gürültü oranı:** SNR, fazın tespit edilebilirliğiyle nedensel olarak ilişkili olduğundan bastırılacak bir alan ekseni olarak değil; katmanlı raporlama değişkeni ve ayrı bir ablation kolu olarak ele alınacak.
- **En-kötü-alan riski:** Az temsil edilen alanların ortalama başarı içinde gizlenmemesi için ortalama riskin yanında en-kötü-alan riski de optimize edilecek.
- **Çıktı:** Her faz için varlık olasılığı ile faz mevcutken koşullu varış-zamanı dağılımı ayrı üretilecek.

### Veri

- Birincil ulusal kaynak olan AFAD Olay Kataloğu (proje hazırlığında yaklaşık 575.450 kayıtlık aday havuz), 2000–2026 tarih aralığı ve önceden tanımlı Türkiye/tektonik yakın-çevre poligonuyla yeniden üretilecek; çalışma evrenine giren olaylar ve erişilebilir tüm dalga formları bir olay-iz manifestine alınacak.
- Önceki projedeki 209 adet M≥5 olaylık set yalnızca başlangıç veri seti olarak kullanılacak.
- STEAD ve INSTANCE yalnızca global ön eğitimde; Türkiye verileri ise kaynak-alan eğitimi, doğrulama ve bağımsız hedef-alan testinde kullanılacak.

### Özgün Katkılar

Projenin katkısı, başarısı kanıtlanmış bir mimariyi Türkiye verisine uyarlamak değil, şu beş bileşendir:

1. Ağ, tektonik bölge ve sensör kaymalarının tek bir seyrek çapraz sınıfa indirgenmeden ayrı eksenler olarak modellenmesi ve SNR'ın katmanlı raporlama değişkeni olarak ele alınması
2. Alan ayrıştırmanın P/S görev bilgisiyle koşullandırılarak faza ait ayırt edici bilginin korunması
3. Ortalama riskin yanında en-kötü-alan riskinin de optimize edilmesi
4. P ve S için farklı güçlü uzmanlıkların tek ve kalibre edilmiş bir P/S çıktı arayüzünde birleştirilmesi
5. Ulusal kapsamı coğrafi manifestle sabitlenmiş, sürümlü ve yeniden kullanılabilir bir benchmark protokolünün üretilmesi

Her bileşenin katkısı ayrı ablation deneyleriyle ölçülecek; negatif sonuçlar da bilimsel bulgu olarak raporlanacaktır.

### Beklenen Etki

Proje, Türkiye'de deprem kataloglama süreçlerinde uzman iş yükünün azaltılmasına ve karşılaştırılabilir bir ulusal değerlendirme altyapısının oluşturulmasına katkı sunacaktır. Doğrudan bir erken uyarı sistemi veya kurumsal entegrasyon vaat etmemekte; bağımsız testlerde doğrulanmış, kaynak tüketimi ve karar gecikmesi ölçülmüş bir araştırma bileşeni ile açık bir benchmark protokolü üretmektedir. Bilgisayar mühendisliği ile jeofiziği birleştiren proje, sürdürülebilir bir araştırma hattının da temelini oluşturacaktır.

İlgili proje: [TÜBİTAK 3501 faz yakalama (Proje No: 226E279)]({{ '/projects/#project-tubitak-3501-phase-picking' | relative_url }}).
