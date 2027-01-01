(function () {
  var root = document.documentElement;

  // Theme toggle: cycles light/dark, remembered per browser.
  var toggle = document.querySelector('.theme-toggle');
  if (toggle) toggle.addEventListener('click', function () {
    var current = root.getAttribute('data-theme') ||
      (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    var next = current === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('theme', next); } catch (e) {}
  });

  // Mobile menu.
  var menuBtn = document.querySelector('.menu-toggle');
  var list = document.getElementById('nav-list');
  if (menuBtn && list) menuBtn.addEventListener('click', function () {
    var open = list.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // Resume track filter. Old links such as /resume/#science map to the closest new track.
  var resume = document.querySelector('[data-resume]');
  if (resume) {
    var select = resume.querySelector('[data-filter-select]');
    var titleEl = resume.querySelector('[data-resume-title]');
    var old = { science: 'analytical', engineering: 'plasma' };
    var apply = function (track, push) {
      select.value = old[track] || track;
      if (select.selectedIndex < 0) select.value = 'all';
      track = select.value;
      resume.setAttribute('data-filter', track);
      if (titleEl) titleEl.textContent = select.options[select.selectedIndex].dataset.title;
      if (push) history.replaceState(null, '', track === 'all' ? location.pathname : '#' + track);
    };
    select.addEventListener('change', function () { apply(select.value, true); });
    apply((location.hash || '#all').slice(1), false);
    var printBtn = resume.querySelector('[data-print]');
    if (printBtn) printBtn.addEventListener('click', function () {
      // A field has its own one-click PDF; the Everything view prints this page.
      var track = resume.getAttribute('data-filter');
      if (track === 'all') window.print();
      else location.href = '/assets/resumes/mark-eschbach-' + track + '.pdf';
    });
  }
})();
