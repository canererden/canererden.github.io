---
layout: page
permalink: /publications/
title: Yayınlar
description: Dr. Caner Erden'in hakemli dergilerde yayımlanan makaleleri, konferans bildirileri ve akademik yayınları.
nav: true
nav_order: 1
---
<!-- _pages/publications.md -->

{% include section_nav.html current='publications' %}

<div class="publications">
  <div class="publication-toolbar" aria-label="Yayın filtreleri">
    <label class="publication-search">
      <span>Başlığa göre ara</span>
      <input id="publication-search" type="search" placeholder="Makale başlığı..." autocomplete="off">
    </label>
    <label>
      <span>Yıl</span>
      <select id="publication-year">
        <option value="">Tüm yıllar</option>
      </select>
    </label>
    <label>
      <span>Yayın türü</span>
      <select id="publication-type">
        <option value="">Tüm türler</option>
        <option value="article">Makale</option>
        <option value="inproceedings">Konferans bildirisi</option>
        <option value="misc">Preprint / Diğer</option>
        <option value="book">Kitap</option>
        <option value="incollection">Kitap bölümü</option>
      </select>
    </label>
    <label>
      <span>Araştırma alanı</span>
      <select id="publication-area">
        <option value="">Tüm alanlar</option>
      </select>
    </label>
  </div>
  <p id="publication-results" class="publication-results" role="status" aria-live="polite"></p>

  <section id="featured-publications" class="featured-publications" aria-labelledby="featured-heading">
    <h2 id="featured-heading" class="publication-section-heading">Öne çıkan yayınlar</h2>
  </section>

  <div class="publication-list">
    {% bibliography -f papers -q @* %}
  </div>
</div>
<script src="{{ '/assets/js/publications.js' | relative_url }}" defer></script>
