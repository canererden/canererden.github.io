(() => {
  const input = document.getElementById('news-search-input');
  const list = document.getElementById('news-archive-list');
  const status = document.getElementById('news-search-status');
  const emptyState = document.getElementById('news-search-empty');

  if (
    !(input instanceof HTMLInputElement) ||
    !(list instanceof HTMLElement) ||
    !(status instanceof HTMLElement) ||
    !(emptyState instanceof HTMLElement)
  ) {
    return;
  }

  const items = Array.from(list.querySelectorAll('.news-archive__item'));
  const normalize = (value) => value
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/ı/g, 'i')
    .toLowerCase()
    .trim();

  input.addEventListener('input', () => {
    const terms = normalize(input.value).split(/\s+/).filter(Boolean);
    let visibleCount = 0;

    items.forEach((item) => {
      const text = normalize(item.dataset.newsSearch || item.textContent || '');
      const matches = terms.every((term) => text.includes(term));
      item.hidden = !matches;
      if (matches) {
        visibleCount += 1;
      }
    });

    const countLabel = visibleCount === 1 ? input.dataset.resultSingular : input.dataset.resultPlural;
    status.textContent = `${visibleCount} ${countLabel}.`;
    emptyState.textContent = input.dataset.noResults || '';
    emptyState.hidden = visibleCount > 0;
  });
})();
