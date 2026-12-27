---
layout: post
lang: tr
title: "Claude Scholar Rehberi: Araştırma Fikrinden Hakem Yanıtına 12 Yetenek"
description: Claude Scholar'ın araştırma sorusu, sonuç analizi, makale yazımı ve hakem yanıtı için seçtiğim 12 yeteneğini ve bunları ayarlarınıza dokunmadan kurmanın yolunu anlatıyorum.
date: 2026-12-28 00:30:00 +0300
last_modified_at: 2026-12-28 00:30:00 +0300
author: Caner Erden
categories:
- Yapay Zekâ
tags:
- yapay zekâ
- Claude
- akademik çalışma
- akademik yazım
- araştırma
keywords: Claude Scholar, Galaxy-Dawn, Skillink, Claude Code, Codex, makale yazımı, hakem yanıtı, sonuç analizi, Zotero
permalink: /claude-scholar-rehberi/
thumbnail: /assets/img/blog/claude-scholar-rehberi.webp
---

![Claude Scholar rehberi: fikir, analiz, şekil, yazım ve hakem süreci aşamalarındaki yetenekler](/assets/img/blog/claude-scholar-rehberi.webp){: .img-fluid .rounded .mb-4}

Bir makalede en çok zaman kaybettiren hata, sonuç tablosundan daha iddialı yazılmış bir cümledir. Hakem onu bulur, siz de aylar önceki deney kayıtlarına dönersiniz. *Claude Scholar*, araştırmanın her aşamasında "bu iddianın kanıtı nerede?" sorusunu sorduran ücretsiz bir yetenek paketidir.

