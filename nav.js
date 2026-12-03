document.addEventListener('DOMContentLoaded', () => {

  const y = String(new Date().getFullYear());

  function langNav() {
    const it = document.documentElement.lang === 'it';
    const path = (location.pathname || '').replace(/\\/g, '/');
    const lang = it ? 'it' : 'de';
    if (!new RegExp('/' + lang + '(?:/|$)').test(path)) {
      return { it, p: lang + '/', lang };
    }
    const parts = path.split('/' + lang + '/');
    const after = parts.length > 1 ? parts[1] : '';
    const segs = after.replace(/index\.html$/, '').split('/').filter(Boolean);
    const p = segs.length ? '../'.repeat(segs.length) : './';
    return { it, p, lang };
  }

  (function injectFooter() {
    const footer = document.querySelector('footer.footer');
    if (!footer) return;
    const { it, p } = langNav();
    const t = it ? {
      tag: 'Movimento personalizzato, in presenza a Brunico.',
      corsi: 'Corsi',
      metodo: 'Metodo',
      chi: 'Chi sono',
      blog: 'Blog',
      contatti: 'Contatti',
      studio: 'Studio',
      place: 'Brunico / Bruneck',
      credits: 'Progetto di',
      copy: "Danny's Dancestudio",
      privacy: 'Privacy Policy',
      cookie: 'Cookie Policy',
      legal: 'Informazioni legali',
      pages: 'Pagine',
      wa: 'Scrivimi su WhatsApp'
    } : {
      tag: 'Persönliche Bewegung, vor Ort in Bruneck.',
      corsi: 'Kurse',
      metodo: 'Methode',
      chi: 'Über mich',
      blog: 'Blog',
      contatti: 'Kontakt',
      studio: 'Studio',
      place: 'Bruneck / Brunico',
      credits: 'Gestaltet von',
      copy: "Danny's Dancestudio",
      privacy: 'Datenschutzerklärung',
      cookie: 'Cookie-Richtlinie',
      legal: 'Impressum',
      pages: 'Seiten',
      wa: 'Schreib mir auf WhatsApp'
    };
    const corsiHref = it ? p + 'corsi/' : p + 'kurse/';
    const metodoHref = it ? p + 'metodo/' : p + 'methode/';
    const chiHref = it ? p + 'chi-sono/' : p + 'ueber-mich/';
    const contHref = it ? p + 'contatti/' : p + 'kontakt/';
    const privHref = it ? p + 'privacy/' : p + 'datenschutz/';
    const cookieHref = p + 'cookie/';
    const legalHref = it ? p + 'informazioni-legali/' : p + 'impressum/';
    footer.innerHTML = `
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="footer-logo">Danny's<br><em>Dancestudio</em></div>
          <p class="footer-tag">${t.tag}</p>
        </div>
        <nav class="footer-col" aria-label="${t.pages}">
          <span class="footer-col-label">${t.pages}</span>
          <ul class="footer-nav">
            <li><a href="${corsiHref}">${t.corsi}</a></li>
            <li><a href="${metodoHref}">${t.metodo}</a></li>
            <li><a href="${chiHref}">${t.chi}</a></li>
            <li><a href="${p}blog/">${t.blog}</a></li>
            <li><a href="${contHref}">${t.contatti}</a></li>
          </ul>
        </nav>
        <div class="footer-side">
          <span class="footer-col-label">${t.studio}</span>
          <p>${t.place}</p>
          <p>Am Alping 29a</p>
          <p><a href="https://wa.me/393477269431" target="_blank" rel="noopener">WhatsApp</a></p>
          <p><a href="https://www.instagram.com/dannys_dancestudio/" target="_blank" rel="noopener">Instagram</a></p>
        </div>
      </div>
      <div class="footer-gold">
        <p>© <span class="js-year">${y}</span> ${t.copy}</p>
        <div class="footer-legal">
          <a href="${privHref}">${t.privacy}</a>
          <a href="${cookieHref}">${t.cookie}</a>
          <a href="${legalHref}">${t.legal}</a>
        </div>
        <p>${t.credits} <a href="https://msha.ke/vgwebdesigner/" target="_blank" rel="noopener">VG Web Designer</a></p>
      </div>`;

    if (!document.querySelector('.wa-float')) {
      const wa = document.createElement('a');
      wa.className = 'wa-float';
      wa.href = 'https://wa.me/393477269431';
      wa.target = '_blank';
      wa.rel = 'noopener';
      wa.setAttribute('aria-label', t.wa);
      wa.innerHTML = `<div class="wa-float-tooltip">${t.wa}</div><svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>`;
      document.body.appendChild(wa);
    }
  })();

  (function mapConsent() {
    const KEY = 'dannys-map-consent';
    const { it, p } = langNav();
    const frames = document.querySelectorAll('iframe.map-embed[data-map-src]');
    if (!frames.length) return;
    const cookieHref = p + 'cookie/';
    frames.forEach(iframe => {
      if (localStorage.getItem(KEY) === '1') {
        iframe.src = iframe.getAttribute('data-map-src');
        return;
      }
      const box = document.createElement('div');
      box.className = 'map-consent';
      box.innerHTML = it
        ? `<p>La mappa di Google si carica solo con il tuo consenso. Google può impostare cookie di terze parti.</p>
           <button type="button" class="btn btn-gold map-consent-btn"><span>Carica la mappa</span></button>
           <p class="map-consent-links"><a href="${cookieHref}">Cookie Policy</a></p>`
        : `<p>Die Google-Karte wird nur mit deiner Zustimmung geladen. Google kann Drittanbieter-Cookies setzen.</p>
           <button type="button" class="btn btn-gold map-consent-btn"><span>Karte laden</span></button>
           <p class="map-consent-links"><a href="${cookieHref}">Cookie-Richtlinie</a></p>`;
      iframe.after(box);
      box.querySelector('.map-consent-btn').addEventListener('click', () => {
        try { localStorage.setItem(KEY, '1'); } catch (e) {}
        iframe.src = iframe.getAttribute('data-map-src');
        document.querySelectorAll('.map-consent').forEach(el => el.remove());
      });
    });
  })();

  document.querySelectorAll('.js-year').forEach(el => { el.textContent = y; });

  const nav = document.querySelector('.nav');
  if (nav) {
    window.addEventListener('scroll', () => {
      nav.classList.toggle('scrolled', window.scrollY > 60);
    }, { passive: true });
  }

  const burger = document.getElementById('burger');
  const navLinks = document.getElementById('navLinks');

  function setMenu(open) {
    if (!navLinks || !burger) return;
    navLinks.classList.toggle('open', open);
    document.body.classList.toggle('nav-open', open);
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  if (burger && navLinks) {
    burger.setAttribute('aria-expanded', 'false');
    burger.setAttribute('aria-controls', 'navLinks');
    burger.addEventListener('click', () => setMenu(!navLinks.classList.contains('open')));
    navLinks.querySelectorAll('a:not(.nav-parent)').forEach(a => {
      a.addEventListener('click', () => setMenu(false));
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') setMenu(false);
    });
  }

  document.querySelectorAll('.nav-parent').forEach(el => {
    el.setAttribute('aria-expanded', 'false');
    el.addEventListener('click', (e) => {
      if (window.innerWidth <= 900) {
        e.preventDefault();
        const item = el.closest('.nav-item');
        const open = !item.classList.contains('open');
        document.querySelectorAll('.nav-item.open').forEach(i => i.classList.remove('open'));
        item.classList.toggle('open', open);
        el.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
    });
  });

  function revealVisible() {
    document.querySelectorAll('.reveal, .reveal-fade, .reveal-scale').forEach(el => {
      const rect = el.getBoundingClientRect();
      if (rect.top < window.innerHeight + 50 && rect.bottom > -50) {
        el.classList.add('visible');
      }
    });
  }

  revealVisible();

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0, rootMargin: '0px 0px 0px 0px' });

  document.querySelectorAll('.reveal, .reveal-fade, .reveal-scale').forEach(el => {
    if (!el.classList.contains('visible')) observer.observe(el);
  });

  setTimeout(revealVisible, 100);
  setTimeout(revealVisible, 500);

  const heroImg = document.querySelector('.hero-right .ph');
  if (heroImg) setTimeout(() => heroImg.classList.add('zoomed'), 100);
});

document.querySelectorAll('.faq-q').forEach(btn => {
  btn.addEventListener('click', () => {
    const item = btn.closest('.faq-item');
    const isOpen = item.classList.contains('open');
    document.querySelectorAll('.faq-item.open').forEach(i => i.classList.remove('open'));
    if (!isOpen) item.classList.add('open');
  });
});
