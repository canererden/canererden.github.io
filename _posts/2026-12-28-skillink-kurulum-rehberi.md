---
layout: post
lang: tr
title: "Skillink Kurulum Rehberi: Aynı Yetenekleri Codex, Gemini, Copilot ve Pi'de Kullanın"
description: Skillink ile Scholar Kit yeteneklerini bir kez indirip Codex, Gemini CLI, Copilot ve Pi'ye tek klasörden bağlamayı, güncellemeyi ve kaldırmayı adım adım anlatıyorum.
date: 2026-12-28 00:15:00 +0300
last_modified_at: 2026-12-28 00:15:00 +0300
author: Caner Erden
categories:
- Yapay Zekâ
tags:
- yapay zekâ
- akademik çalışma
- akademik yazım
keywords: Skillink, Scholar Kit, Codex skills, Gemini CLI, GitHub Copilot, Pi, agent skills, yetenek kurulumu
permalink: /skillink-kurulum-rehberi/
thumbnail: /assets/img/blog/skillink-kurulum-rehberi.webp
---

![Skillink kurulum rehberi: Scholar Kit yetenekleri ortak klasör üzerinden Codex, Gemini CLI, Copilot ve Pi'ye bağlanıyor](/assets/img/blog/skillink-kurulum-rehberi.webp){: .img-fluid .rounded .mb-4}

[Scholar Kit rehberinde]({{ '/scholar-kit-kullanma-rehberi/' | relative_url }}) akademisyenler için 13 yeteneği anlatmış, paketi Claude'a kurmuştum. Peki Codex, Gemini CLI, Copilot veya Pi de kullanıyorsanız? Her araca ayrı kopya koyarsanız bir süre sonra hangisinin güncel olduğunu karıştırırsınız.

[Skillink](https://github.com/yy/skillink) bu sorunu çözen küçük bir araç. Scholar Kit'in geliştiricisi YY Ahn'ın hazırladığı ücretsiz bir proje. Yetenekleri bir kez indirirsiniz, Skillink de onları kısayola benzeyen *sembolik bağlarla* araçlarınızın okuduğu klasöre bağlar.

## 1. Size ne kazandırır?

- **Tek kopya:** Dört araç da aynı dosyaları okur. Bir kez güncellemeniz yeter.
- **Seçme imkânı:** Yalnızca listeye yazdığınız yetenekler bağlanır.
- **Güvenli kurulum:** Aynı adda başka bir yeteneğiniz varsa Skillink üzerine yazmaz, durur.
- **Kontrollü güncelleme:** Yeni sürümü uygulamadan önce neyin değiştiğini görürsünüz.

Yalnızca Claude kullanıyorsanız Skillink'e ihtiyacınız yok. Scholar Kit rehberindeki eklenti yolu yeterli.

## 2. Neden tek klasör yetiyor?

Bu dört araç, belgelerine göre ev klasörünüzdeki `~/.agents/skills` dizinini ortak yetenek klasörü olarak okuyor:

| Araç | Belge | Yetenekleri görmek için |
|---|---|---|
| Codex | [Yetenek belgesi](https://learn.chatgpt.com/docs/build-skills) | `/skills` yazın |
| Gemini CLI | [Yetenek belgesi](https://geminicli.com/docs/cli/using-agent-skills/) | Terminalde `gemini skills list` çalıştırın |
| Copilot | [Yetenek belgesi](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | Açık CLI oturumunda `/skills reload` yazın |
| Pi | [Yetenek belgesi](https://pi.dev/docs/latest/skills) | Yeni bir oturum açın |

## 3. Kurulum

Aşağıdaki komutlar macOS ve Linux içindir. Git ve Python 3.11 veya üstü gerekir. Python sürümünüzü `python3 --version` ile öğrenebilirsiniz. Scholar Kit'in bazı yetenekleri ayrıca [uv](https://docs.astral.sh/uv/) ister.

### Adım 1: İki depoyu indirin

```bash
mkdir -p ~/skillink ~/.config/skillink
git clone https://github.com/yy/skillink.git ~/skillink/skillink
git clone https://github.com/yy/scholar-kit.git ~/skillink/scholar-kit
```

### Adım 2: Yeteneklerinizi seçin

`~/.config/skillink/skills.toml` adında bir metin dosyası oluşturun ve içine şunu yazın:

```toml
format_version = 1

[sources]
scholar = "~/skillink/scholar-kit/skills"

[profiles.ortak]
target = "~/.agents/skills"
include = [
  "scholar/openalex",
  "scholar/doi-bibtex",
  "scholar/check-refs",
  "scholar/verify-math",
]
```

`sources` yeteneklerin nereden geleceğini, `target` nereye bağlanacağını, `include` ise hangilerini istediğinizi belirtir. Dört yetenekle başlayıp listeyi zamanla uzatabilirsiniz. Ben 13'ünü birden ekledim.

Hepsini tek satırda seçen `"scholar/*"` yazımı da var. Bunu önermiyorum, çünkü depoya sonradan eklenen bir yetenek siz incelemeden listeye girer.

### Adım 3: Önce deneyin, sonra kurun

```bash
cd ~/skillink/skillink
python3 bin/install_skills.py ortak --dry-run
python3 bin/install_skills.py ortak
python3 bin/install_skills.py ortak --check
```

İlk komut yalnızca ne yapacağını gösterir. İkincisi bağlantıları kurar, üçüncüsü sonucu doğrular. Son satırda `0 changes` görüyorsanız kurulum tamamdır.

![Skillink kurulum çıktısı: dört yetenek bağlanıyor, ardından doğrulama 0 değişiklik bildiriyor](/assets/img/blog/skillink-kurulum-ciktisi.webp){: .img-fluid .rounded .mb-4}

### Adım 4: Araçlarınızı yeniden başlatın

Açık oturumları kapatıp yeniden açın ve kısa bir istekle deneyin:

> verify-math yeteneğiyle sqrt(x^2) = x eşitliğini önce varsayımsız, sonra x pozitifken kontrol et.

İlkinde karşı örnek, ikincisinde onay görmeniz gerekir.

## 4. Güncelleme

```bash
cd ~/skillink/skillink
python3 bin/update_sources.py --diff
python3 bin/update_sources.py --apply
```

İlk komut gelen değişiklikleri gösterir, ikincisi uygular. Yetenekler bilgisayarınızda betik çalıştırabildiği için aradaki okuma adımını atlamayın. Bu komutlar Scholar Kit'i günceller. Skillink'in kendisi için aynı klasörde `git pull` çalıştırın.

## 5. Yetenek eklemek veya çıkarmak

`skills.toml` dosyasındaki listeye satır ekleyin ya da satırı silin, sonra kurulum komutunu yeniden çalıştırın:

```bash
python3 bin/install_skills.py ortak
```

Listeden sildiğiniz yeteneğin yalnızca bağlantısı kalkar. İndirdiğiniz dosyalar yerinde kalır.

## 6. Sorun çıkarsa

- **`conflicts with an unmanaged entry`:** `~/.agents/skills` içinde aynı adda bir yeteneğiniz var. Onu taşıyın ya da listeden ilgili satırı silin.
- **`No module named 'tomllib'`:** Python sürümünüz 3.11'den eski.
- **Yetenekler birden kayboldu:** `~/skillink` klasörünü taşımış veya silmiş olabilirsiniz. Bağlantılar oradaki dosyaları gösterir.
- **Yetenekler çift görünüyor:** Aynı yeteneği hem eklenti hem Skillink ile kurmuşsunuzdur. Birini kaldırın.

## Son söz

Geliştiricisi Skillink'i erken bir prototip olarak tanımlıyor, bu yüzden her kurulumdan önce `--dry-run` çalıştırmayı alışkanlık edinin. Kendi yazdığınız yetenekleri de ayrı bir klasörde toplayıp `sources` bölümüne ekleyebilirsiniz. Asıl rahatlığı o zaman göreceksiniz: İyi tarif ettiğiniz bir iş, kullandığınız dört araçta da aynı talimatla yapılır.
