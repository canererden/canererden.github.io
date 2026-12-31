---
layout: post
lang: tr
title: "Akademisyenler için Kullanışlı Claude Yetenekleri (Skills)"
description: "Claude yeteneklerini (skills) akademik çalışma için nasıl kurup kullandığımı anlatıyorum: GitHub'dan kurulum, örnek istemler ve çıktıyı denetleme yolları."
date: 2026-12-27 10:00:00 +0300
last_modified_at: 2026-12-28 00:55:00 +0300
author: Caner Erden
categories:
- Yapay Zekâ
tags:
- Claude
- literatür taraması
- akademik yazım
keywords: Claude skills, Claude yetenekleri, Claude Code, akademik yapay zekâ, literatür taraması, kaynakça kontrolü, OpenAlex, veri sızıntısı, iddia denetimi, yetenek kurulumu, grammar-check, Skillink
permalink: /akademisyenler-icin-claude-skills/
thumbnail: /assets/img/blog/akademisyenler-icin-claude-skills.webp
---

![Akademisyenler için kullanışlı Claude yetenekleri](/assets/img/blog/akademisyenler-icin-claude-skills.webp){: .img-fluid .rounded .mb-4}

Bir *yetenek* (skill), belirli bir işin nasıl yapılacağını Claude'a anlatan ve tekrar tekrar kullanılabilen bir talimat paketidir. Pakete örnekler ve gerektiğinde çalıştırılacak betikler de eklenebilir. Böylece aynı işi her seferinde baştan anlatmak yerine, bir kez iyi tarif edip sonraki çalışmalarda aynı standartla tekrarlayabilirsiniz.

Aşağıdaki seçkide tek tek yeteneklerle bunları bir arada sunan koleksiyonları birlikte ele aldım. Çoğunu hem Claude uygulamasında hem de **Claude Code** içinde kullanabilirsiniz. Önce bunları nasıl kurduğumu ve çağırdığımı, sonra çıktılarını nasıl denetlediğimi anlatıyorum.

"Kullanışlı" derken üç ölçütü esas aldım:

1. Bu işi ne sıklıkla tekrarlıyorum?
2. Bir hata yapıldığında onu fark edebilir miyim?
3. Çıktıyı hangi belgeye veya veriye dayanarak kontrol edebilirim?

