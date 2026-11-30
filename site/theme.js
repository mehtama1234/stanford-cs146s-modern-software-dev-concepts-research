(function(){
  const root = document.documentElement;
  const saved = localStorage.getItem('cs146s-theme');
  if (saved) root.setAttribute('data-theme', saved);
  document.addEventListener('click', function(e){
    const btn = e.target.closest('[data-toggle-theme]');
    if (!btn) return;
    const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    localStorage.setItem('cs146s-theme', next);
  });
})();
