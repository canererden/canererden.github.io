---
layout: post
lang: tr
title: "Scholar Kit Kullanma Rehberi: Akademisyenler için 13 Claude Yeteneği"
description: Scholar Kit'teki 13 Claude yeteneğinin her biri ne işe yarar, paket nasıl kurulur ve kullanırken nelere dikkat edilir? Akademisyenler için örnekli bir rehber.
date: 2026-12-27 23:00:00 +0300
last_modified_at: 2026-12-27 23:00:00 +0300
author: Caner Erden
categories:
- Yapay Zekâ
tags:
- yapay zekâ
- Claude
- akademik çalışma
- literatür taraması
- akademik yazım
keywords: Scholar Kit, Claude skills, Claude yetenekleri, Claude Code, LaTeX, kaynakça kontrolü, OpenAlex, arXiv, çift kör hakemlik
permalink: /scholar-kit-kullanma-rehberi/
thumbnail: /assets/img/blog/scholar-kit-kullanma-rehberi.webp
---

![Scholar Kit Kullanma Rehberi: kaynak bulma, denetleme ve gönderim başlıklarında 13 yetenek](/assets/img/blog/scholar-kit-kullanma-rehberi.webp){: .img-fluid .rounded .mb-4}

Makaleyi göndermeden önceki akşamı düşünün. Kaynakçada eksik DOI var mı, bütün şekillere metinde değinildi mi, kodda adınız kaldı mı? *Scholar Kit*, bu kontrolleri Claude'a yaptırmanızı sağlayan ücretsiz bir yetenek paketidir.

