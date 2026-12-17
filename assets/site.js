(function () {
  var ORDER = [
    { id: 'inicio', label: 'Inicio' },
    { id: 'semana-1', label: 'Semana 1' },
    { id: 'semana-2', label: 'Semana 2' },
    { id: 'semana-3', label: 'Semana 3' },
    { id: 'semana-5', label: 'Semana 5' },
    { id: 'semana-6', label: 'Semana 6' },
    { id: 'semana-7', label: 'Semana 7' },
    { id: 'semana-9', label: 'Semana 9' },
    { id: 'semana-10', label: 'Semana 10' },
    { id: 'semana-12', label: 'Semana 12' },
    { id: 'semana-13', label: 'Semana 13' },
    { id: 'semana-14', label: 'Semana 14' },
    { id: 'caso-informe', label: 'Caso + Informe' }
  ];

  var VALID_VIEWS = {};
  ORDER.forEach(function (o) { VALID_VIEWS[o.id] = true; });

  function getActiveViewEl() {
    return document.querySelector('.portal-view.active');
  }

  function showView(viewId, pushHash) {
    if (!VALID_VIEWS[viewId]) viewId = 'inicio';
    document.querySelectorAll('.portal-view').forEach(function (sec) {
      sec.classList.toggle('active', sec.id === 'view-' + viewId);
    });
    document.querySelectorAll('[data-view-link]').forEach(function (btn) {
      btn.classList.toggle('active', btn.getAttribute('data-view-link') === viewId);
    });
    if (pushHash !== false && location.hash !== '#' + viewId) {
      try { history.pushState(null, '', '#' + viewId); } catch (e) { location.hash = '#' + viewId; }
    }
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  // Enlaces de navegación entre vistas
  document.addEventListener('click', function (e) {
    var link = e.target.closest('[data-view-link]');
    if (link) {
      e.preventDefault();
      var target = link.getAttribute('data-view-link');
      showView(target, true);
      return;
    }
    // Enlaces internos dentro de la semana activa (ej. #s9-mvc)
    var anchor = e.target.closest('.gs-dk-pill[href^="#"], .cover-btn[href^="#"]');
    if (anchor) {
      var hash = anchor.getAttribute('href').slice(1);
      if (VALID_VIEWS[hash]) {
        e.preventDefault();
        showView(hash, true);
        return;
      }
      var targetEl = document.getElementById(hash);
      if (targetEl) {
        e.preventDefault();
        targetEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }
  });

  window.addEventListener('hashchange', function () {
    var h = location.hash.replace('#', '');
    if (VALID_VIEWS[h]) {
      showView(h, false);
    } else if (h) {
      var el = document.getElementById(h);
      if (el) {
        var parentView = el.closest('.portal-view');
        if (parentView) {
          showView(parentView.id.replace('view-', ''), false);
          setTimeout(function () { el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 60);
        }
      }
    }
  });

  // Inyectar botón "Copiar" en cualquier bloque <pre class="gs-dk-pre"> que aún no tenga barra
  document.querySelectorAll('.gs-dk-pre').forEach(function (pre) {
    if (pre.closest('.gs-dk-code-wrap') || pre.classList.contains('solo')) return;
    var wrap = document.createElement('div');
    wrap.className = 'gs-dk-code-wrap';
    var bar = document.createElement('div');
    bar.className = 'gs-dk-code-bar';
    var card = pre.closest('.gs-dk-card');
    var fileBadge = card ? card.querySelector('.gs-dk-file') : null;
    var label = fileBadge ? fileBadge.textContent : 'Código fuente';
    bar.innerHTML = '<span>' + label + '</span><button type="button" class="gs-dk-copy" data-copy>Copiar</button>';
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(bar);
    wrap.appendChild(pre);
  });

  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-copy]');
    if (!btn) return;
    var wrap = btn.closest('.gs-dk-code-wrap');
    var pre = wrap ? wrap.querySelector('pre') : null;
    if (!pre) return;
    var txt = pre.textContent;
    function done() {
      var orig = btn.textContent;
      btn.textContent = 'Copiado ✓';
      setTimeout(function () { btn.textContent = orig; }, 1600);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(done).catch(function () { fallbackCopy(txt, done); });
    } else {
      fallbackCopy(txt, done);
    }
  });

  function fallbackCopy(text, cb) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); cb(); } catch (e) {}
    document.body.removeChild(ta);
  }

  // Añadir botón "Ampliar" a cada diagrama SVG (.gs-dk-svg)
  document.querySelectorAll('.gs-dk-svg').forEach(function (box) {
    var cap = box.querySelector('.gs-dk-svg-cap');
    var svg = box.querySelector('svg');
    if (!svg) return;
    svg.style.cursor = 'zoom-in';
    if (cap && !cap.querySelector('.gs-dk-zoom-btn')) {
      var zbtn = document.createElement('button');
      zbtn.type = 'button';
      zbtn.className = 'gs-dk-zoom-btn';
      zbtn.textContent = 'Ampliar diagrama ⤢';
      cap.appendChild(zbtn);
    }
  });

  // ====== LIGHTBOX GLOBAL (Imágenes + Diagramas SVG) ======
  var lb = document.getElementById('global-lb');
  var lbStage = document.getElementById('global-lb-stage');
  var lbCap = document.getElementById('global-lb-cap');
  var lbCount = document.getElementById('global-lb-count');
  var lbClose = document.getElementById('global-lb-close');
  var lbPrev = document.getElementById('global-lb-prev');
  var lbNext = document.getElementById('global-lb-next');
  var galleryItems = [];
  var currentIdx = 0;

  function collectGallery() {
    var view = getActiveViewEl() || document;
    var nodes = Array.prototype.slice.call(view.querySelectorAll('.gs-dk-fig img, .gs-dk-svg svg'));
    return nodes.map(function (el) {
      if (el.tagName.toLowerCase() === 'img') {
        var fig = el.closest('figure');
        var fc = fig ? fig.querySelector('figcaption') : null;
        var isLight = fig ? fig.classList.contains('gs-dk-fig-light') : false;
        return { type: 'img', src: el.src, alt: el.alt || '', caption: fc ? fc.textContent.trim() : (el.alt || ''), light: isLight, el: el };
      } else {
        var box = el.closest('.gs-dk-svg');
        var cap = box ? box.querySelector('.gs-dk-svg-cap') : null;
        var capText = cap ? cap.childNodes[0].textContent.trim() : (el.getAttribute('aria-label') || 'Diagrama');
        return { type: 'svg', svg: el, caption: capText, el: el };
      }
    });
  }

  function renderLightbox(idx) {
    if (!galleryItems.length) return;
    currentIdx = (idx + galleryItems.length) % galleryItems.length;
    var item = galleryItems[currentIdx];
    lbStage.innerHTML = '';
    if (item.type === 'img') {
      var img = document.createElement('img');
      img.src = item.src;
      img.alt = item.alt;
      if (item.light) img.className = 'light-bg';
      lbStage.appendChild(img);
    } else {
      var wrap = document.createElement('div');
      wrap.className = 'gs-lb-svg-box';
      var clone = item.svg.cloneNode(true);
      clone.removeAttribute('style');
      wrap.appendChild(clone);
      lbStage.appendChild(wrap);
    }
    lbCap.textContent = item.caption;
    lbCount.textContent = (currentIdx + 1) + ' / ' + galleryItems.length;
    var showNav = galleryItems.length > 1;
    lbPrev.style.display = showNav ? '' : 'none';
    lbNext.style.display = showNav ? '' : 'none';
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lb.classList.remove('open');
    lbStage.innerHTML = '';
    document.body.style.overflow = '';
  }

  document.addEventListener('click', function (e) {
    var img = e.target.closest('.gs-dk-fig img');
    if (img) {
      galleryItems = collectGallery();
      var i = galleryItems.findIndex(function (x) { return x.el === img; });
      renderLightbox(i >= 0 ? i : 0);
      return;
    }
    var zbtn = e.target.closest('.gs-dk-zoom-btn');
    var svg = e.target.closest('.gs-dk-svg svg');
    if (zbtn || svg) {
      var box = (zbtn || svg).closest('.gs-dk-svg');
      var targetSvg = box ? box.querySelector('svg') : null;
      if (targetSvg) {
        galleryItems = collectGallery();
        var j = galleryItems.findIndex(function (x) { return x.el === targetSvg; });
        renderLightbox(j >= 0 ? j : 0);
      }
    }
  });

  lbClose.addEventListener('click', closeLightbox);
  lbPrev.addEventListener('click', function () { renderLightbox(currentIdx - 1); });
  lbNext.addEventListener('click', function () { renderLightbox(currentIdx + 1); });
  lb.addEventListener('click', function (e) {
    if (e.target === lb) closeLightbox();
  });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') closeLightbox();
    else if (e.key === 'ArrowLeft') renderLightbox(currentIdx - 1);
    else if (e.key === 'ArrowRight') renderLightbox(currentIdx + 1);
  });

  // Botón volver arriba
  var topBtn = document.getElementById('portal-top-btn');
  window.addEventListener('scroll', function () {
    if (!topBtn) return;
    topBtn.classList.toggle('show', window.scrollY > 360);
  });
  if (topBtn) {
    topBtn.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // Inicializar vista según hash
  var initial = location.hash.replace('#', '');
  if (VALID_VIEWS[initial]) {
    showView(initial, false);
  } else {
    showView('inicio', false);
  }
})();
