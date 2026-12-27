---
layout: post
lang: tr
title: "grammar-check Rehberi: Makalenizi Yeniden Yazdırmadan Düzeltin"
description: grammar-check yeteneği dil, mantık ve akış hatalarını metninizi baştan yazmadan listeler. Akademik metinde nasıl kullanılacağını, sınırlarını ve kurulumunu örnekle anlatıyorum.
date: 2026-12-28 00:40:00 +0300
last_modified_at: 2026-12-28 00:40:00 +0300
author: Caner Erden
categories:
- Yapay Zekâ
tags:
- yapay zekâ
- akademik çalışma
- akademik yazım
- dil araçları
keywords: grammar-check, PM Skills, Skillink, akademik İngilizce, dil kontrolü, proofreading, Claude, Codex
permalink: /grammar-check-rehberi/
thumbnail: /assets/img/blog/grammar-check-rehberi.webp
---

![grammar-check rehberi: dil, mantık ve akış hatalarını metni yeniden yazmadan bulmak](/assets/img/blog/grammar-check-rehberi.webp){: .img-fluid .rounded .mb-4}

Yapay zekâya "bu paragrafın İngilizcesini düzelt" dediğinizde çoğu zaman bambaşka bir paragraf gelir. Hatalar gider, ama sizin anlatımınız ve bazen iddianızın sınırı da gider. `grammar-check` tersini yapar: Metni yeniden yazmaz, hataları listeler ve kararı size bırakır.

Yetenek, Paweł Huryn'in MIT lisanslı [PM Skills](https://github.com/phuryn/pm-skills) koleksiyonunda yer alıyor. Koleksiyon ürün yöneticileri için hazırlanmış, fakat [bu yetenek](https://github.com/phuryn/pm-skills/blob/36ccefdc6c2e00d7c0c12cb0a52bf93e8ec50da4/pm-toolkit/skills/grammar-check/SKILL.md) makale, proje önerisi ve hakem yanıtı için de işe yarıyor.

## 1. Size ne kazandırır?

Metninizi üç açıdan inceler:

| Tür | Neyi arar? |
|---|---|
| Dil | Yazım, noktalama, özne-yüklem uyumu, zaman uyumu |
| Mantık | Çelişki, kanıtsız iddia, belirsiz neden-sonuç ilişkisi |
| Akış | Kopuk geçiş, tekrar, neyi gösterdiği belirsiz zamir |

Her hata için dört bilgi verir: yeri, sorun, öneri ve gerekçe. Sonunda da en önemli üç ila beş düzeltmeyi ayırır. Gerekçeyi okudukça aynı hatayı bir sonraki makalede yapma olasılığınız azalır.

## 2. Bir örnek

Yeteneğin talimatlarını, bilerek hata eklenmiş kurgusal bir özete Claude ile uyguladım:

![Kurgusal İngilizce özet: beş hata numaralanmış, dil hataları turuncu, mantık hataları yeşil, akış hataları mavi](/assets/img/blog/grammar-check-ornek.webp){: .img-fluid .rounded .mb-4}

| No | Tür | Sorun | Öneri |
|---|---|---|---|
| 1 | Dil | "model outperform": özne tekil | "outperforms" |
| 2 | Mantık | "proves": tek deney kanıtlamaya yetmez | "suggests" |
| 3 | Dil | "After training the model, the errors were analyzed": eğitimi kimin yaptığı belirsiz | "After training the model, we analyzed the errors" |
| 4 | Akış | "It": model mi, hatalar mı? | Özneyi açıkça yazın |
| 5 | Mantık | "every city": veri tek kentteki 12 istasyondan | Sonucu çalışılan kentle sınırlayın |

Beş bulgudan üçü dil hatası değil. İkinci ve beşinci satırdaki sorunlar kusursuz İngilizceyle de yazılabilir ve bir hakem önce onları görür.

## 3. Akademik metinde nasıl kullanmalı?

Yetenek sizden iki şey bekler: metnin kendisi ve amacı. Amacı yazmazsanız makaleyi reklam metni gibi değerlendirebilir. Ben şöyle bir istem öneriyorum:

