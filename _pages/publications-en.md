---
layout: page
permalink: /en/publications/
title: Publications
description: Peer-reviewed journal articles, conference proceedings, and academic publications by Dr. Caner Erden.
nav_en: true
nav_order: 1
---
<!-- _pages/publications-en.md -->

{% include section_nav.html current='publications' %}

<div class="publications">
  <div class="publication-toolbar" aria-label="Publication filters">
    <label class="publication-search">
      <span>Search by title</span>
      <input id="publication-search" type="search" placeholder="Article title..." autocomplete="off">
    </label>
    <label>
      <span>Year</span>
      <select id="publication-year"><option value="">All years</option></select>
    </label>
    <label>
      <span>Publication type</span>
      <select id="publication-type">
        <option value="">All types</option>
        <option value="article">Journal article</option>
        <option value="inproceedings">Conference paper</option>
        <option value="misc">Preprint / Other</option>
        <option value="book">Book</option>
        <option value="incollection">Book chapter</option>
      </select>
    </label>
    <label>
      <span>Research area</span>
      <select id="publication-area"><option value="">All areas</option></select>
    </label>
  </div>
  <p id="publication-results" class="publication-results" role="status" aria-live="polite"></p>
  <section id="featured-publications" class="featured-publications" aria-labelledby="featured-heading">
    <h2 id="featured-heading" class="publication-section-heading">Featured publications</h2>
  </section>
  <div class="publication-list">
    {% bibliography -f papers -q @* %}
  </div>
</div>
<script src="{{ '/assets/js/publications.js' | relative_url }}" defer></script>
