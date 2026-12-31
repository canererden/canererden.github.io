---
layout: post
lang: tr
title: "Akademik Çalışmalar için 15 Claude Yeteneği"
description: "Makale yazımı, literatür, analiz, şekil ve hakem yanıtı için 15 ücretsiz Claude yeteneği: ne işe yararlar, nasıl çağrılır ve nasıl kurulurlar?"
date: 2027-01-01 01:00:00 +0300
last_modified_at: 2027-01-01 01:00:00 +0300
author: Caner Erden
categories:
- Yapay Zekâ
tags:
- Claude
- akademik yazım
- araştırma yöntemleri
keywords: Claude skills, Claude yetenekleri, Skillink, Scholar Kit, Claude Scholar, K-Dense, grammar-check, check-refs, review-response, akademik yapay zekâ
permalink: /akademik-calisma-icin-15-yetenek/
thumbnail: /assets/img/blog/akademik-calisma-icin-15-yetenek.webp
---

![Akademik çalışmalar için 15 Claude yeteneği: yazım, hakem süreci, literatür, analiz, şekil ve gönderim öncesi](/assets/img/blog/akademik-calisma-icin-15-yetenek.webp){: .img-fluid .rounded .mb-4}

Claude yetenekleri (skills), belirli bir işin nasıl yapılacağını tarif eden hazır talimat paketleridir. Aşağıdaki 15 yetenek, bir akademik çalışmanın literatür taramasından hakem yanıtına kadar olan adımlarını kapsıyor. Hepsi ücretsiz ve GitHub'dan indirilebiliyor.

Yeteneklere yeni başlıyorsanız önce [Akademisyenler için Kullanışlı Claude Yetenekleri]({{ '/akademisyenler-icin-claude-skills/' | relative_url }}) yazısına bakabilirsiniz.

## 1. Hangi iş için hangi yetenek?

| İş | Yetenekler |
|---|---|
| Makale yazımı ve dil | `nature-polishing`, `grammar-check` |
| Hakem süreci | `critique-manuscript`, `review-response` |
| Literatür | `paper-lookup`, `research-ideation` |
| Yöntem ve analiz | `statsmodels`, `aeon`, `scikit-learn`, `pymoo` |
| Şekiller | `scientific-visualization`, `critique-figures` |
| Gönderim öncesi | `check-refs`, `latex-cleanup`, `presubmit-checks` |

### Makale yazımı ve dil

`grammar-check` hataları listeler, metne dokunmaz. `nature-polishing` ise paragrafı baştan düzenler. Kendi cümlelerinizi korumak istiyorsanız birincisini, kaba bir taslağı akıcı İngilizceye çevirmek istiyorsanız ikincisini seçin.

> grammar-check ile bu özetteki hataları listele. Amaç: hakemli bir dergi makalesi. Metni yeniden yazma.

### Hakem süreci

`critique-manuscript` makaleyi göndermeden önce hakem gözüyle okur. En önemli üç riski, korunması gereken güçlü yanları ve her sorun için atılacak adımı yazar. `review-response` hakem yorumları geldikten sonra devreye girer: yorumları sınıflandırır ve yanıt mektubunu hazırlar.

> review-response ile hakem yorumlarını sınıflandır. Yapılmamış bir deneyi yapılmış gibi yazma.

### Literatür

`paper-lookup` 18 akademik kaynakta arama yapar ve hangi sorguyu çalıştırdığını kaydeder. `research-ideation` bulunan yayınlardan yola çıkarak boşluk analizi yapar ve bir araştırma sorusu kartı hazırlar. Aramayı ve yorumu ayrı adımlarda isteyin. Eksik bir aramadan çıkan "literatürde boşluk var" cümlesini hakem tek bir makaleyle çürütebilir.

> paper-lookup ile son üç yılın yayınlarını ara. Sorguyu, filtreleri ve arama tarihini yaz. Sonuç vermeyen veri tabanlarını ayrıca belirt.

### Yöntem ve analiz

Bu dört yetenek aynı adlı Python kütüphanelerini kullanır. Hangisini seçeceğiniz sorunuza bağlıdır:

- `statsmodels`: Regresyon ve ekonometri. Katsayıları yorumlamak ve model varsayımlarını sınamak için.
- `aeon`: Zaman serisi. Sınıflandırma, kümeleme, tahmin ve anomali tespiti için.
- `scikit-learn`: Makine öğrenmesi. Model kurmak, ayarlamak ve değerlendirmek için.
- `pymoo`: Optimizasyon. Birbiriyle çelişen amaçlar arasında denge aramak için.

Kod çalışıyor diye analiz doğru sayılmaz. İsteminize bir denetim adımı ekleyin:

> aeon ile bu seri için bir tahmin deneyi kur. Eğitim ve test verisini zamana göre ayır. Sonucu basit bir yöntemle karşılaştır ve veri sızıntısı olabilecek adımları yaz.

### Şekiller

`scientific-visualization` şekli üretir, `critique-figures` eleştirir. İkincisi grafiklerin vektör biçiminde olup olmadığına, okunabilirliğe ve istatistiksel gösterime bakar. İkisini art arda kullanmak, çizim sırasında gözden kaçanı yakalama şansınızı artırır.

> critique-figures ile bu makaledeki şekilleri baskı boyutunda incele. Dergiye göndermeyi engelleyecek sorunları önce yaz.

### Gönderim öncesi

