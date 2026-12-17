'use strict';

function initNavigation() {
  const header = document.querySelector('.mast');
  const menu = document.getElementById('navigation');
  const openButton = header.querySelector('.opener');
  const dropdown = header.querySelector('details');
  const mobile = matchMedia('(max-width: 1000px)');
  function setBar() {
    header.classList.toggle('solid', scrollY > 24);
  }
  setBar();
  addEventListener('scroll', setBar, { passive: true });

  document.addEventListener('click', event => {
    if (!dropdown.contains(event.target)) dropdown.open = false;
  });
  document.addEventListener('focusin', event => {
    if (!dropdown.contains(event.target)) dropdown.open = false;
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && dropdown.open) {
      dropdown.open = false;
      dropdown.querySelector('summary').focus();
    }
  });

  openButton.hidden = false;
  openButton.addEventListener('click', () => {
    menu.showModal();
    menu.scrollTop = 0;
    openButton.setAttribute('aria-expanded', 'true');
  });
  menu.addEventListener('close', () => openButton.setAttribute('aria-expanded', 'false'));
  mobile.addEventListener('change', () => {
    if (menu.open) menu.close();
    dropdown.open = false;
  });
  addEventListener('pagehide', () => {
    if (menu.open) menu.close();
    dropdown.open = false;
  });
}

function initFilm(video) {
  const button = document.querySelector('.player');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const portrait = matchMedia('(orientation: portrait)');
  const saveData = navigator.connection?.saveData;
  const hero = video.closest('.hero');
  let loaded = false;
  let visible = true;
  let wantsPlay = !motion.matches && !saveData;
  let generation = 0;

  function updateButton() {
    const playing = !video.paused && !video.ended;
    button.classList.toggle('playing', playing);
    button.setAttribute('aria-label', playing ? button.dataset.pause : button.dataset.play);
  }

  function loadFilm() {
    const variant = portrait.matches ? 'mobile' : 'desktop';
    video.classList.remove('ready');
    video.classList.toggle('wide', !portrait.matches);
    // Keep the poster visible until the chosen source has decoded a frame.
    const sources = ['mp4', 'webm'].map(extension => {
      const source = document.createElement('source');
      source.type = 'video/' + extension;
      source.src = video.dataset.base + 'hero-' + variant + '.' + extension;
      return source;
    });
    const current = ++generation;
    sources[1].addEventListener('error', () => {
      if (current === generation) {
        button.hidden = true;
        video.classList.remove('ready');
      }
    });
    video.replaceChildren(...sources);
    video.muted = true;
    loaded = true;
    video.load();
  }

  function sync() {
    if (!visible || document.hidden || !wantsPlay) {
      video.pause();
      return;
    }
    if (!loaded) loadFilm();
    const current = generation;
    video.play().catch(error => {
      if (current !== generation || error.name === 'AbortError') return;
      wantsPlay = false;
      updateButton();
    });
  }

  video.addEventListener('playing', () => {
    video.classList.add('ready');
    updateButton();
  });
  video.addEventListener('pause', updateButton);
  video.addEventListener('error', () => {
    video.classList.remove('ready');
    button.hidden = true;
  });
  button.hidden = false;
  button.addEventListener('click', () => {
    wantsPlay = video.paused;
    sync();
  });
  motion.addEventListener('change', () => {
    if (motion.matches) {
      wantsPlay = false;
      sync();
    }
  });
  portrait.addEventListener('change', () => {
    loaded = false;
    generation++;
    video.classList.remove('ready');
    button.hidden = false;
    sync();
  });
  document.addEventListener('visibilitychange', sync);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      sync();
    }).observe(hero);
  }
  sync();
}

function initGallery() {
  const desktop = matchMedia('(min-width: 761px)');
  const photos = document.querySelectorAll('.gallery img');
  document.querySelectorAll('.event-link').forEach((link, index) => {
    function show() {
      if (!desktop.matches) return;
      photos.forEach((photo, i) => photo.classList.toggle('selected', index === i));
    }
    link.addEventListener('pointerenter', show);
    link.addEventListener('focus', show);
  });
}

// Keep the event type on language changes. No personal details in page URLs or storage.
function initEnquiry(form) {
  const select = form.elements.event;
  const links = [...document.querySelectorAll('[data-language]')];
  const initial = new URLSearchParams(location.search).get('event');
  if ([...select.options].some(option => option.value === initial)) select.value = initial;
  function setLinks() {
    for (const link of links) {
      const target = new URL(link.href);
      if (select.value) target.searchParams.set('event', select.value);
      else target.searchParams.delete('event');
      link.href = target.href;
    }
  }
  setLinks();
  select.addEventListener('change', setLinks);
  addEventListener('pageshow', setLinks);

  const manual = form.querySelector('.manual');
  form.addEventListener('input', () => { manual.hidden = true; });
  form.addEventListener('submit', event => {
    event.preventDefault();
    const english = document.documentElement.lang === 'en';
    const rows = [english ? 'Hello, I’d like to enquire about an event.' : 'Dobrý den, mám zájem o koktejlový catering.', ''];
    for (const field of form.querySelectorAll('[name]')) {
      if (!field.value.trim()) continue;
      const label = field.labels[0].firstChild.textContent.trim();
      const value = field === select ? select.selectedOptions[0].textContent : field.value.trim();
      rows.push(label + ': ' + value);
    }
    const body = rows.join('\r\n');
    manual.querySelector('textarea').value = body;
    manual.hidden = false;
    const subject = 'THE BAR. — ' + form.dataset.subject;
    location.href = 'mailto:' + form.dataset.to + '?subject=' + encodeURIComponent(subject) +
      '&body=' + encodeURIComponent(body);
  });
  form.hidden = false;
}

initNavigation();
initGallery();
const film = document.querySelector('.film video');
if (film) initFilm(film);
const form = document.getElementById('enquiry');
if (form) initEnquiry(form);
