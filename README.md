# About
<!-- ALL-CONTRIBUTORS-BADGE:START - Do not remove or modify this section -->
[maintainers]: https://img.shields.io/badge/maintainers-4-success.svg 'Number of maintainers'
<!-- ALL-CONTRIBUTORS-BADGE:END -->
Welcome to my homepage!

This website is powered by [Jekyll](https://jekyllrb.com/) and uses [al-folio](https://github.com/alshedivat/al-folio), a simple, clean, and responsive Jekyll theme for academics. Here, you can find information about my research, projects, and interests. I will also be sharing my thoughts and ideas through blog posts and other content.

If you have any questions or comments, please feel free to contact me [cerden@subu.edu.tr]

## Blog veya haber ekleme

GitHub'da bu deponun `_posts` klasöründe **Add file → Create new file**
seçin. Dosya adını `YYYY-AA-GG-kisa-ad.md` biçiminde yazın. Örneğin
haber için:

```markdown
---
layout: post
lang: tr
title: "Haberin başlığı"
description: "Haberin bir cümlelik özeti."
date: 2026-12-20 10:00:00 +0300
categories:
  - Haberler
---

Haberin metni burada yer alır.
```

Normal blog yazısında `Haberler` yerine uygun bir kategori yazın. İsteğe bağlı
`tags` ve `thumbnail: /assets/img/...` eklenebilir; görselsiz yazılara otomatik
kapak uygulanır. **Commit changes** ile `main` dalına kaydedildiğinde GitHub
Actions siteyi oluşturur ve kontroller başarılıysa yayımlar. Sonucu deponun
**Actions** sekmesinden izleyin. Tarihi gelecekteki yazılar o tarihe kadar
görünmeyebilir.
