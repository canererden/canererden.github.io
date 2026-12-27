---
layout: post
lang: tr
title: "K-Dense Scientific Agent Skills Rehberi: Veri Bilimi için 14 Yetenek"
description: K-Dense'in 177 bilimsel yeteneği arasından makine öğrenmesi, zaman serisi, optimizasyon ve kaynak tarama için seçtiğim 14 yeteneği ve Skillink ile kurulumunu anlatıyorum.
date: 2026-12-28 00:25:00 +0300
last_modified_at: 2026-12-28 00:25:00 +0300
author: Caner Erden
categories:
- Yapay Zekâ
tags:
- yapay zekâ
- akademik çalışma
- veri bilimi
- makine öğrenmesi
- optimizasyon
keywords: K-Dense, Scientific Agent Skills, Skillink, scikit-learn, SHAP, aeon, TimesFM, pymoo, SimPy, GeoPandas, Pyzotero
permalink: /k-dense-bilimsel-yetenekler/
thumbnail: /assets/img/blog/k-dense-bilimsel-yetenekler.webp
---

![K-Dense bilimsel yetenekler: modelleme, eniyileme, kaynak ve sunum başlıklarında 14 yetenek](/assets/img/blog/k-dense-bilimsel-yetenekler.webp){: .img-fluid .rounded .mb-4}

Yapay zekâ asistanından bir zaman serisi modeli istediğinizde kod çoğu zaman çalışır. Asıl soru, kodun doğru sürümle yazılıp yazılmadığı ve test verisinin eğitime sızıp sızmadığıdır. *Scientific Agent Skills*, bu tür ayrıntıları asistana hatırlatan ücretsiz bir yetenek koleksiyonudur.

