// Tooltip, table filter and sort, edge highlight. No library, no network.
(function () {
  "use strict";
  const menu=document.getElementById("desk-menu"), nav=document.getElementById("desk-navigation");
  if(menu && nav && !document.body.classList.contains("published-desk")){
    const set=open=>{
      document.body.classList.toggle("local-open",open);
      menu.setAttribute("aria-expanded",String(open));
      menu.textContent=open?"Close":"Menu";
    };
    menu.hidden=false;
    document.body.classList.add("local-ready");
    menu.addEventListener("click",()=>set(!document.body.classList.contains("local-open")));
    nav.addEventListener("click",()=>set(false));
    document.addEventListener("keydown",e=>{
      if(e.key==="Escape" && document.body.classList.contains("local-open")){set(false);menu.focus();}
    });
    matchMedia("(max-width:850px)").addEventListener("change",()=>set(false));
  }
  var tip = document.getElementById("tip");
  function show(e) {
    var el = e.target.closest ? e.target.closest("[data-tip]") : null;
    if (!el || !tip) { if (tip) tip.style.display = "none"; return; }
    tip.textContent = el.getAttribute("data-tip");
    tip.style.display = "block";
    var x = (e.clientX || el.getBoundingClientRect().left) + 14;
    var y = (e.clientY || el.getBoundingClientRect().bottom) + 14;
    var w = tip.offsetWidth, h = tip.offsetHeight;
    if (x + w > window.innerWidth - 8) x = window.innerWidth - w - 8;
    if (y + h > window.innerHeight - 8) y = y - h - 28;
    tip.style.left = x + "px"; tip.style.top = y + "px";
  }
  document.addEventListener("pointermove", show);
  document.addEventListener("focusin", show);
  document.addEventListener("focusout", function () { if (tip) tip.style.display = "none"; });

  // table filter: buttons with data-filter="attr=value", a search box with data-search
  document.querySelectorAll("[data-table]").forEach(function (box) {
    var table = document.getElementById(box.getAttribute("data-table"));
    if (!table) return;
    var rows = Array.prototype.slice.call(table.tBodies[0].rows);
    var state = { f: "", q: "" };
    var count = box.querySelector("[data-count]");
    function apply() {
      var n = 0;
      rows.forEach(function (r) {
        var ok = true;
        if (state.f) {
          var p = state.f.split("=");
          ok = (" " + (r.getAttribute("data-" + p[0]) || "") + " ").indexOf(" " + p[1] + " ") >= 0;
        }
        if (ok && state.q) ok = r.textContent.toLowerCase().indexOf(state.q) >= 0;
        r.classList.toggle("hide", !ok);
        if (ok) n++;
      });
      if (count) count.textContent = n + " of " + rows.length;
      if (table.id==="timeline-stocks") table.dispatchEvent(new Event("desk-filter"));
    }
    box.querySelectorAll("button[data-filter]").forEach(function (b) {
      b.addEventListener("click", function () {
        box.querySelectorAll("button[data-filter]").forEach(function (x) { x.classList.remove("on");x.setAttribute("aria-pressed","false"); });
        b.classList.add("on");
        b.setAttribute("aria-pressed","true");
        state.f = b.getAttribute("data-filter");
        apply();
      });
    });
    var s = box.querySelector("[data-search]");
    if (s) s.addEventListener("input", function () { state.q = s.value.trim().toLowerCase(); apply(); });
    apply();
  });

  // sort on header click; data-v on a cell overrides its text
  document.querySelectorAll("th[data-sort]").forEach(function (th) {
    th.setAttribute("tabindex", "0");
    th.setAttribute("role", "button");
    th.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); th.click(); }
    });
    th.addEventListener("click", function () {
      var table = th.closest("table"), body = table.tBodies[0];
      var i = Array.prototype.indexOf.call(th.parentNode.children, th);
      var numeric = th.getAttribute("data-sort") === "n";
      var dir = th.getAttribute("data-dir") === "a" ? "d" : "a";
      th.parentNode.querySelectorAll("th").forEach(function (x) { x.removeAttribute("data-dir"); });
      th.setAttribute("data-dir", dir);
      th.parentNode.querySelectorAll("th").forEach(function (x) { x.removeAttribute("aria-sort"); });
      th.setAttribute("aria-sort", dir === "a" ? "ascending" : "descending");
      var rows = Array.prototype.slice.call(body.rows);
      function val(r) {
        var c = r.cells[i]; if (!c) return numeric ? -Infinity : "";
        var v = c.getAttribute("data-v"); if (v === null) v = c.textContent.trim();
        if (!numeric) return v.toLowerCase();
        var f = parseFloat(v); return isNaN(f) ? -Infinity : f;
      }
      rows.sort(function (a, b) {
        var x = val(a), y = val(b);
        if (numeric && x !== y && (x === -Infinity || y === -Infinity)) return x === -Infinity ? 1 : -1;
        return (x < y ? -1 : x > y ? 1 : 0) * (dir === "a" ? 1 : -1);
      });
      rows.forEach(function (r) { body.appendChild(r); });
    });
  });

  // connections: hovering a company lights its edges
  document.querySelectorAll("[data-co]").forEach(function (el) {
    var tk = el.getAttribute("data-co");
    function set(on) {
      document.querySelectorAll('line[data-tk="' + tk.replace(/"/g, "") + '"]').forEach(function (l) {
        l.classList.toggle("hot", on);
      });
    }
    el.addEventListener("pointerenter", function () { set(true); });
    el.addEventListener("pointerleave", function () { set(false); });
  });

  // sandbox: mark an edited dial
  document.querySelectorAll("input[data-live]").forEach(function (inp) {
    function mark() { inp.classList.toggle("changed", inp.value.trim() !== inp.getAttribute("data-live")); }
    inp.addEventListener("input", mark); mark();
  });
})();

// Earlier URLs land on their section; an explicit/bookmarked heading takes precedence.
(() => {
  const legacy=document.getElementById('company-forward');
  if(legacy){const u=new URL(legacy.href);if(u.origin===location.origin){if(location.hash)u.hash=location.hash;location.replace(u.href);}return;}
  const sections=document.getElementById('company-sections');
  if(!sections)return;
  const panels=[...document.querySelectorAll('[data-company-panel]')];
  function show(){
    let id='';try{id=decodeURIComponent(location.hash.slice(1));}catch(_){}
    const target=id&&document.getElementById(id);
    const key=target ? (target.closest('[data-company-panel]')?.dataset.companyPanel||'overview')
                     : (['thesis','timeline'].includes(sections.dataset.start)?sections.dataset.start:'overview');
    panels.forEach(el=>{el.hidden=el.dataset.companyPanel!==key;});
    sections.querySelectorAll('a').forEach(a=>{
      if(a.hash==='#company-'+key){a.classList.add('on');a.setAttribute('aria-current','location');}
      else{a.classList.remove('on');a.removeAttribute('aria-current');}
    });
    // Unhide before native deep-link navigation, including browser Back/Forward.
    if(target)requestAnimationFrame(()=>{
      if(target.matches('[data-company-panel]'))sections.scrollIntoView({block:'start'});
      else target.scrollIntoView({block:'start'});
    });
    window.dispatchEvent(new Event('resize'));
  }
  show();window.addEventListener('hashchange',show);
})();
