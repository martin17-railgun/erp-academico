(function () {
  'use strict';
  var button = document.getElementById('menuButton');
  var sidebar = document.getElementById('sidebar');
  if (button && sidebar) {
    button.addEventListener('click', function () {
      sidebar.classList.toggle('open');
      button.setAttribute('aria-expanded', sidebar.classList.contains('open'));
    });
  }
})();
