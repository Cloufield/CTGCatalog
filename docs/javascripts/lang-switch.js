// Language selector: go to the same page in the other language instead of its home page.
// Sites: English at /, Chinese at /zh/ (extra.alternate in mkdocs.yml / mkdocs.zh.yml).
(function () {
  function rewrite() {
    var rest = location.pathname.replace(/^\/zh(\/|$)/, "/");
    document.querySelectorAll("a[hreflang]").forEach(function (a) {
      var base = a.getAttribute("href").replace(/\/$/, "");
      a.setAttribute("href", base + rest + location.hash);
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", rewrite);
  } else {
    rewrite();
  }
  window.addEventListener("hashchange", rewrite);
})();
