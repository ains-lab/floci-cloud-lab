(() => {
  const form = document.getElementById('resource-search');
  const input = document.getElementById('resource-q');
  const groups = [...document.querySelectorAll('.resource-group')];
  const norm = value => value.normalize('NFKC').toLocaleLowerCase().replace(/\s+/g, ' ').trim();
  function filter() {
    const terms = norm(input.value).split(' ').filter(Boolean);
    let count = 0;
    for (const group of groups) {
      let hits = 0;
      for (const entry of group.querySelectorAll('[data-term]')) {
        const text = norm(entry.dataset.term);
        entry.hidden = !terms.every(term => text.includes(term));
        if (!entry.hidden) hits++;
      }
      group.hidden = hits === 0;
      group.querySelector('h2 small').textContent = hits + '개';
      const jump = document.querySelector('.resource-jumps a[href="#' + group.id + '"]');
      jump.hidden = !hits;
      jump.querySelector('small').textContent = hits;
      count += hits;
    }
    form.querySelector('[role=status]').textContent = count ? `찾은 항목 ${count}개` : '찾은 항목이 없습니다. 다른 이름이나 용도로 검색해 보세요.';
  }
  form.hidden = false;
  input.addEventListener('input', filter);
  form.addEventListener('submit', e => { e.preventDefault(); filter(); });
  filter();
})();