`check-refs` kaynakları akademik veri tabanlarıyla eşleştirir, `latex-cleanup` LaTeX dosyasında kalan taslak izlerini arar. `presubmit-checks` bu ikisini ve `critique-figures` yeteneğini kullanarak tek bir rapor hazırlar. Üçü de öncelikle LaTeX makaleleri için düşünülmüş. Word ile çalışıyorsanız bu gruptan daha az yararlanırsınız.

> presubmit-checks ile main.tex dosyasını kontrol et. Bulguları önem sırasına koy, dosyada değişiklik yapma.

## 2. Nasıl kurulur?

15 yetenek dört depodan geliyor:

| Kaynak | Yetenekler | Rehber |
|---|---|---|
| Scholar Kit | `critique-manuscript`, `critique-figures`, `check-refs`, `latex-cleanup`, `presubmit-checks` | [Oku]({{ '/scholar-kit-kullanma-rehberi/' | relative_url }}) |
| Claude Scholar | `nature-polishing`, `review-response`, `research-ideation` | [Oku]({{ '/claude-scholar-rehberi/' | relative_url }}) |
| K-Dense | `paper-lookup`, `scientific-visualization`, `statsmodels`, `aeon`, `scikit-learn`, `pymoo` | [Oku]({{ '/k-dense-bilimsel-yetenekler/' | relative_url }}) |
| PM Skills | `grammar-check` | [Oku]({{ '/grammar-check-rehberi/' | relative_url }}) |

### Claude uygulamasında

Depo bağlantılarını sohbete yapıştırıp yetenekleri paketletebilirsiniz. Adımlar [Claude yetenekleri yazısında]({{ '/akademisyenler-icin-claude-skills/' | relative_url }}) var.

### Claude Code'da

Skillink, seçtiğiniz yetenekleri tek bir listeden kurar. macOS veya Linux, Git ve Python 3.11 veya üstü gerekir. Önce depoları indirin, daha önce indirdikleriniz için `git clone` satırını atlayın:

```bash
mkdir -p ~/skillink ~/.config/skillink
git clone https://github.com/yy/skillink.git ~/skillink/skillink
git clone https://github.com/yy/scholar-kit.git ~/skillink/scholar-kit
git clone https://github.com/Galaxy-Dawn/claude-scholar.git ~/skillink/claude-scholar
git clone --filter=blob:none --sparse https://github.com/K-Dense-AI/scientific-agent-skills.git ~/skillink/scientific-agent-skills
git -C ~/skillink/scientific-agent-skills sparse-checkout add skills/paper-lookup skills/scientific-visualization skills/statsmodels skills/aeon skills/scikit-learn skills/pymoo
git clone --filter=blob:none --sparse https://github.com/phuryn/pm-skills.git ~/skillink/pm-skills
git -C ~/skillink/pm-skills sparse-checkout add pm-toolkit/skills/grammar-check
```

Ardından `~/.config/skillink/skills.toml` dosyasına şunu yazın. Bu dosya sizde zaten varsa önce yedeğini alın:

```toml
format_version = 1

[sources]
scholar = "~/skillink/scholar-kit/skills"
claude-scholar = "~/skillink/claude-scholar/skills"
kdense = "~/skillink/scientific-agent-skills/skills"
pm-toolkit = "~/skillink/pm-skills/pm-toolkit/skills"

[profiles.claude]
target = "~/.claude/skills"
include = [
  "claude-scholar/nature-polishing",
  "pm-toolkit/grammar-check",
  "scholar/critique-manuscript",
  "claude-scholar/review-response",
  "kdense/paper-lookup",
  "claude-scholar/research-ideation",
  "kdense/statsmodels",
  "kdense/aeon",
  "kdense/scikit-learn",
  "kdense/pymoo",
  "kdense/scientific-visualization",
  "scholar/critique-figures",
  "scholar/check-refs",
  "scholar/latex-cleanup",
  "scholar/presubmit-checks",
]
```

Önce deneyin, sonra kurun:

```bash
cd ~/skillink/skillink
python3 bin/install_skills.py claude --dry-run
python3 bin/install_skills.py claude
```

Claude Code'u yeniden başlatıp `/skills` yazdığınızda yetenekleri listede görmeniz gerekir. Aynı listeyi Codex, Gemini CLI, Copilot ve Pi'de kullanmak için [Skillink kurulum rehberine]({{ '/skillink-kurulum-rehberi/' | relative_url }}) bakın.

## 3. Kullanırken nelere dikkat etmeli?

- **Listeyi kısaltırken bağlantıları koruyun.** `presubmit-checks`, `check-refs`, `latex-cleanup` ve `critique-figures` yeteneklerini kullanır. Bu dördünü birlikte tutun.
- **Çıktıyı kaynağından doğrulayın.** `check-refs` bir kaynağın var olduğunu gösterebilir, cümlenizi desteklediğini göstermez.
- **Gizliliği düşünün.** Yayımlanmamış bir metni veya hakem raporunu paylaşmadan önce ortak yazarların onayını alın ve derginin kurallarına bakın.
- **Bazı yetenekler ek araç ister.** Scholar Kit ve K-Dense yeteneklerinin bir kısmı [uv](https://docs.astral.sh/uv/) ile çalışır.

## Son söz

15 yeteneği aynı gün kurmak gerekmiyor. Gönderime hazır bir makale için `check-refs`, hakemden dönmüş bir makale için `review-response`, yeni bir konu için `paper-lookup` iyi bir başlangıçtır. Birini gerçek bir işte deneyin, çıktısını kontrol edin, sonra bir sonrakini ekleyin.
