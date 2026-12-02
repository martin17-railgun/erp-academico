(function () {
  'use strict';

  var menuButton = document.getElementById('menuButton');
  var sidebar = document.getElementById('sidebar');
  var helpButton = document.getElementById('shortcutsHelp');
  var helpDialog = document.getElementById('shortcutsDialog');
  var closeHelpButton = document.getElementById('closeShortcuts');

  function closeMenu() {
    if (sidebar) sidebar.classList.remove('open');
    if (menuButton) menuButton.setAttribute('aria-expanded', 'false');
  }

  if (menuButton && sidebar) {
    menuButton.setAttribute('aria-expanded', 'false');
    menuButton.addEventListener('click', function () {
      var opened = sidebar.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', String(opened));
    });
    sidebar.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', closeMenu);
    });
  }

  function showHelp() {
    if (!helpDialog) return;
    if (typeof helpDialog.showModal === 'function') {
      if (!helpDialog.open) helpDialog.showModal();
    } else {
      helpDialog.setAttribute('open', '');
    }
  }

  function closeHelp() {
    if (!helpDialog || !helpDialog.open) return;
    if (typeof helpDialog.close === 'function') helpDialog.close();
    else helpDialog.removeAttribute('open');
  }

  if (helpButton) helpButton.addEventListener('click', showHelp);
  if (closeHelpButton) closeHelpButton.addEventListener('click', closeHelp);
  if (helpDialog) {
    helpDialog.addEventListener('click', function (event) {
      if (event.target === helpDialog) closeHelp();
    });
  }

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') {
      closeHelp();
      closeMenu();
      return;
    }
    var focused = document.activeElement;
    var isEditing = focused && (focused.matches('input, textarea, select, [role="textbox"]') || focused.isContentEditable);
    if (isEditing || (helpDialog && helpDialog.open)) return;

    if (event.key === '?' && !event.altKey && !event.ctrlKey && !event.metaKey) {
      event.preventDefault();
      showHelp();
      return;
    }
    if (event.altKey && !event.ctrlKey && !event.metaKey && /^[1-8]$/.test(event.key)) {
      var target = sidebar && sidebar.querySelector('a[data-shortcut="' + event.key + '"]');
      if (target) {
        event.preventDefault();
        window.location.assign(target.href);
      }
    }
  });

  // Los gráficos se derivan de los datos renderizados por Django: sin servicios externos.
  document.querySelectorAll('[data-chart="bars"]').forEach(function (chart) {
    var rows = Array.from(chart.querySelectorAll('.chart-row[data-value]'));
    var maximum = rows.reduce(function (max, row) {
      var value = Number(row.getAttribute('data-value'));
      return Number.isFinite(value) ? Math.max(max, value) : max;
    }, 0);
    rows.forEach(function (row) {
      var value = Number(row.getAttribute('data-value'));
      var fill = row.querySelector('.chart-fill');
      if (!fill) return;
      var percent = maximum > 0 && Number.isFinite(value) && value > 0
        ? Math.max(2, Math.min(100, (value / maximum) * 100))
        : 0;
      fill.style.width = percent + '%';
    });
  });
})();