[Koleksiyonu](https://github.com/K-Dense-AI/scientific-agent-skills) K-Dense geliştiriyor. İçinde biyolojiden malzeme bilimine uzanan 177 yetenek var ve depo MIT lisansıyla paylaşılıyor. Tek tek yeteneklerin lisansı değişebiliyor. Bu yazıda veri bilimi ve mühendislik çalışanlar için seçtiğim 14 yeteneği ve kurulumunu anlatıyorum.

## 1. Size ne kazandırır?

Her yetenek belirli bir kütüphane veya iş için hazırlanmış bir kılavuzdur. Hangi sürümle sınandığını, hangi adımın atlanmaması gerektiğini ve sonucun nasıl kontrol edileceğini yazar. Bazılarında hazır betikler de bulunur.

| Yapmak istediğiniz iş | Kullanacağınız yetenek |
|---|---|
| Sınıflandırma, regresyon, kümeleme | `scikit-learn` |
| Zaman serisi sınıflandırma ve anomali tespiti | `aeon` |
| Eğitim yapmadan zaman serisi tahmini | `timesfm-forecasting` |
| Regresyon, ARIMA ve ekonometri | `statsmodels` |
| Bayesçi modelleme | `pymc` |
| Çok amaçlı optimizasyon | `pymoo` |
| Kuyruk ve süreç simülasyonu | `simpy` |
| Ağ analizi | `networkx` |
| Harita ve konum verisi | `geopandas` |
| Modelin kararını açıklamak | `shap` |
| Akademik veri tabanlarında makale aramak | `paper-lookup` |
| Zotero kütüphanesini yönetmek | `pyzotero` |
| Yayına uygun şekil hazırlamak | `scientific-visualization` |
| Ölçüm belirsizliği ve birim dönüşümü | `uncertainty-and-units` |

## 2. Modelleme yetenekleri

### `scikit-learn`: klasik makine öğrenmesi

Ön işleme, model seçimi, hiperparametre ayarı ve değerlendirme adımlarında yol gösterir. Ölçekleme gibi adımları *pipeline* içine aldırarak veri sızıntısı riskini azaltır.

### `aeon`: zaman serisi öğrenmesi

Zaman serilerinde sınıflandırma, kümeleme, anomali tespiti ve tahmin için algoritma seçtirir. Titreşim, sismik kayıt veya sensör verisiyle çalışıyorsanız ilk bakacağınız yetenek budur. Yeteneğin notlarına göre tahmin ve anomali modülleri aeon'da hâlâ deneysel sayılıyor.

### `timesfm-forecasting`: eğitimsiz tahmin

Google'ın TimesFM modeliyle, kendi verinizde eğitim yapmadan tahmin üretir. Karşılaştırma için güçlü bir temel model elde edersiniz. Yetenek, tahmini basit bir mevsimsel yöntemle kıyaslamanızı ister. Lisansa dikkat edin: 2.5 sürümü Apache lisanslı, 3.0 sürümünün indirilebilir ağırlıkları ise ticari olmayan kullanımla sınırlı.

### `statsmodels`: klasik istatistik modelleri

OLS, GLM, karma modeller, ARIMA ve SARIMAX kurar. Katsayıları, güven aralıklarını ve artık kontrollerini birlikte raporlar.

### `pymc`: Bayesçi modeller

Hiyerarşik modeller kurar ve örneklemenin yakınsayıp yakınsamadığını denetler. Az veriyle çalışırken belirsizliği açıkça göstermek için kullanışlıdır.

## 3. Eniyileme, simülasyon ve açıklama

### `pymoo`: çok amaçlı optimizasyon

NSGA-II, NSGA-III ve MOEA/D gibi algoritmalarla birbiriyle çelişen amaçları birlikte ele alır. Aşağıdaki şekil için kütüphaneyi ZDT1 adlı bilinen sınama probleminde çalıştırdım. Turuncu noktalar bulunan çözümler, koyu çizgi ise problemin bilinen en iyi cephesi.

![pymoo ile ZDT1 probleminde bulunan 40 NSGA-II çözümü, bilinen Pareto cephesine yakın diziliyor](/assets/img/blog/k-dense-pareto.webp){: .img-fluid .rounded .mb-4}

Kendi probleminize geçmeden önce böyle cevabı bilinen bir örnekle başlamak, kurulumdaki hataları erken gösterir.

### `simpy`: süreç simülasyonu

Üretim hattı, hastane veya depo gibi kuyruk oluşan sistemleri modeller. Isınma süresini ve bağımsız tekrarları hesaba katar, böylece tek bir koşuya bakıp karar vermezsiniz.

### `networkx`: ağ analizi

En kısa yol, merkezilik ve topluluk bulma gibi analizleri yapar. Atıf ağı veya ulaşım ağı çalışanlar için uygundur.

### `geopandas`: konum verisi

Harita katmanlarını okur, birleştirir ve koordinat sistemlerini denetler. Farklı koordinat sistemindeki iki katmanı fark etmeden birleştirmek sık yapılan bir hatadır.

### `shap`: model neden böyle karar verdi?

Tahmine hangi değişkenin ne kadar katkı verdiğini hesaplar. Yetenek önemli bir uyarıyı da hatırlatır: SHAP değeri modelin davranışını anlatır, nedenselliği kanıtlamaz.

## 4. Kaynak, şekil ve ölçüm

### `paper-lookup`: 18 kaynakta arama

OpenAlex, Crossref, arXiv, PubMed ve Semantic Scholar gibi 18 akademik kaynakta arama yapar. Hangi sorguyu nerede çalıştırdığını kaydeder. Sistematik derlemede bu kayıt, yöntem bölümünü yazarken işinizi kolaylaştırır.

> paper-lookup ile 2023 sonrası "air quality transformer" makalelerini en az üç kaynakta ara. Her kaynağın sorgusunu, tarihini ve sonuç sayısını tablo yap.

### `pyzotero`: Zotero yönetimi

Zotero kütüphanenizde arama yapar, kayıt ekler ve dışa aktarır. Kayıt silebildiği için ilk denemede yalnızca okuma isteyin.

### `scientific-visualization`: yayına uygun şekil

Renk kontrastını, çok panelli düzeni ve belirsizlik gösterimini denetler. Dergi kurallarını tahmin etmez, güncel kılavuza bakmanızı ister.

### `uncertainty-and-units`: ölçüm belirsizliği

Birimleri dönüştürür ve ölçüm hatasını sonuca yansıtır. Aşağıda kütle ve hacimden yoğunluk hesaplattım. Çıktı, belirsizliğin %96'sının hacim ölçümünden geldiğini söylüyor. Yani daha iyi bir terazi değil, daha iyi bir hacim ölçümü gerekiyor.

![uncertainty-and-units çıktısı: yoğunluk 2,5 g/mL, belirsizliğin yüzde 96,2'si hacimden geliyor](/assets/img/blog/k-dense-belirsizlik.webp){: .img-fluid .rounded .mb-4}

## 5. Kurulum

Codex, Gemini CLI, Copilot ve Pi için [Skillink kurulum rehberindeki]({{ '/skillink-kurulum-rehberi/' | relative_url }}) düzeni kullanıyorum. O kurulumu yaptıysanız üç adım kaldı.

### Adım 1: Yalnızca seçtiklerinizi indirin

Deponun tamamı yaklaşık 290 MB. Aşağıdaki komutlar yalnızca adını yazdığınız yetenekleri indirir:

```bash
git clone --filter=blob:none --sparse https://github.com/K-Dense-AI/scientific-agent-skills.git ~/skillink/scientific-agent-skills
git -C ~/skillink/scientific-agent-skills sparse-checkout set skills/pymoo skills/shap skills/aeon skills/scientific-visualization
```

### Adım 2: Listeye ekleyin

`~/.config/skillink/skills.toml` dosyasını açın. Var olan satırları silmeden `[sources]` altına yeni kaynağı yazın:

```toml
kdense = "~/skillink/scientific-agent-skills/skills"
```

Sonra `include` listesine istediklerinizi ekleyin:

```toml
  "kdense/pymoo",
  "kdense/shap",
  "kdense/aeon",
  "kdense/scientific-visualization",
```

### Adım 3: Deneyin ve kurun

```bash
cd ~/skillink/skillink
python3 bin/install_skills.py ortak --dry-run
python3 bin/install_skills.py ortak
```

Daha sonra başka bir yetenek isterseniz önce `sparse-checkout add skills/yetenek-adi` ile indirin, ardından listeye ekleyin.

Skillink kullanmıyorsanız deponun önerdiği `npx skills add K-Dense-AI/scientific-agent-skills` komutu da var. Claude Code için bu yol uygun.

## 6. Kurmadan önce bilin

- **177'sini birden kurmayın.** Geliştiriciler de bunu öneriyor. Fazla yetenek, asistanın doğru olanı seçmesini zorlaştırır.
- **Yetenek, kütüphaneyi kurmaz.** `pymoo` veya `shap` gibi paketleri Python ortamınıza ayrıca kurmanız gerekir.
- **Güvenlik raporunu okuyun.** Depo düzenli tarama yapıyor. [21 Aralık 2026 tarihli raporda](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/docs/security-report.md) 18 yetenek "yüksek" veya "kritik" işaretli. Bunların bir kısmı, API anahtarı okuyup internete bağlanan sıradan betikler olabilir. Aynı raporda yapay zekâ destekli inceleme çalışmamış, sonuçlar yalnızca otomatik kural taramasına dayanıyor. Bu yüzden "güvenli" etiketini de kesin kabul etmeyin.
- **Seçtiğim 14 yetenek** bu işaretli listede yok.

## Son söz

Şu anki projenizde en çok hangi kütüphaneyi kullanıyorsanız onun yeteneğiyle başlayın. Asistana aynı işi bir kez yetenekle, bir kez yeteneksiz yaptırın ve iki kodu karşılaştırın. Aradaki fark size bir şey öğretmiyorsa o yeteneği listeden çıkarın.
