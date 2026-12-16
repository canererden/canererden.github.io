---
layout: project
lang: tr
title: "Türkiye Sismik Ağına Özgü Transformer Tabanlı Alan-Genellenebilir Faz Yakalama Modelinin Geliştirilmesi"
description: Türkiye sismik ağına özgü, farklı bölge ve istasyon koşullarına genellenebilen Transformer tabanlı bir faz yakalama modeli geliştirme projesi.
project_id: turkey-seismic-phase-picking
project_status: accepted
status_label: Desteklenmeye hak kazandı
program: TÜBİTAK 3501 Kariyer Geliştirme Programı
project_number: 226E279
role: Yürütücü
period: Sözleşme süreci devam ediyor
thumbnail: /assets/img/news/3501-faz-yakalama.webp
permalink: /projects/turkey-seismic-phase-picking/
---

Faz yakalama, sismolojide en önemli ve en çok emek gerektiren işlemlerden biridir. Sismik kayıtlardaki P ve S fazlarının güvenilir biçimde belirlenmesi; deprem köken zamanı, hiposantr ve büyüklük hesaplarının temel girdisidir. Hazır derin öğrenme modellerinin başarımı farklı ağ, sensör, tektonik bölge ve gürültü koşullarına aktarıldıklarında belirgin biçimde değişebilmektedir.

Araştırmacı olarak yer aldığım [124E294 numaralı TÜBİTAK 1001-UDAP projesi]({{ '/haberler/udap-quakemlab-deprem-odak-parametreleri/' | relative_url }}) kapsamında yayımlanan çalışmamız (Tezel vd., 2026), bu sorunu Marmara Bölgesi sismik ağında nicel olarak ortaya koydu. 2015–2025 arasında kaydedilen 389 depreme ait yaklaşık 1,7 milyon faz seçimi üzerinde yedi model ve çok sayıda ön-eğitim kontrol noktası, bölgesel yeniden eğitim olmaksızın karşılaştırıldı:

- P seçimlerinin güveni 0,85–1,00 aralığında yoğunlaşırken S seçimlerinin büyük bölümü 0,60'ın altında kaldı.
- P-fazı MAE değerleri çoğu kontrol noktasında 2 saniyenin altındayken, bazı yapılandırmalarda S-fazı MAE değeri 4–6 saniyeyi aştı.
- Operasyonel başarımın seçilen ön-eğitim kontrol noktasına da bağlı olduğu; kapsama ile güvenilirlik arasında ödünleşim bulunduğu ve S-fazı tespitinin istasyon koşullarından etkilendiği görüldü.

Proje, Türkiye sismik ağlarındaki **ağ, bölge, sensör ve gürültü kaynaklı dağılım değişimini** hedef alan, farklı bölge ve istasyon koşullarına genellenebilen Transformer tabanlı bir faz yakalama modeli geliştirmeyi amaçlıyor. Aynı proje kapsamında ulusal ölçeğe genişletilen ve 209 adet M≥5 olaya ait 881.206 tahmini içeren ikinci çalışma hazırlanmaktadır.

### Yöntem

- **Model omurgası:** Çok ölçekli 1B-CNN ve doğrusal dikkat mekanizmalı Transformer omurgasından P- ve S-uzman temsilleri türetilecek.
- **Alan ayrıştırma:** Temsiller ağ, sismotektonik bölge ve sensör ailesi için ayrı gradyan-terslemeli ayrıştırıcılara verilecek. P/S görev bilgisiyle koşullandırılan ayrıştırma, fazların farklı morfolojilerini korurken alana özgü kısayol özelliklerini bastıracak.
- **Sinyal-gürültü oranı:** SNR bastırılacak bir alan ekseni olarak değil, katmanlı raporlama değişkeni ve ayrı bir ablation kolu olarak ele alınacak.
- **En-kötü-alan riski:** Az temsil edilen alanların ortalama başarı içinde gizlenmemesi için ortalama riskin yanında en-kötü-alan riski de optimize edilecek.
- **Çıktı:** Her faz için varlık olasılığı ile faz mevcutken koşullu varış-zamanı dağılımı ayrı üretilecek.

### Veri

- Birincil ulusal kaynak AFAD Olay Kataloğu, proje hazırlığındaki yaklaşık 575.450 kayıtlık aday havuzdan başlayarak 2000–2026 tarih aralığı ve önceden tanımlı Türkiye/tektonik yakın-çevre poligonuyla yeniden üretilecek.
- Önceki projedeki 209 adet M≥5 olaylık set yalnızca başlangıç veri seti olarak kullanılacak.
- STEAD ve INSTANCE yalnızca global ön eğitimde; Türkiye verileri kaynak-alan eğitimi, doğrulama ve bağımsız hedef-alan testinde kullanılacak.

### Özgün Katkılar

1. Ağ, tektonik bölge ve sensör kaymalarını ayrı eksenler olarak modellemek; SNR'ı katmanlı raporlama değişkeni olarak ele almak
2. Alan ayrıştırmayı P/S görev bilgisiyle koşullandırarak faza ait ayırt edici bilgiyi korumak
3. Ortalama riskin yanında en-kötü-alan riskini de optimize etmek
4. P ve S uzmanlıklarını tek ve kalibre edilmiş bir çıktı arayüzünde birleştirmek
5. Ulusal kapsamı coğrafi manifestle sabitlenmiş, sürümlü ve yeniden kullanılabilir bir benchmark protokolü üretmek

Her bileşenin katkısı ayrı ablation deneyleriyle ölçülecek; negatif sonuçlar da bilimsel bulgu olarak raporlanacak.

### Beklenen Etki

Proje, Türkiye'de deprem kataloglama süreçlerinde uzman iş yükünün azaltılmasına ve karşılaştırılabilir bir ulusal değerlendirme altyapısının oluşturulmasına katkı sunmayı hedefliyor. Doğrudan bir erken uyarı sistemi veya kurumsal entegrasyon vaat etmiyor; bağımsız testlerde doğrulanmış, kaynak tüketimi ve karar gecikmesi ölçülmüş bir araştırma bileşeni ile açık bir benchmark protokolü üretmeyi amaçlıyor.
