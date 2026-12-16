(() => {
  const input = document.getElementById('blog-search-input');
  const clearButton = document.getElementById('blog-search-clear');
  const initialGrid = document.getElementById('blog-post-grid');
  const resultsGrid = document.getElementById('blog-search-results');
  const searchIndex = document.getElementById('blog-search-index');
  const pagination = document.getElementById('blog-pagination');
  const status = document.getElementById('blog-search-status');
  const emptyState = document.getElementById('blog-search-empty');

  if (
    !(input instanceof HTMLInputElement) ||
    !(clearButton instanceof HTMLButtonElement) ||
    !(initialGrid instanceof HTMLElement) ||
    !(resultsGrid instanceof HTMLElement) ||
    !(searchIndex instanceof HTMLTemplateElement) ||
    !(pagination instanceof HTMLElement) ||
    !(status instanceof HTMLElement) ||
    !(emptyState instanceof HTMLElement)
  ) {
    return;
  }

  const cards = Array.from(searchIndex.content.querySelectorAll('.entry-card'));
  const normalize = (value) => value
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/ı/g, 'i')
    .toLowerCase()
    .trim();

  const updateResults = () => {
    const query = normalize(input.value);
    const searching = query.length > 0;
    clearButton.hidden = !searching;
    initialGrid.hidden = searching;
    resultsGrid.hidden = !searching;
    pagination.hidden = searching;
    emptyState.hidden = true;

    if (!searching) {
      resultsGrid.replaceChildren();
      status.textContent = `${cards.length} ${input.dataset.totalSuffix}.`;
      return;
    }

    const terms = query.split(/\s+/);
    const matches = cards.filter((card) => {
      const searchableText = normalize(card.dataset.search || card.textContent || '');
      return terms.every((term) => searchableText.includes(term));
    });
    const fragment = document.createDocumentFragment();

    matches.forEach((card) => fragment.append(card.cloneNode(true)));
    resultsGrid.replaceChildren(fragment);
    status.textContent = `${matches.length} ${matches.length === 1 ? input.dataset.resultSingular : input.dataset.resultPlural}.`;

    if (matches.length === 0) {
      emptyState.textContent = input.dataset.noResults || '';
      emptyState.hidden = false;
    }
  };

  input.addEventListener('input', updateResults);
  clearButton.addEventListener('click', () => {
    input.value = '';
    updateResults();
    input.focus();
  });
})();
