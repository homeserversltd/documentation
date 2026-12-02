// Opens this box's own front page when the reader lands on the manual's root.
(function () {
  var me = document.currentScript && document.currentScript.src;
  if (!me) return;
  var base = new URL("..", me);
  function go() {
    var p = location.pathname;
    if (p === base.pathname || p === base.pathname + "index.html") {
      location.replace(new URL("homeserver/", base).href + location.hash);
    }
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(go); else go();
})();