| Yapmak istediğim iş | İlk bakacağım seçenek | Kontrol edeceğim çıktı |
|---|---|---|
| Literatür taramasını genişletmek | [Scholar Kit](https://github.com/yy/scholar-kit) içindeki `openalex` | Sorgu, filtreler ve aday yayın listesi |
| Kaynakçayı düzenlemek | Scholar Kit içindeki `doi-bibtex` ve `check-refs` | Yayın kaydıyla eşleşmeyen künyeler |
| Bilimsel analiz için uygun araçları seçmek | [K-Dense Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | İnceleyip yeniden çalıştırabileceğim analiz kodu |
| Deneylerle makale taslağını birlikte takip etmek | [Claude Scholar](https://github.com/Galaxy-Dawn/claude-scholar) | Deney kaydı, sonuç tablosu ve metin arasındaki tutarlılık |
| Metnin dilini düzeltmek | [PM Skills](https://github.com/phuryn/pm-skills) içindeki `grammar-check` | Önerilerin iddiayı değiştirip değiştirmediği |

## Önce kurulum: GitHub bağlantısından `/` menüsüne

Yetenekler GitHub'da duran klasörlerdir. Onları kurmak için terminal bilmeniz gerekmiyor. Ben kurulumu doğrudan Claude'la sohbet ederek yaptım ve dört adım sürdü:

![Dört adımda kurulum: bağlantıyı verin, inceletip paketletin, kartı kabul edin, eğik çizgi ile çağırın](/assets/img/blog/claude-skills-kurulum-akisi.webp){: .img-fluid .rounded .mb-4}

**Adım 1: Bağlantıyı verin.** Kurmak istediğiniz deponun adresini sohbete yapıştırın. Benim ilk mesajım tek satırdı: "https://github.com/yy/scholar-kit bunu kuralım". Siz daha açık yazabilirsiniz:

> https://github.com/yy/scholar-kit deposunu incele. İçinde hangi yetenekler var, betikleri ne yapıyor, verim nereye gidiyor? Sorun yoksa içeriğini değiştirmeden tek bir eklenti dosyası olarak paketle ve bana gönder.

**Adım 2: İnceleme sonucunu okuyun.** Bir yetenek bilgisayarda betik çalıştırabilir. Bu yüzden Claude'un ne bulduğunu okumadan kurmayın. Büyük koleksiyonlarda hepsini de istemeyin. K-Dense'te 177 yetenek var, ben 14 tanesini aldım. İstemek için şu cümle yeterli:

> Bu koleksiyondan yalnızca zaman serisi, optimizasyon ve makine öğrenmesiyle ilgili yetenekleri seç. Bende zaten olanlarla çakışanları alma.

**Adım 3: Kartı kabul edin.** Claude sohbete `.plugin` uzantılı bir dosya gönderir. Dosyanın kartını açıp eklentiyi kabul edin. Tek dosyalık küçük yeteneklerde eklenti yerine kaydetme düğmesi olan bir kart çıkar. `grammar-check` yeteneğini böyle ekledim ve kaydetmeden önce akademik metne uyarlattım.

**Adım 4: Yeni bir sohbet açın ve `/` yazın.** Yeteneğin adını yazmaya başlayınca listede görünür. Örneğin `/gram` yazınca `grammar-check` çıkar.

### "Kurdum ama listede çıkmıyor"

Bu sorunu ben de yaşadım. `grammar-check` yeteneğini kurduğumu sanıyordum, fakat Claude'da `/gram` yazınca hiçbir şey çıkmadı. Nedeni basitti: Her uygulama yetenekleri başka bir yerde arıyor. Ben yeteneği başka araçların klasörüne kurmuştum.

| Nerede kullanacaksınız? | Yetenek nerede durmalı? | Nasıl eklenir? |
|---|---|---|
| Claude uygulaması | Claude hesabınızda | Sohbetteki eklenti veya yetenek kartıyla |
| Claude Code | `~/.claude/skills` klasöründe | [Skillink]({{ '/skillink-kurulum-rehberi/' | relative_url }}) ile ya da eklenti komutuyla |
| Codex, Gemini CLI, Copilot, Pi | `~/.agents/skills` klasöründe | [Skillink]({{ '/skillink-kurulum-rehberi/' | relative_url }}) ile |

Yalnızca Claude uygulamasını kullanıyorsanız ilk satır size yeter. Birden fazla araç kullanıyorsanız Skillink aynı yetenekleri tek yerden hepsine bağlar.

## Kurduktan sonra nasıl kullanıyorum?

İki yol var. İkisi de aynı sonucu verir.

**Adıyla çağırmak.** Hangi yeteneği istediğinizi biliyorsanız en kesin yol budur:

> /grammar-check Aşağıdaki özeti incele. Amaç: hakemli bir dergi makalesi. Metni yeniden yazma, yalnızca hataları listele.

**Günlük dille istemek.** Adını hatırlamıyorsanız işi tarif edin. Claude, yeteneklerin açıklamalarına bakıp uygun olanı seçer:

> Bu makaledeki kaynakların gerçekten var olup olmadığını kontrol et.

Yanıtın başında hangi yeteneği kullandığını yazmasını isteyebilirsiniz. Böylece beklediğiniz yetenek devreye girmediyse hemen fark edersiniz.

### Bir makale için önerdiğim sıra

| Sıra | İş | Yetenek |
|---|---|---|
| 1 | Araştırma sorusunu netleştirmek | `research-ideation` |
| 2 | Makale aramak | `openalex` veya `paper-lookup` |
| 3 | Sonuçları çözümlemek | `results-analysis` |
| 4 | İddiaları denetlemek | `paper-self-review` |
| 5 | Dili düzeltmek | `grammar-check` |
| 6 | Kaynakları doğrulamak | `check-refs` |
| 7 | Göndermeden önce son kontrol | `presubmit-checks` |
| 8 | Hakeme yanıt yazmak | `review-response` |

Hepsini tek mesajda istemeyin. Her adımın çıktısını okuyup onayladıktan sonra bir sonrakine geçin. Dil düzeltmesinin iddia denetiminden sonra gelmesi de bilinçli bir tercih: Çıkaracağınız bir cümlenin dilini düzeltmek zaman kaybıdır.

### İki küçük uyarı

- **İnternet izni:** `openalex`, `check-refs` ve `doi-bibtex` akademik sitelere bağlanır. Claude "bu adrese erişemiyorum" derse Settings > Capabilities bölümünden izin vermeniz gerekir. Adres listesi [Scholar Kit rehberinde]({{ '/scholar-kit-kullanma-rehberi/' | relative_url }}).
- **Güncelleme:** Claude'a paketlettiğiniz eklenti, o günkü sürümde kalır. Yenilemek için aynı bağlantıyı tekrar verip güncel paketi isteyin.

Kurulum bu kadar. Aşağıdaki dört bölümde asıl önemli kısma, yani çıktıyı nasıl denetleyeceğinize geçiyorum.

## 1. Literatür taramasında önce kaçırdığınız makaleyi arayın

Bir tarama sorgusunun işe yarayıp yaramadığını anlamak için küçük bir deneme öneriyorum. Konunuzla doğrudan ilgili olduğunu bildiğiniz birkaç makaleyi kenara ayırın. Ardından Scholar Kit'in `openalex` yeteneğiyle taramayı yapın. Bildiğiniz çalışmalar sonuçlara girdi mi?

Örneğin kestirimci bakım alanında yeni makinelere genelleme üzerine çalışıyorsanız yalnızca *predictive maintenance* ve *generalization* ifadelerini kullanmış olabilirsiniz. Kenara ayırdığınız makalelerden birinin başlığında ise *cross-machine fault diagnosis* geçiyordur. O makalenin neden dışarıda kaldığını incelemek, arama stratejinizi geliştirmenin en iyi yollarından biridir.

Claude'a bu iş için şöyle bir talimat veriyorum:

> Her sorguyu, uyguladığın filtreleri ve arama tarihini kaydet. Verdiğim yayınlardan hangilerinin sonuçlarda yer aldığını göster. Bulamadıkların için başlıkla ayrı bir arama yap. Dışarıda kalma nedenini belirleyemiyorsan bunu açıkça yaz.

## 2. Kaynakça kontrolünü iki aşamada yapın

**Birinci aşama künyelerin doğruluğudur.** `doi-bibtex` ile DOI üzerinden BibTeX kaydı alabilir, `check-refs` ile LaTeX makalenizdeki veya Markdown okuma listenizdeki kaynakları akademik veri tabanlarıyla karşılaştırabilirsiniz. Özellikle birden fazla yazarın aynı kaynakça dosyasını düzenlediği projelerde ilk bakacağım araçlar bunlar olurdu.

**İkinci aşama, atfın içeriğe uygunluğudur** ve biraz daha zahmetlidir. Diyelim ki bir makaleye dayanarak "Önerilen yöntem farklı fabrikalarda doğrulanmıştır" diye yazdınız. Kaynağı açınca deneylerin tek bir fabrikadaki üç üretim hattında yürütüldüğünü görüyorsunuz. Yazarlar, başlık, dergi ve DOI doğru; ama atıf yaptığınız cümle yine de hatalı. Hiçbir künye denetimi bu hatayı yakalamaz.

## 3. Analiz kodunu incelerken önce veri bölme adımına bakın

K-Dense'in koleksiyonu çok sayıda bilimsel alana yayılıyor. Makine öğrenmesiyle çalışan bir araştırmacı olarak buradaki araçları seçerken ilk sorum şu olurdu: Üretilen kod, deney tasarımını ne kadar görünür kılıyor?

Kestirimci bakım örneğine dönelim. Aynı veri setinde iki ayrı araştırma sorusu sorabiliriz:

| Araştırma sorusu | Uygun bir ilk doğrulama tasarımı |
|---|---|
| Mevcut makinelerde gelecek haftaki arızaları öngörebiliyor muyuz? | Eğitim ve test dönemlerini zamana göre ayırın. Özelliklerin tahmin anında erişilebilir olduğunu kontrol edin. |
| Model yeni bir makinede nasıl çalışıyor? | Makine kimliğine göre gruplandırın. Test makinelerinin eğitimde yer almadığını doğrulayın. |

İkinci soruyu çalışıyorsam Claude'dan önce küçük bir kontrol kodu isterim: Her katlamada eğitim ve test kümelerindeki benzersiz makine sayılarını ve iki kümede ortak olan makine kimliklerini raporlasın; ortak kimlik varsa eğitimi durdursun.

Bu kontrolün kapsamı sınırlıdır. Örneğin ölçekleyicinin bütün veri üzerinde eğitilip eğitilmediğini ayrıca incelemek gerekir. Tek bir kontrolü geçince deneyin tamamını güvenilir kabul etmek, sık yapılan bir hatadır.

## 4. Makaleyi yazarken sonuç tablosundan uzaklaşmayın

Bir çalışmada sonuç tablosuyla tartışma bölümünü birlikte gözden geçirmeyi özellikle faydalı buluyorum. Örneğin taslakta şu cümle geçsin:

> Önerilen model, tüm veri setlerinde rakip yöntemlerden daha başarılıdır.

Claude'a bu cümleyi akademik İngilizceye çevirmeden önce şu görevi verirdim:

> Tabloda her veri seti için önerilen modeli en güçlü alternatifle karşılaştır. Her metrikte hangi yönün daha iyi olduğunu tablo açıklamasından kontrol et. Eşitlikleri, eksik sonuçları ve iddiayla çelişen satırları ayrı göster. Metrik yönü belirsizse karşılaştırmayı durdur.

Burada en çok merak ettiğim çıktı, "tüm" kelimesini kullanmama engel olacak tek bir satırın bulunup bulunmadığıdır. Ayrıca ortalamalar arasındaki küçük bir farkı "istatistiksel olarak anlamlı" diye yorumlamak için tabloda hangi modelin önde olduğunu bilmek yetmez; uygun bir test ve belirsizlik ölçüsü gerekir.

## İlk yazacağım yetenek: İddia denetimi

Yukarıdaki dört örneğin ortak noktası, metindeki iddianın elimizdeki kanıttan daha geniş olabilmesi. Bu yüzden kendi yeteneklerim arasında ilk yazacağım, makaledeki iddiaları yöntem bölümü ve sonuç tablolarıyla karşılaştıran bir denetim talimatı olurdu:

```markdown
---
name: iddia-denetimi
description: Makaledeki genelleme ve performans iddialarını yöntem bölümü ve sonuç tablolarıyla karşılaştırır.
---

Yalnızca paylaşılan taslağı, deney kayıtlarını ve tabloları kullan.
Metni değiştirme. Eksik kanıtları tahmin ederek tamamlama.

1. Özet ve sonuç bölümündeki sınanabilir iddiaları aynen al.
2. Her iddianın hangi veri, grup, zaman aralığı ve metrik için
   geçerli olduğunu belirle.
3. Genelleme iddialarında test kümesinin nasıl oluşturulduğunu bul.
   Performans iddialarında karşılaştırılan yöntemleri ve metriğin
   hangi yönde iyileştiğini kontrol et.
4. Her iddia için ilgili bölüm, tablo ve varsa satırı göster.
5. Kararını yaz ve tek cümleyle gerekçelendir.
   Destekleniyor / Kısmen destekleniyor / Çelişiyor / Doğrulanamıyor
6. Kanıtın izin verdiği en dar ifadeyi öner.
   Kanıt yoksa yazara yöneltilecek soruyu yaz.
```

Claude Code'da bu metni proje klasörünüzde `.claude/skills/iddia-denetimi/SKILL.md` adıyla kaydettiğinizde yetenek o projede kullanılabilir hâle gelir.

Bu talimatı ilk kez denerken yazının başındaki kestirimci bakım örneğini kullanırdım. Yöntem bölümünde yalnızca "veri rastgele ayrıldı" yazıyorsa beklediğim karar **Doğrulanamıyor** olur; çünkü makine kimliklerinin iki kümeye de girip girmediğini henüz bilmiyoruz. Yazara yöneltilecek doğru soru da bellidir: *"Aynı makineye ait ölçümler hem eğitim hem test kümesinde yer aldı mı?"*

## Son söz

Yetenekler işi hızlandırır; ancak asıl kazanç, her seferinde aynı kontrolleri unutmadan uygulayabilmektir. Bir yeteneği değerlendirirken "ne kadar şey üretiyor?" sorusundan çok "ürettiğini neye dayanarak kontrol edebiliyorum?" sorusunu sormayı öneriyorum. Kendi alanınızda en sık tekrarladığınız ve hatasını en geç fark ettiğiniz işi seçip ilk yeteneğinizi oradan başlatabilirsiniz.

Akademik çalışmalarda yapay zekâ kullanımına dair daha kapsamlı bir kurulum rehberi için [2026'da Akademik Çalışmalar için Kişisel Yapay Zekâ Araştırma Ortamı]({{ '/2026-yapay-zeka-modelleri-akademik-calisma/' | relative_url }}) yazıma göz atabilirsiniz.

Bu yazıda geçen yeteneklerin ayrıntılı rehberleri:

- [Scholar Kit: kaynakça, LaTeX ve gönderim için 13 yetenek]({{ '/scholar-kit-kullanma-rehberi/' | relative_url }})
- [K-Dense: veri bilimi için 14 yetenek]({{ '/k-dense-bilimsel-yetenekler/' | relative_url }})
- [Claude Scholar: fikirden hakem yanıtına 12 yetenek]({{ '/claude-scholar-rehberi/' | relative_url }})
- [grammar-check: metni yeniden yazdırmadan düzeltmek]({{ '/grammar-check-rehberi/' | relative_url }})
- [Skillink: yetenekleri birden fazla araca bağlamak]({{ '/skillink-kurulum-rehberi/' | relative_url }})
- [Akademik çalışmalar için 15 Claude yeteneği]({{ '/akademik-calisma-icin-15-yetenek/' | relative_url }})
