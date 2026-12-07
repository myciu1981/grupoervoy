/* ERVOY: menu na telefonie, filtry kalendarza targów, wyszukiwarka słownika. Bez bibliotek. */
(function () {
  'use strict';

  // menu
  var head = document.querySelector('.site-head');
  var btn = head && head.querySelector('.menu-btn');
  if (btn) {
    btn.addEventListener('click', function () {
      var open = head.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // wybór języka flagą zapamiętujemy, żeby .htaccess nie przekierowywał już ze strony głównej
  // według języka przeglądarki (Meksyk -> /es/, inne poza polskim -> /en/)
  Array.prototype.forEach.call(document.querySelectorAll('.langs a[hreflang]'), function (a) {
    a.addEventListener('click', function () {
      document.cookie = 'ervoy_lang=' + a.getAttribute('hreflang') + '; path=/; max-age=31536000; SameSite=Lax; Secure';
    });
  });

  // kalendarz targów
  var filters = document.querySelector('[data-fairs-filters]');
  if (filters) {
    filters.hidden = false;
    // targi zakończone po zbudowaniu strony przenosimy do minionych (najnowsze na górze)
    var pastBody = document.querySelector('[data-fairs="past"] tbody');
    var now = new Date();
    var today = now.getFullYear() + '-' + ('0' + (now.getMonth() + 1)).slice(-2) + '-' + ('0' + now.getDate()).slice(-2);
    Array.prototype.slice.call(document.querySelectorAll('[data-fairs="upcoming"] tbody tr')).reverse().forEach(function (tr) {
      var end = tr.getAttribute('data-end');
      if (end && end < today && pastBody) {
        pastBody.insertBefore(tr, pastBody.firstChild);
        document.querySelector('[data-fairs-past]').hidden = false;
      }
    });
    var rows = Array.prototype.slice.call(document.querySelectorAll('.fairs tbody tr'));
    var countEl = document.querySelector('[data-count]');
    var forms = JSON.parse(countEl.getAttribute('data-forms'));
    var emptyEl = document.querySelector('[data-empty]');
    var lang = document.documentElement.lang.slice(0, 2);
    var state = { cat: '', city: '' };
    var params = new URLSearchParams(location.search);
    if (params.get('branza')) state.cat = params.get('branza');
    if (params.get('miasto')) state.city = params.get('miasto');

    function plural(n) {
      if (lang === 'pl') {
        if (n === 1) return forms[0];
        var m10 = n % 10, m100 = n % 100;
        return (m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14)) ? forms[1] : forms[2];
      }
      return n === 1 ? forms[0] : forms[1];
    }

    function apply() {
      var n = 0;
      rows.forEach(function (tr) {
        var okCat = !state.cat || (' ' + tr.getAttribute('data-cats') + ' ').indexOf(' ' + state.cat + ' ') >= 0;
        var okCity = !state.city || tr.getAttribute('data-city') === state.city;
        tr.hidden = !(okCat && okCity);
        if (!tr.hidden && tr.closest('[data-fairs="upcoming"]')) n++;
      });
      filters.querySelectorAll('.chip').forEach(function (c) {
        c.setAttribute('aria-pressed', state[c.getAttribute('data-f')] === c.getAttribute('data-v') ? 'true' : 'false');
      });
      countEl.textContent = n ? plural(n).replace('{n}', n) : '';
      emptyEl.hidden = n !== 0;
    }

    filters.addEventListener('click', function (e) {
      var c = e.target.closest('.chip');
      if (!c) return;
      state[c.getAttribute('data-f')] = c.getAttribute('data-v');
      apply();
    });
    apply();
  }

  // słownik
  var search = document.querySelector('[data-gl-search]');
  if (search) {
    search.hidden = false;
    var input = search.querySelector('input');
    var groups = Array.prototype.slice.call(document.querySelectorAll('[data-gl-group]'));
    var glEmpty = document.querySelector('[data-gl-empty]');
    var norm = function (s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
    input.addEventListener('input', function () {
      var q = norm(input.value.trim());
      var total = 0;
      groups.forEach(function (g) {
        var shown = 0;
        g.querySelectorAll('.gl-entry').forEach(function (e) {
          var hit = !q || norm(e.getAttribute('data-gl-text')).indexOf(q) >= 0;
          e.hidden = !hit;
          if (hit) shown++;
        });
        g.hidden = shown === 0;
        total += shown;
      });
      glEmpty.hidden = total !== 0;
    });
  }
})();

(function(){var a=document.querySelector('.svc-path [aria-current]');if(a){var o=a.closest('ol');o.scrollLeft=a.offsetLeft-(o.clientWidth-a.offsetWidth)/2;}})();

(function(){var c=document.querySelector('.clock');if(!c||!window.Intl)return;function t(){c.querySelectorAll('[data-tz]').forEach(function(b){b.textContent=new Intl.DateTimeFormat(document.documentElement.lang,{hour:'2-digit',minute:'2-digit',timeZone:b.dataset.tz}).format(new Date());});}t();c.hidden=false;setInterval(t,30000);})();

