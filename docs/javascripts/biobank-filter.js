// Keep the former Asia filter and study anchors usable after the regional split.
(function () {
  const url = new URL(location.href);
  if (/\/Biobanks_ASIA\/$/.test(url.pathname)) {
    const movedAnchor = url.hash && !document.getElementById(decodeURIComponent(url.hash.slice(1)));
    if (url.searchParams.get("cn") === "1" || movedAnchor) {
      url.pathname = url.pathname.replace(/Biobanks_ASIA\/$/, "Biobanks_China/");
      url.searchParams.delete("cn");
      location.replace(url);
      return;
    }
  }
  const bar = document.querySelector(".biobank-filter");
  if (!bar) return;
  const search = bar.querySelector('[type="search"]');
  const buttons = Array.from(bar.querySelectorAll("button[data-region]"));
  const requested = url.searchParams.get("region");
  let region = buttons.some(b => b.dataset.region === requested) ? requested : "";
  const tiles = Array.from(bar.querySelectorAll("button[data-tile]:not(:disabled)"));
  const selected = url.searchParams.get("area");
  let tile = tiles.find(b => b.dataset.tile === selected);
  if (tile) region = "";
  search.value = url.searchParams.get("q") || "";
  const normalize = s => s.normalize("NFKD").toLowerCase().replace(/[\s\u0300-\u036f]/g, "");
  const entries = [];
  document.querySelectorAll(".catalog-summary-table tbody tr[data-tiles]").forEach(row => {
    const link = row.querySelector('a[href^="#"]');
    const title = link && document.getElementById(link.hash.slice(1));
    const card = title && title.closest(".catalog-entry-card");
    if (!card) return;
    const toc = document.querySelector('.md-nav--secondary a[href="' + link.hash + '"]');
    entries.push({ row, card, toc: toc && toc.closest("li"),
      text: normalize(row.textContent + " " + card.textContent) });
  });
  function apply() {
    const terms = search.value.trim().split(/\s+/).map(normalize);
    buttons.forEach(b => b.setAttribute("aria-pressed", String(!tile && b.dataset.region === region)));
    tiles.forEach(b => b.setAttribute("aria-pressed", String(tile === b)));
    let count = 0;
    for (const item of entries) {
      const match = (!region || item.row.dataset.region === region)
        && (!tile || item.row.dataset.tiles.split(" ").includes(tile.dataset.tile))
        && terms.every(t => item.text.includes(t));
      [item.row, item.card, item.toc].forEach(el => {
        if (el) el.hidden = !match;
      });
      if (match) count++;
    }
    bar.querySelector("output").textContent =
      (tile ? tile.dataset.name + " · " : "") + count + " / " + entries.length;
  }
  function update() {
    apply();
    const next = new URL(location.href);
    for (const [k, v] of [["region", region], ["area", tile?.dataset.tile], ["q", search.value]]) {
      if (v) next.searchParams.set(k, v);
      else next.searchParams.delete(k);
    }
    next.hash = "";
    history.replaceState(history.state, "", next);
  }
  if (entries.length) {
    bar.hidden = false;
    search.addEventListener("input", update);
    buttons.forEach(b => b.addEventListener("click", () => {
      tile = null;
      region = b.dataset.region;
      update();
    }));
    tiles.forEach(b => b.addEventListener("click", () => {
      region = "";
      tile = tile === b ? null : b;
      update();
    }));
    apply();
  }
})();
