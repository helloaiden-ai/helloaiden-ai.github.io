'use strict';
const filters = document.querySelector('.filters');
const projects = [...document.querySelectorAll('.project')];
const buttons = [...filters.querySelectorAll('button')];
function showGroup(group) {
  for (const button of buttons) {
    button.setAttribute('aria-pressed', String(button.dataset.filter === group));
  }
  for (const project of projects) {
    project.hidden = group !== 'all' && project.dataset.group !== group;
  }
  const visible = projects.filter(project => !project.hidden).length;
  document.querySelector('#filter-status').textContent = visible + ' projects shown';
}
for (const button of buttons) {
  button.addEventListener('click', () => showGroup(button.dataset.filter));
}
filters.hidden = false;

// Keep direct links to projects reachable even after a filter change.
function revealTarget() {
  const target = document.getElementById(location.hash.slice(1));
  if (target && projects.includes(target) && target.hidden) {
    showGroup('all');
    target.scrollIntoView();
  }
}
window.addEventListener('hashchange', revealTarget);
revealTarget();

const copyButton = document.querySelector('#copy-email');
const feedback = document.querySelector('#copy-status');
const address = document.querySelector('.address');
let timeout;
if (navigator.clipboard?.writeText) {
  copyButton.hidden = false;
  copyButton.addEventListener('click', async () => {
    clearTimeout(timeout);
    try {
      await navigator.clipboard.writeText(address.textContent.trim());
      feedback.textContent = 'Email copied';
    } catch {
      const selection = document.getSelection();
      selection.selectAllChildren(address);
      feedback.textContent = 'Email selected. Use your device’s Copy command.';
    }
    timeout = setTimeout(() => { feedback.textContent = ''; }, 3500);
  });
}
