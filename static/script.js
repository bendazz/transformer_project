const inputEl = document.getElementById('input');
const goEl = document.getElementById('go');
const cardsEl = document.getElementById('cards');
const rawEl = document.getElementById('raw');

async function loadCategories() {
  const res = await fetch('/categories');
  const data = await res.json();
  cardsEl.innerHTML = data.categories
    .map(c => `<div class="card" data-category="${c}">${c}</div>`)
    .join('');
}

async function classify() {
  const text = inputEl.value.trim();
  if (!text) return;

  goEl.disabled = true;
  goEl.textContent = 'Thinking…';
  document.querySelectorAll('.card').forEach(el => el.classList.remove('active'));
  rawEl.textContent = '';

  try {
    const res = await fetch(`/classify?text=${encodeURIComponent(text)}`);
    const data = await res.json();

    if (data.category) {
      const card = document.querySelector(`.card[data-category="${data.category}"]`);
      if (card) card.classList.add('active');
    }
    rawEl.textContent = `Model said: ${JSON.stringify(data.raw)}`;
  } catch (err) {
    rawEl.textContent = `Error: ${err.message}`;
  } finally {
    goEl.disabled = false;
    goEl.textContent = 'Classify';
  }
}

goEl.addEventListener('click', classify);
inputEl.addEventListener('keydown', e => {
  if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) classify();
});

loadCategories();
