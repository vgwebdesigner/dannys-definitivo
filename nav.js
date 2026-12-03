document.addEventListener('DOMContentLoaded', () => {

  const y = String(new Date().getFullYear());

  (function injectFooter() {
    const footer = document.querySelector('footer.footer');
    if (!footer) return;
    const it = document.documentElement.lang === 'it';
    const path = (location.pathname || '').replace(/\\/g, '/');
    const p = /\/blog\//.test(path) ? '../' : '';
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
      copy: "Danny's Dancestudio"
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
      copy: "Danny's Dancestudio"
    };
    footer.innerHTML = `
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="footer-logo">Danny's<br><em>Dancestudio</em></div>
          <p class="footer-tag">${t.tag}</p>
        </div>
        <nav class="footer-col" aria-label="${it ? 'Pagine' : 'Seiten'}">
          <span class="footer-col-label">${it ? 'Pagine' : 'Seiten'}</span>
          <ul class="footer-nav">
            <li><a href="${p}servizi.html">${t.corsi}</a></li>
            <li><a href="${p}metodo.html">${t.metodo}</a></li>
            <li><a href="${p}chi-sono.html">${t.chi}</a></li>
            <li><a href="${p}blog.html">${t.blog}</a></li>
            <li><a href="${p}contatti.html">${t.contatti}</a></li>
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
        <div class="footer-legal"><span>Privacy</span><span>Cookie</span></div>
        <p>${t.credits} <a href="https://msha.ke/vgwebdesigner/" target="_blank" rel="noopener">VG Web Designer</a></p>
      </div>`;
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