[Scholar Kit](https://github.com/yy/scholar-kit) YY Ahn tarafından geliştirildi ve MIT lisansıyla paylaşılıyor. [Akademisyenler için Claude yetenekleri]({{ '/akademisyenler-icin-claude-skills/' | relative_url }}) yazımda kısaca değinmiştim. Burada 13 yeteneğin her birinin ne işe yaradığını, paketi nasıl kuracağınızı ve nelere dikkat edeceğinizi anlatıyorum.

## 1. Kurunca ne kazanacaksınız?

Claude'a "makalemi kontrol et" dediğinizde neye bakacağı her seferinde değişebilir. Scholar Kit bu işi yazılı bir kontrol listesine bağlar. Kaynakları veri tabanlarında arar, denklemleri SymPy ile hesaplar.

| Yapmak istediğiniz iş | Kullanacağınız yetenek |
|---|---|
| Makale aramak | `openalex` |
| arXiv makalesinin künyesini almak | `arxiv-metadata` |
| DOI'den BibTeX kaydı almak | `doi-bibtex` |
| Kaynakçadaki hatalı kayıtları bulmak | `check-refs` |
| Denklem ve türetme sınamak | `verify-math` |
| LaTeX hatalarını ayıklamak | `latex-cleanup` |
| Şekilleri baskıya hazırlamak | `critique-figures` |
| Hakemden önce eleştiri almak | `critique-manuscript` |
| Gönderim öncesi toplu kontrol | `presubmit-checks` |
| Kaynakçada DOI bağlantılarını açıp kapatmak | `bib-doi-toggle` |
| arXiv paketi hazırlamak | `arxiv-prep` |
| Çift kör hakemlik için kodu anonimleştirmek | `anonymize-repo` |
| Ekran okuyucuya uygun PDF üretmek | `accessible-pdf` |

Paketin büyük bölümü LaTeX kullananlara göre hazırlanmış. Word ile yazıyorsanız en çok `openalex`, `arxiv-metadata`, `doi-bibtex` ve `verify-math` işinize yarar.

## 2. Nasıl kurulur?

### Claude uygulamasında

Depoda uygulamanın beklediği `plugin.json` dosyası yok. Bu dosyayı Claude'a ekletebilirsiniz. Sohbete şunu yazın:

> https://github.com/yy/scholar-kit deposunu incele. Yeteneklerin içeriğini değiştirmeden tek bir eklenti dosyası olarak paketle ve bana gönder.

Claude size `scholar-kit.plugin` dosyasını gönderir. Dosyanın kartını açıp eklentiyi kabul edin. Yeni bir sohbette 13 yetenek kullanıma hazır olur. Ben bu yolu kullandım.

### Claude Code'da

Paketlemeye gerek yok, üç komut yeterli:

```text
/plugin marketplace add yy/scholar-kit
/plugin install scholar-kit@scholar-kit
/reload-plugins
```

### İnternet erişimini açın

Kurulumdan sonraki ilk denemede `doi-bibtex` ve `arxiv-metadata` hata verdi, çünkü Claude'un çalışma ortamı bu sitelere erişemiyordu. Ücretli bireysel planda Settings > Capabilities bölümünden şu adreslere izin verin. Kurumsal hesapta bu ayarı yönetici yapar.

```text
doi.org
export.arxiv.org
api.crossref.org
api.openalex.org
api.semanticscholar.org
```

## 3. Kaynak bulan yetenekler

### `openalex`: literatür taraması

OpenAlex veri tabanında makale, yazar ve kurum arar. Sonuçları yıla, atıf sayısına veya açık erişime göre süzer. Böylece her sonucu açıp doğrulayabileceğiniz bir listeyle başlarsınız. Düzenli kullanım için ücretsiz bir API anahtarı gerekir.

> openalex ile 2022 sonrası, açık erişimli "seismic phase picking" makalelerini bul ve atıf sayısına göre sırala.

### `arxiv-metadata`: arXiv künyesi

Bir arXiv numarası veya bağlantısı verirsiniz; başlığı, yazarları, tarihi, kategorileri ve varsa DOI'yi getirir. Künyeyi elle kopyalarken yapılan yazım hatalarından kurtulursunuz.

### `doi-bibtex`: DOI'den kaynakça kaydı

DOI'yi BibTeX kaydına çevirir ve isterseniz `.bib` dosyanıza ekler. Eklemeden önce aynı kaydın bulunup bulunmadığına bakar.

## 4. Makaleyi denetleyen yetenekler

### `check-refs`: kaynak gerçekten var mı?

Kaynakçanızı akademik veri tabanlarıyla karşılaştırır. Doğrulanamayan kayıtları listeler, eksik DOI'leri önerir. Yapay zekânın uydurduğu bir kaynağı yakalamak için iyi bir ilk adımdır.

Burada bir sınır var: Kaynağın bulunması, cümlenizi desteklediğini göstermez. Onu yine sizin okumanız gerekir.

### `verify-math`: türetme doğru mu?

Türev, integral, limit, seri ve eşitlikleri SymPy ile hesaplar. Eşitlik yanlışsa karşı örnek verir. Aşağıdaki çıktıda √x² = x eşitliği önce reddediliyor, x pozitif kabul edilince doğrulanıyor. Metinde yazmayı unuttuğunuz varsayımlar böyle ortaya çıkar.

![verify-math çıktısı: eşitlik önce karşı örnekle reddediliyor, x pozitif kabul edilince doğrulanıyor](/assets/img/blog/scholar-kit-verify-math.webp){: .img-fluid .rounded .mb-4}

### `latex-cleanup`: taslak izleri kaldı mı?

Tanımsız atıfları, metinde değinilmeyen şekilleri, unutulmuş `TODO` notlarını ve taşan satırları bulur. Her bulguyu dosya ve satır numarasıyla verir. Siz istemedikçe metne dokunmaz.

### `critique-figures`: şekil okunuyor mu?

Piksel tabanlı kaydedilmiş grafikleri, küçük yazıları ve yalnızca kırmızı-yeşil ayrımına dayanan renkleri işaretler. Hakem "şekiller okunmuyor" demeden düzeltme fırsatınız olur.

### `critique-manuscript`: hakem ne sorar?

Makaleyi yedi başlıkta eleştirir: yenilik, yöntem, nedensellik iddiaları, veri kalitesi, genellenebilirlik, mekanizma ve açıklık. Olası hakem sorularını da yazar. Bunları bir hakem kararı gibi değil, hazırlık soruları gibi okuyun.

### `presubmit-checks`: hepsi bir arada

Kaynakçayı, LaTeX düzenini, derlemeyi, şekilleri ve yazar bilgilerini tek raporda toplar. Bulguları gönderimi engelleyenlerden küçük önerilere doğru sıralar. Paketi denemeye buradan başlamanızı öneririm.

> presubmit-checks ile bu makaleyi kontrol et. Dosyaları değiştirme, yalnızca raporu ver.

## 5. Gönderime hazırlayan yetenekler

### `bib-doi-toggle`: DOI bağlantılarını açıp kapatmak

PDF kaynakçasında DOI ve URL gösterimini açar veya kapatır. Ortak yazarlarınız kontrol ederken açık tutabilir, dergi istemiyorsa gönderimden önce kapatabilirsiniz. Yalnızca `biblatex` ile çalışır.

### `arxiv-prep`: arXiv paketi

Makalenin temiz bir kopyasını oluşturur, ayrıca derlenip derlenmediğini sınar ve yüklenecek arşivi hazırlar. arXiv kaynak dosyalarınızı da yayımladığı için unutulmuş özel yorumları işaretlemesi önemli. Özgün klasörünüz değişmez.

### `anonymize-repo`: çift kör hakemlik

Kod deponuzun Git geçmişi olmayan, anonim bir kopyasını çıkarır. Belirlediğiniz ad, kurum ve kullanıcı adlarını arar; bir iz kalırsa durur. Aşağıdaki örnekte veri dosyasının yolunda kalan kullanıcı adını yakalıyor.

![anonymize-repo çıktısı: kurgusal bir depoda dosya yolundaki kullanıcı adı yakalanıyor, düzeltince tarama temiz çıkıyor](/assets/img/blog/scholar-kit-anonymize-repo.webp){: .img-fluid .rounded .mb-4}

### `accessible-pdf`: erişilebilir PDF

LaTeX belgenizi ekran okuyucuların izleyebileceği etiketli bir PDF'ye dönüştürür. Ders notu ve izlence paylaşanlar için de yararlı. TeX Live 2025 veya daha yeni bir sürüm ister. Sonucu ayrıca bir erişilebilirlik denetleyicisiyle sınayın.

## 6. Kullanmadan önce bilin

- **Yayımlanmamış makaleler:** Claude'un okuduğu metin ve şekiller yapay zekâ sağlayıcısına gider. Ortak yazarlarınızın onayını alın. Hangi yeteneğin nereye veri gönderdiği [gizlilik belgesinde](https://github.com/yy/scholar-kit/blob/main/PRIVACY.md) yazıyor.
- **Hakemliğini yaptığınız makaleler:** Dergi açıkça izin vermedikçe bu araçlara yüklemeyin.
- **Olgunluk:** Geliştirici, yeteneklerin erken aşamada olduğunu ve kapsamlı biçimde sınanmadığını belirtiyor. Bulguları kontrol etmeden uygulamayın.

## Son söz

13 yeteneği birden öğrenmeniz gerekmiyor. Elinizdeki bir LaTeX makalesini seçin, `presubmit-checks` çalıştırın ve rapordaki ilk üç bulguyu kendiniz doğrulayın. Raporun size zaman kazandırıp kazandırmadığını en iyi kendi makalenizde görürsünüz.