> grammar-check yeteneğiyle aşağıdaki tartışma bölümünü incele. Amaç: hakemli bir dergide bulguları ölçülü biçimde yorumlamak. Metni yeniden yazma. Yeni sayı, kaynak veya bulgu ekleme; kanıt eksikse yalnızca belirt. Yöntem bölümündeki edilgen cümleleri hata sayma. Açıklamaları Türkçe yaz.

Bu istemdeki sınırların nedeni var:

- **Yeni sayı ekleme:** Yeteneğin kendi örneklerinde, kanıtsız bir iddia yeni rakamlar eklenerek düzeltiliyor. Reklam metninde bu bir hatırlatma olabilir. Makalede ise uydurma veri demektir.
- **Edilgen cümle:** Yetenek edilgen yapıyı azaltmaya çalışır. Yöntem bölümünde "Samples were collected" demek çoğu alanda normaldir.
- **İngilizce türü:** Örnekler Amerikan İngilizcesine göre. Dergi İngiliz yazımı istiyorsa bunu belirtin.

Türkçe metinlerde de kullanabilirsiniz, fakat yetenek İngilizce kurallara göre yazılmış. Türkçe için "de/da, ki ve noktalama kurallarında TDK'yi esas al" diye ekleyin ve sonucu daha dikkatli okuyun.

## 4. Diğer yeteneklerle farkı

| İhtiyacınız | Yetenek |
|---|---|
| Hataları görmek, metni korumak | `grammar-check` |
| İngilizceyi baştan sona düzelttirmek | [Claude Scholar]({{ '/claude-scholar-rehberi/' | relative_url }}) içindeki `nature-polishing` |
| LaTeX ve biçim hatalarını bulmak | [Scholar Kit]({{ '/scholar-kit-kullanma-rehberi/' | relative_url }}) içindeki `latex-cleanup` |
| Makalenin bilimsel yönünü eleştirtmek | Scholar Kit içindeki `critique-manuscript` |

Benim önerdiğim sıra şöyle: önce bilimsel eleştiri, sonra `grammar-check`, en son LaTeX kontrolü. Çıkaracağınız bir paragrafın virgülünü düzeltmek zaman kaybıdır.

## 5. Kurulum

### Codex, Gemini CLI, Copilot ve Pi için

[Skillink kurulum rehberini]({{ '/skillink-kurulum-rehberi/' | relative_url }}) uyguladıysanız önce yalnızca bu yeteneği indirin:

```bash
git clone --filter=blob:none --sparse https://github.com/phuryn/pm-skills.git ~/skillink/pm-skills
git -C ~/skillink/pm-skills sparse-checkout set pm-toolkit/skills/grammar-check
```

`~/.config/skillink/skills.toml` dosyasında, var olan satırları silmeden `[sources]` altına şunu ekleyin:

```toml
pm-toolkit = "~/skillink/pm-skills/pm-toolkit/skills"
```

`include` listesine de şunu yazın:

```toml
  "pm-toolkit/grammar-check",
```

Sonra deneyip kurun:

```bash
cd ~/skillink/skillink
python3 bin/install_skills.py ortak --dry-run
python3 bin/install_skills.py ortak
```

### Claude Code için

```bash
mkdir -p ~/.claude/skills
cp -R ~/skillink/pm-skills/pm-toolkit/skills/grammar-check ~/.claude/skills/
```

Bu komut, yukarıda indirdiğiniz klasörü kopyalar. Yetenek tek bir metin dosyasından oluşuyor. Betik çalıştırmıyor ve ek paket istemiyor.

## Son söz

`grammar-check` size temiz bir metin vermez, düzeltme listesi verir. Listeyi tek tek uygulamak birkaç dakika daha uzun sürer. Karşılığında metin sizin kalır ve hangi cümleyi neden değiştirdiğinizi bilirsiniz. Yayımlanmamış bir metni yapıştırmadan önce ortak yazarlarınızın onayını almayı unutmayın.
