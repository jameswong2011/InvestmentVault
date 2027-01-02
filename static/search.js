// Search over the desk's index, in the page. The index is one JSON file: the pane builds it on
// request and the website copy carries it as a plain file, so the same script serves both.
(function () {
  var box = document.getElementById("sq");
  var out = document.getElementById("sres");
  var meta = document.getElementById("smeta");
  if (!box || !out) { return; }
  var rows = null, hay = null, timer = null;
  var LABEL = {"name": "Name", "evidence": "Evidence", "change": "Change", "past change": "Past change", "call": "Call", "theme": "Theme",
               "theme link": "Theme link", "story": "Story", "x": "X"};
  var ORDER = {"name": 0, "call": 1, "evidence": 2, "change": 2, "past change": 3, "theme": 4, "theme link": 5, "story": 6, "x": 7};

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (ch) {
      return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[ch];
    });
  }
  function types() {
    var on = {};
    var boxes = document.querySelectorAll("input[data-type]");
    for (var i = 0; i < boxes.length; i++) { if (boxes[i].checked) { on[boxes[i].getAttribute("data-type")] = 1; } }
    return on;
  }
  function run() {
    if (!rows) { return; }
    var q = box.value.trim().toLowerCase();
    var words = q.split(/\s+/).filter(function (w) { return w.length > 0; });
    var on = types();
    if (!words.length) {
      out.innerHTML = "";
      meta.textContent = rows.length.toLocaleString() + " items on file. Type a company, a ticker, a product, a person or a phrase.";
      return;
    }
    var hits = [];
    for (var i = 0; i < rows.length; i++) {
      if (!on[rows[i].t]) { continue; }
      var h = hay[i], ok = true;
      for (var j = 0; j < words.length; j++) { if (h.indexOf(words[j]) < 0) { ok = false; break; } }
      if (ok) { hits.push(rows[i]); }
    }
    hits.sort(function (a, b) {
      // a ticker typed exactly comes first, then the newest
      var ax = (a.t === "name" && a.k.toLowerCase() === q) ? 0 : 1, bx = (b.t === "name" && b.k.toLowerCase() === q) ? 0 : 1;
      if (ax !== bx) { return ax - bx; }
      if (a.d !== b.d) { return a.d < b.d ? 1 : -1; }
      return (ORDER[a.t] || 9) - (ORDER[b.t] || 9);
    });
    var cap = 200, html = [];
    for (var k = 0; k < hits.length && k < cap; k++) {
      var r = hits[k];
      var head = esc(r.h);
      if (r.u) { head = '<a href="' + esc(r.u) + '">' + head + "</a>"; }
      else if (r.x) { head = '<a href="' + esc(r.x) + '" target="_blank" rel="noopener noreferrer">' + head + " ↗</a>"; }
      html.push('<tr><td class="nowrap small">' + esc(r.d) + '</td><td><span class="chip">' + esc(LABEL[r.t] || r.t) +
        '</span></td><td class="small nowrap">' + esc(r.k) + "</td><td>" + head +
        (r.s ? '<br><span class="small">' + esc(r.s) + "</span>" : "") +
        (r.u && r.x ? ' <a class="small" href="' + esc(r.x) + '" target="_blank" rel="noopener noreferrer">source ↗</a>' : "") +
        "</td></tr>");
    }
    out.innerHTML = html.length ? "<table><tr><th>Date</th><th>What</th><th>Names</th><th>Found</th></tr>" + html.join("") + "</table>" : "";
    meta.textContent = hits.length.toLocaleString() + " found" + (hits.length > cap ? ", the newest " + cap + " shown; add a word to narrow it" : "") + ".";
    try { history.replaceState(null, "", location.pathname + "?q=" + encodeURIComponent(box.value.trim())); } catch (e) {}
  }
  function later() { clearTimeout(timer); timer = setTimeout(run, 140); }

  var m = /[?&]q=([^&]*)/.exec(location.search);
  if (m) { try { box.value = decodeURIComponent(m[1].replace(/\+/g, " ")); } catch (e) {} }
  box.addEventListener("input", later);
  var boxes = document.querySelectorAll("input[data-type]");
  for (var i = 0; i < boxes.length; i++) { boxes[i].addEventListener("change", run); }
  var pending=false;
  function load() {
    if (pending || rows) return;
    pending=true;
    meta.textContent = "Loading the index…";
    var req = new XMLHttpRequest();
    req.open("GET", out.getAttribute("data-src"));
    req.onload = function () {
      pending=false;
      try {
        rows = JSON.parse(req.responseText).rows;
      } catch (e) { meta.textContent = "The index could not be read."; return; }
      hay = rows.map(function (r) { return (r.h + " " + r.s + " " + r.k + " " + r.d).toLowerCase(); });
      run();
    };
    req.onerror = function () { pending=false; meta.textContent = "The index could not be loaded."; };
    req.send();
  }
  if (document.body.classList.contains("published-desk") && matchMedia("(max-width:850px)").matches) {
    meta.textContent="Type to search the published index.";
    box.addEventListener("input",function(){if(box.value.trim())load();});
    if(box.value.trim())load();
  } else { load(); box.focus(); }
})();
