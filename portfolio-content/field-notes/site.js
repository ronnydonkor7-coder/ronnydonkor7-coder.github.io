const header = document.querySelector('.rd-header');
const menu = header?.querySelector('.menu-button');
const links = header?.querySelector('.rd-links');

if (header && menu && links) {
  const narrow = window.matchMedia('(max-width: 45rem)');
  const setMenu = (open) => {
    menu.setAttribute('aria-expanded', String(open));
    links.dataset.open = String(open);
    menu.querySelector('span').textContent = open ? '−' : '+';
  };

  setMenu(false);
  header.classList.add('enhanced');
  menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
  header.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && narrow.matches && links.dataset.open === 'true') {
      setMenu(false);
      menu.focus();
    }
  });
  narrow.addEventListener('change', () => setMenu(false));
}