[Claude Scholar](https://github.com/Galaxy-Dawn/claude-scholar) MIT lisansıyla paylaşılıyor ve özellikle bilgisayar bilimi ile yapay zekâ araştırmacılarını hedefliyor. İçinde 46 yetenek var. Birçoğu yazılım geliştirmeye yönelik, bu yüzden akademik iş akışı için 12 tanesini seçtim.

Adı benzese de [Scholar Kit]({{ '/scholar-kit-kullanma-rehberi/' | relative_url }}) ile ayrı projeler. Scholar Kit kaynakça, LaTeX ve gönderim kontrolünde güçlü. Claude Scholar ise fikirden hakem yanıtına uzanan süreci düzenliyor. İkisini birlikte kullanabilirsiniz.

## 1. Size ne kazandırır?

| Aşama | Yetenek | Elinize geçen |
|---|---|---|
| Fikir | `research-ideation` | Araştırma sorusu kartı ve boşluk analizi |
| Analiz | `results-analysis` | İstatistik eki, şekiller ve analiz raporu |
| Rapor | `results-report` | Karar vermeye yönelik deney raporu |
| Şekil | `publication-chart-skill` | Yayına uygun şekil ve LaTeX tablo |
| Yazım | `ml-paper-writing` | Konferans makalesi taslağı ve şablonlar |
| Yazım | `nature-writing` | Nature tarzı bölüm taslağı |
| Dil | `nature-polishing` | Düzeltilmiş akademik İngilizce |
| Veri | `nature-data` | Veri erişim beyanı |
| Şablon | `latex-conference-template-organizer` | Temizlenmiş LaTeX şablonu |
| Kontrol | `paper-self-review` | Gönderim öncesi iddia denetimi |
| Hakem | `review-response` | Madde madde hakem yanıtı |
| Kabul sonrası | `post-acceptance` | Sunum, poster ve tanıtım metni |

## 2. Fikirden sonuca

### `research-ideation`: araştırma sorusunu netleştirmek

Belirsiz bir konuyu "ne, neden, kim, ne zaman, nerede, nasıl" sorularıyla daraltır. Sonunda bir soru kartı çıkar. Kartın en değerli satırı, hipotezinizi neyin yanlışlayacağını sorar. Bu satırı dolduramıyorsanız soru henüz hazır değildir.

> research-ideation ile "sismik kayıtlarda faz yakalama" konusunda bir araştırma sorusu kartı hazırla. Elimizdeki kanıtı, eksik kanıtı ve hipotezi neyin çürüteceğini ayrı yaz.

### `results-analysis`: sonuçları ciddiye almak

Deney çıktılarınızdan istatistik eki, şekil listesi ve analiz raporu üretir. Tekrar sayısı veya ham ölçüm eksikse sayı uydurmaz, eksiği yazar. Yalnızca en iyi skoru veya yalnızca *p* değerini raporlamanıza da izin vermez.

### `results-report`: deneyi kayda geçirmek

Analizden sonra ne öğrendiğinizi, neyin işe yaramadığını ve sonraki adımı yazar. Bu bir makale bölümü değil, ekip içi rapordur. Altı ay sonra "bu deneyi neden bırakmıştık?" diye sorduğunuzda açacağınız belge budur.

### `publication-chart-skill`: şekil ve tablo

Verinize uygun grafik türünü seçtirir, `pubfig` ve `pubtab` paketleriyle şekil ve LaTeX tablo üretir. Aşağıdaki şekli `pubfig` ile, kurgusal verilerle hazırladım. Çubuk grafik yerine her tekrarı ve dağılımı gösterdiği için yöntemlerin ne kadar örtüştüğü hemen görülüyor.

![pubfig ile çizilen dağılım grafiği: üç yöntemin 30 tekrardaki kurgusal F1 değerleri](/assets/img/blog/claude-scholar-dagilim.webp){: .img-fluid .rounded .mb-4}

Bu yetenek eksik paketleri kendiliğinden kurmaya çalışır. Önce ayrı bir Python ortamı açın.

## 3. Yazım

### `ml-paper-writing`: konferans makalesi

NeurIPS, ICML, ICLR, ACL, AAAI ve COLM için LaTeX şablonları ve kontrol listeleri içerir. Kanıtı olmayan cümleleri parlatmak yerine "kanıt gerekiyor" diye işaretler.

### `nature-writing` ve `nature-polishing`

İlki, sonuçlarınızdan özet, giriş veya tartışma bölümünü kurar. İkincisi bitmiş metnin İngilizcesini düzeltir. Adlarına takılmayın, başka dergiler için de kullanabilirsiniz. Yalnızca dil düzeltmesi istiyorsanız ikincisi yeterli.

### `nature-data`: veri erişim beyanı

"Veriler talep üzerine paylaşılır" cümlesi birçok dergi için artık yeterli olmuyor. Bu yetenek, verinin nerede durduğunu ve kimin nasıl erişeceğini açıkça yazdırır. DOI veya erişim numarası uydurmaz.

### `latex-conference-template-organizer`

Konferansların dağınık LaTeX şablonlarını Overleaf'e yüklenebilir hâle getirir. Değişiklikten önce ne bulduğunu gösterip onayınızı ister.

## 4. Hakem süreci ve sonrası

### `paper-self-review`: önce siz eleştirin

Yapı, mantık, atıf, iddia, şekil ve anlatım başlıklarında kontrol listesi uygular. Sonuçların desteklemediği ifadeleri ayırır.

### `review-response`: hakeme yanıt

Yorumları büyük, küçük, yazım ve yanlış anlama diye ayırır. Her biri için kabul, savunma, açıklama veya yeni deney önerir.

> review-response ile hakem yorumlarını sınıflandır. Yapmadığımız bir deneyi yapılmış gibi yazma. Yeni deney gerektiren yorumları ayrı listele.

İstemdeki ikinci cümleyi silmeyin. Nazik bir yanıt mektubunda verilen küçük bir söz bile, yerine getirilmediğinde ciddi sorun olur.

### `post-acceptance`: kabulden sonra

Sunum, poster ve sosyal medya metni için plan çıkarır. Poster boyutu gibi ayrıntıları kongrenin kendi kılavuzundan kontrol edin.

## 5. Kurulum

### Codex, Gemini CLI, Copilot ve Pi için

[Skillink kurulum rehberini]({{ '/skillink-kurulum-rehberi/' | relative_url }}) uyguladıysanız önce depoyu indirin:

```bash
git clone https://github.com/Galaxy-Dawn/claude-scholar.git ~/skillink/claude-scholar
```

Sonra `~/.config/skillink/skills.toml` dosyasında, var olan satırları silmeden `[sources]` altına şunu ekleyin:

```toml
claude-scholar = "~/skillink/claude-scholar/skills"
```

`include` listesine de istediğiniz yetenekleri yazın:

```toml
  "claude-scholar/research-ideation",
  "claude-scholar/results-analysis",
  "claude-scholar/paper-self-review",
  "claude-scholar/review-response",
```

Son olarak deneyip kurun:

```bash
cd ~/skillink/skillink
python3 bin/install_skills.py ortak --dry-run
python3 bin/install_skills.py ortak
```

`results-analysis` kullanacaksanız `research-ideation` yeteneğini de ekleyin, çünkü oradaki bir belgeye başvuruyor.

### Claude Code için

```text
/plugin marketplace add Galaxy-Dawn/claude-scholar
/plugin install claude-scholar@claude-scholar
```

Bu yol 46 yeteneğin yanında komutları ve *kancaları* (hook) da kurar. Kancalar siz çağırmadan çalışan betiklerdir. Biri her mesajınızda Claude'a yetenek seçmesini söyler, bir diğeri oturum sonunda proje klasörünüze günlük yazar. Bunları istemiyorsanız yalnızca seçtiğiniz yetenek klasörlerini `~/.claude/skills/` içine kopyalayın.

## 6. Kurmadan önce bilin

- **Kurulum betiğini düşünerek çalıştırın.** Depodaki `setup.sh` Claude Code ayarlarınızı düzenler. Yedek alıyor, ama ben daha sade olduğu için yalnızca yetenekleri bağlamayı seçtim.
- **Zotero ve Obsidian isteğe bağlı.** Bu bağlantılar ayrıca kurulum ister. Onlar olmadan da 12 yeteneği kullanabilirsiniz.
- **Bazı bölümler Çinceye göre yazılmış.** Yanıtların dilini isteminizde açıkça belirtin.
- **Proje değişiyor.** Geliştiriciler Aralık 2026'da OwnPI adlı yeni bir projeyi Claude Scholar'ın devamı olarak duyurdu. Güncellemeleri takip edin.

## Son söz

Elinizde hakemden dönmüş bir makale varsa `review-response`, gönderime hazır bir taslak varsa `paper-self-review` ile başlayın. Raporun bulduğu ilk üç iddiayı tablonuzla kendiniz karşılaştırın. Kanıtı bulamadığınız cümleyi yumuşatmak, hakemin onu bulmasını beklemekten daha kolaydır.
