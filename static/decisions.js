// Read-only progressive enhancement. Never send filters, case text or positions off-page.
(() => {
  const root = document.getElementById("decision-board");
  if (!root) return;
  const by = (id) => document.getElementById(id);
  const search = by("dr-search"), tier = by("dr-tier");
  if (!search || !tier) return;
  const cases = [...root.querySelectorAll(".dr-case")];
  const params = new URLSearchParams(location.search);
  search.value = (params.get("tk") || "").slice(0,32);
  tier.value = params.get("tier") || "";
  function filter() {
    const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    cases.forEach(c => {
      const hay = c.dataset.drSearch.toLowerCase();
      c.hidden = Boolean(tier.value && c.dataset.drTier !== tier.value) || !terms.every(t => hay.includes(t));
      if (!c.hidden) count++;
    });
    by("dr-count").textContent = count + " of " + cases.length + " cases";
    by("dr-empty").hidden = count !== 0 || !cases.length;
  }
  function reset(){search.value = "";tier.value = "";filter();}
  function jump() {
    const key = location.hash.slice(1);
    if(key==="queue" && by("queue")) by("queue").open=true;
    const target = /^decision-[0-9]+$/.test(key) && by(key);
    if(!target) return;
    if(target.hidden) reset();
    target.open = true;
    target.scrollIntoView({block:"start"});
  }
  by("dr-reset").addEventListener("click",reset);
  tier.addEventListener("change",filter);
  search.addEventListener("input",filter);
  const matrix = by("dr-matrix-search");
  matrix.addEventListener("input",() => {
    root.querySelectorAll("[data-matrix-name]").forEach(row => {
      row.hidden = !row.dataset.matrixName.toLowerCase().includes(matrix.value.trim().toLowerCase());
    });
  });
  root.addEventListener("click",e => {
    const cell=e.target.closest(".dr-tile");
    if(cell){
      const selected=root.querySelector('.dr-tile[aria-pressed="true"]');
      if(selected)selected.setAttribute("aria-pressed","false");
      cell.setAttribute("aria-pressed","true");
      by("dr-cell").textContent=cell.getAttribute("aria-label");
      const row=cell.closest("tr");
      const link=row.querySelector("a").cloneNode(true);
      link.textContent="Open "+row.dataset.matrixName+" evidence ledger →";
      by("dr-ledger").replaceChildren(link);
    }
    const a=e.target.closest("a[href^='#decision-']");
    if(a && a.hash===location.hash) jump();
  });
  filter(); jump(); window.addEventListener("hashchange",jump);
})();
