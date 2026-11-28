'use strict';
const filters = [...document.querySelectorAll('[data-filter]')];
const papers = [...document.querySelectorAll('.paper')];
function filter(topic, update = false) {
  if (!filters.some(button => button.dataset.filter === topic)) topic = 'all';
  filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === topic)));
  papers.forEach(paper => { paper.hidden = topic !== 'all' && paper.dataset.topic !== topic; });
  const count = papers.filter(paper => !paper.hidden).length;
  document.querySelector('#result-count').textContent = `${count} publication${count === 1 ? '' : 's'}`;
  if (update) { const url = new URL(location.href); url.searchParams.set('topic', topic); history.replaceState(null, '', url); }
}
if (filters.length) {
  filter(new URL(location.href).searchParams.get('topic') || 'all');
  filters.forEach(button => button.addEventListener('click', () => filter(button.dataset.filter, true)));
}
const dialog = document.querySelector('#figure-dialog');
document.querySelectorAll('[data-image]').forEach(button => button.addEventListener('click', () => {
  const img = button.querySelector('img');
  dialog.querySelector('img').src = button.dataset.image;
  dialog.querySelector('img').alt = img.alt;
  dialog.querySelector('p').textContent = `${img.alt}. Figure from the linked paper; credit to its authors.`;
  dialog.showModal();
}));
dialog.querySelector('.close').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => { if (event.target === dialog) { const r = dialog.getBoundingClientRect(); if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) dialog.close(); } });
