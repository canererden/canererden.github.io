(() => {
  const input = document.getElementById('blog-tag-filter');
  const list = document.getElementById('blog-tag-index');
  const details = document.getElementById('blog-all-tags-details');
  const status = document.getElementById('blog-tag-filter-status');
  const emptyState = document.getElementById('blog-tag-filter-empty');

  if (
    !(input instanceof HTMLInputElement) ||
    !(list instanceof HTMLElement) ||
    !(details instanceof HTMLDetailsElement) ||
    !(status instanceof HTMLElement) ||
    !(emptyState instanceof HTMLElement)
  ) {
    return;
  }

  const tags = Array.from(list.querySelectorAll('.blog-all-tags__item'));
  const normalize = (value) => value
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/ı/g, 'i')
    .toLowerCase()
    .trim();

  input.addEventListener('input', () => {
    const query = normalize(input.value);
    let visibleCount = 0;
    details.open = query.length > 0;

    tags.forEach((tag) => {
      const matches = normalize(tag.dataset.tag || tag.textContent || '').includes(query);
      tag.hidden = !matches;
      if (matches) {
        visibleCount += 1;
      }
    });

    const countLabel = visibleCount === 1 ? input.dataset.countSingular : input.dataset.countPlural;
    status.textContent = `${visibleCount} ${countLabel} ${input.dataset.resultSuffix || ''}`.trim();
    emptyState.textContent = input.dataset.noResults || '';
    emptyState.hidden = visibleCount > 0;
  });
})();
