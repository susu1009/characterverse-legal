// Ngôn ngữ: ?lang=vi|en (app có thể truyền), mặc định theo trình duyệt; nhớ lựa chọn trong localStorage.
(function () {
  var q = new URLSearchParams(location.search).get('lang');
  var saved = null;
  try { saved = localStorage.getItem('cv_lang'); } catch (e) {}
  var nav = (navigator.language || 'en').toLowerCase().indexOf('vi') === 0 ? 'vi' : 'en';
  var lang = (q === 'vi' || q === 'en') ? q : (saved || nav);
  function apply(l) {
    document.documentElement.setAttribute('data-lang', l);
    document.documentElement.setAttribute('lang', l);
    document.querySelectorAll('.lang a').forEach(function (a) { a.classList.toggle('on', a.dataset.l === l); });
    try { localStorage.setItem('cv_lang', l); } catch (e) {}
  }
  document.addEventListener('DOMContentLoaded', function () {
    apply(lang);
    document.querySelectorAll('.lang a').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); apply(a.dataset.l); });
    });
  });
})();
