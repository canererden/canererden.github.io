document.addEventListener("DOMContentLoaded", () => {
  const pageText = document.documentElement.lang === "en"
    ? { results: "publications", noResults: "No publications match these filters.", copy: "Copied", copyBibtex: "Copy failed" }
    : { results: "yayın", noResults: "Bu filtrelerle eşleşen yayın bulunamadı.", copy: "Kopyalandı", copyBibtex: "Kopyalama başarısız" };

  const publicationCards = Array.from(document.querySelectorAll(".publication-list .publication-card"));
  const searchInput = document.getElementById("publication-search");
  const yearSelect = document.getElementById("publication-year");
  const typeSelect = document.getElementById("publication-type");
  const areaSelect = document.getElementById("publication-area");
  const results = document.getElementById("publication-results");
  const featuredSection = document.getElementById("featured-publications");
  const isEnglish = document.documentElement.lang === "en";

  const categoryRules = [
    [/earthquake|seismic|liquefaction|slope stability|geotech|soil|structural|civil/i, isEnglish ? "Civil & Geotechnical Engineering" : "İnşaat ve Jeoteknik"],
    [/machine learning|deep learning|artificial intelligence|neural|lstm|lime|shap|anfis|xgboost/i, isEnglish ? "Artificial Intelligence" : "Yapay Zeka"],
    [/air quality|pm10|pollution|environment|forest|wildfire|climate/i, isEnglish ? "Environment & Climate" : "Çevre ve İklim"],
    [/welding|manufacturing|industrial|production|optimization/i, isEnglish ? "Manufacturing & Industry" : "Üretim ve Endüstri"],
    [/transport|tourism|water|pipeline|traffic/i, isEnglish ? "Infrastructure & Transportation" : "Altyapı ve Ulaşım"],
    [/computer vision|text-to-video|language|computation/i, isEnglish ? "Computer Science" : "Bilgisayar Bilimleri"]
  ];

  function inferArea(card) {
    const explicit = card.dataset.area?.trim();
    if (explicit && explicit !== "Genel") return explicit;
    const haystack = `${card.dataset.title} ${card.dataset.keywords}`;
    const match = categoryRules.find(([pattern]) => pattern.test(haystack));
    return match ? match[1] : (isEnglish ? "Other" : "Diğer");
  }

  function normalizeText(value) {
    return (value || "").toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }

  publicationCards.forEach((card) => {
    card.dataset.inferredArea = inferArea(card);
  });

  const years = [...new Set(publicationCards.map((card) => card.dataset.year).filter(Boolean))]
    .sort((a, b) => Number(b) - Number(a));
  years.forEach((year) => {
    const option = document.createElement("option");
    option.value = year;
    option.textContent = year;
    yearSelect.appendChild(option);
  });

  const areas = [...new Set(publicationCards.map((card) => card.dataset.inferredArea).filter(Boolean))]
    .sort((a, b) => a.localeCompare(b, isEnglish ? "en" : "tr"));
  areas.forEach((area) => {
    const option = document.createElement("option");
    option.value = area;
    option.textContent = area;
    areaSelect.appendChild(option);
  });

  function matches(card) {
    const search = normalizeText(searchInput.value);
    const title = normalizeText(card.dataset.title);
    const year = yearSelect.value;
    const type = typeSelect.value;
    const area = areaSelect.value;
    return (!search || title.includes(search))
      && (!year || card.dataset.year === year)
      && (!type || card.dataset.type === type)
      && (!area || card.dataset.inferredArea === area);
  }

  function updateYearHeadings() {
    document.querySelectorAll(".publication-list h2.year").forEach((heading) => {
      let sibling = heading.nextElementSibling;
      let visible = false;
      while (sibling && !sibling.classList.contains("year")) {
        if (sibling.matches("ol.bibliography")) {
          visible = visible || Array.from(sibling.querySelectorAll(":scope > li")).some((li) =>
            li.querySelector(".publication-card") && !li.classList.contains("pub-hidden")
          );
        }
        sibling = sibling.nextElementSibling;
      }
      heading.classList.toggle("pub-hidden", !visible);
    });
  }

  function applyFilters() {
    let visibleCount = 0;
    publicationCards.forEach((card) => {
      const item = card.closest("li");
      const visible = matches(card);
      if (item) item.classList.toggle("pub-hidden", !visible);
      if (visible) visibleCount += 1;
    });
    featuredSection.querySelectorAll(".featured-publication-card").forEach((card) => {
      card.classList.toggle("pub-hidden", !matches(card));
    });
    updateYearHeadings();
    results.textContent = visibleCount
      ? `${visibleCount} ${pageText.results}`
      : pageText.noResults;
  }

  [searchInput, yearSelect, typeSelect, areaSelect].forEach((control) => {
    control.addEventListener(control === searchInput ? "input" : "change", applyFilters);
  });

  publicationCards.forEach((card) => {
    if (card.dataset.selected !== "true") return;
    const clone = card.cloneNode(true);
    clone.classList.add("featured-publication-card");
    featuredSection.appendChild(clone);
  });

  const featuredCards = featuredSection.querySelectorAll(".featured-publication-card");
  if (!featuredCards.length) featuredSection.classList.add("pub-hidden");

  async function copyText(text, button) {
    try {
      await navigator.clipboard.writeText(text);
    } catch (_) {
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.style.position = "fixed";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      const ok = document.execCommand("copy");
      textarea.remove();
      if (!ok) throw new Error(pageText.copyBibtex);
    }
    const original = button.innerHTML;
    button.innerHTML = `<i class="fas fa-check"></i> ${pageText.copy}`;
    setTimeout(() => { button.innerHTML = original; }, 1600);
  }

  function normalizeDoi(value) {
    return (value || "").replace(/^https?:\/\/(?:dx\.)?doi\.org\//i, "").replace(/[.)\s]+$/, "").trim();
  }

  function formatIeee(card) {
    const authorText = card.querySelector(".author")?.innerText.replace(/\s+/g, " ").trim() || "";
    const title = card.dataset.title;
    const periodical = card.querySelector(".periodical")?.innerText.replace(/\s+/g, " ").trim() || "";
    const structuredData = card.querySelector('script[type="application/ld+json"]')?.textContent || "";
    const doiMatch = structuredData.match(/"@id"\s*:\s*"https?:\/\/doi\.org\/([^"]+)"/i);
    const doi = normalizeDoi(doiMatch?.[1] || "");
    return `${authorText}, "${title}," ${periodical}${doi ? `, doi: ${doi}` : "."}`;
  }

  document.querySelectorAll(".publication-card").forEach((card) => {
    const ieee = card.querySelector(".ieee-citation");
    if (ieee) ieee.textContent = formatIeee(card);
  });

  document.querySelectorAll(".copy-citation").forEach((button) => {
    button.addEventListener("click", () => {
      const card = button.closest(".publication-card");
      let text = "";
      if (button.dataset.citationFormat === "apa") {
        text = card.querySelector(".apa-citation")?.innerText.trim() || "";
      } else if (button.dataset.citationFormat === "ieee") {
        text = card.querySelector(".ieee-citation")?.innerText.trim() || "";
      } else {
        text = card.querySelector(".bib-bibtex-block")?.innerText.trim() || "";
      }
      copyText(text, button).catch(() => {
        button.textContent = pageText.copyBibtex;
      });
    });
  });

  applyFilters();
});
