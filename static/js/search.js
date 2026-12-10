const form = document.querySelector('.site-search');
const input = form.querySelector('input');
const entries = [...document.querySelectorAll('[data-search]')];
function filter() {
  const term = input.value.trim().toLocaleLowerCase();
  let count = 0;
  for (const entry of entries) {
    const match = entry.dataset.search.toLocaleLowerCase().includes(term);
    entry.style.display = match ? '' : 'none';
    if (match) count++;
  }
  form.querySelector('[role=status]').textContent = count ? `문서 ${count}개` : '일치하는 문서가 없습니다. 다른 검색어를 입력하세요.';
}
form.hidden = false;
input.addEventListener('input', filter);
form.addEventListener('submit', event => { event.preventDefault(); filter(); });
