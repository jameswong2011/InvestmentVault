// Derived only from the same unrounded, audited table cells used for sorting.
// A dot is one issuer. Controls change the view, never the membership of the universe.
(() => {
  "use strict";
  const by = id => document.getElementById(id);
  const table=by("timeline-stocks"), root=by("market-map"), plot=by("mm-plot"), buttons=by("mm-buttons");
  if (!table || !root || !plot || !buttons) return;
  const labels=["1D","1W","1M","3M"];
  const rows=[...table.tBodies[0].rows].map(row => ({
    row, name:row.cells[0].innerText.trim(), link:row.cells[0].querySelector("a"),
    returns:labels.map((_,i) => {
      const raw=row.cells[i+2].getAttribute("data-v");
      return raw && raw.trim() && Number.isFinite(+raw) ? +raw : null;
    }),
  }));
  if (!rows.length) return;
  const svg=(tag,attrs,content)=>{
    const el=document.createElementNS("http://www.w3.org/2000/svg",tag);
    for (const [key,val] of Object.entries(attrs)) el.setAttribute(key,String(val));
    if (content!==undefined) el.textContent=content;
    plot.append(el);return el;
  };
  const fmt=n=>(n>0?"+":"")+n.toFixed(2)+"%";
  const median=v=>(v[(v.length-1)>>1]+v[v.length>>1])/2;
  const values=i=>rows.map(r=>r.returns[i]).filter(Number.isFinite).sort((a,b)=>a-b);
  const span=(t,c)=>{const s=document.createElement("span");s.textContent=t;s.className=c||"";return s;};
  labels.forEach((name,i)=>{
    const vals=values(i),n=vals.length, up=vals.filter(v=>v>0).length,down=vals.filter(v=>v<0).length;
    const row=document.createElement("div");
    row.className="mm-horizon";
    const bar=span("","mm-strip");
    for(const [v,cls] of [[up,"up"],[n-up-down,"flat"],[down,"down"]]){
      const part=span("",cls);part.style.flex=String(v);bar.append(part);
    }
    const text=n?up+" ↑  "+(n-up-down)+" =  "+down+" ↓":"No data";
    row.append(span(name),bar,span(text),span(n?fmt(median(vals)):"—",n && median(vals)<0?"loss":""));
    row.title=name+": "+n+" valid, "+(rows.length-n)+" unavailable";
    by("mm-breadth").append(row);
    // Magnitudes compare within columns; unlike the graphic the number is never clipped.
    const max=n?Math.max(Math.abs(vals[0]),Math.abs(vals[n-1])):0;
    if(max)for(const r of rows){
      const v=r.returns[i];if(!v)continue;
      const td=r.row.cells[i+2];
      td.classList.add("mm-value",v<0?"loss":"gain");
      td.style.setProperty("--mm-fill",(100*Math.abs(v)/max).toFixed(2)+"%");
    }
  });

  const info=by("mm-detail");
  let current=null;
  function resetDetail(){
    if(current)current.setAttribute("aria-pressed","false");
    current=null;
    info.textContent="Select a dot or use the arrow keys. Returns overlap; these are not trade signals.";
  }
  function choose(r) {
    if(current)current.setAttribute("aria-pressed","false");
    current=r.dot;
    current.setAttribute("aria-pressed","true");
    info.replaceChildren(document.createTextNode(current.getAttribute("aria-label")+" · "));
    if(r.link){const link=r.link.cloneNode(false);link.textContent="Timeline →";info.append(link);}
  }
  const group=(x,y)=>x===null||y===null?"missing":x===0||y===0?"flat":x>0?(y>0?"up":"pull"):y>0?"bounce":"down";
  function sync(){
    resetDetail();
    const visible=rows.filter(r=>r.dot && !r.row.classList.contains("hide"));
    for(const r of rows)if(r.dot){
      const hidden=r.row.classList.contains("hide");
      r.dot.classList.toggle("mm-muted",hidden);
      r.dot.setAttribute("aria-hidden",String(hidden));
      r.dot.setAttribute("tabindex",visible[0]===r?"0":"-1");
    }
    const n=rows.filter(r=>r.dot).length;
    by("mm-coverage").textContent=rows.length+" names · "+n+" paired · "+visible.length+" highlighted. Breadth bars cover the full list.";
  }
  function draw() {
    const i=Number(by("mm-y").value);
    plot.replaceChildren();
    const pair=rows.filter(r=>r.returns[3]!==null && r.returns[i]!==null);
    const limit=j=>Math.max(5,5*Math.ceil(Math.max(0,...pair.map(r=>Math.abs(r.returns[j])))/5));
    const xmax=limit(3),ymax=limit(i),cx=256,cy=94,dx=211,dy=75;
    svg("line",{x1:cx-dx-4,x2:cx+dx+4,y1:cy,y2:cy});
    svg("line",{y1:cy-dy-6,y2:cy+dy+6,x1:cx,x2:cx});
    for(const s of [-1,1]){
      svg("text",{x:cx+s*(dx+24),y:cy+4,"text-anchor":"middle"},s*xmax+"%");
      svg("text",{x:cx,y:cy+s*(dy+10)+4,"text-anchor":"middle"},-s*ymax+"%");
    }
    for(const r of rows){
      r.dot=null;
      const x=r.returns[3],y=r.returns[i],cls=r.row.dataset.regime=group(x,y);
      if(cls==="missing")continue;
      const desc=r.name+" · "+labels[i]+" "+fmt(y)+" · 3M "+fmt(x);
      r.dot=svg("circle",{cx:cx+dx*x/xmax,cy:cy-dy*y/ymax,r:4.6,role:"button",class:cls,
                   tabindex:-1,"aria-pressed":"false","aria-label":desc,"data-tk":r.name});
      r.dot.addEventListener("click",()=>choose(r));
      r.dot.addEventListener("focus",()=>choose(r));
      r.dot.addEventListener("pointerenter",e=>{if(e.pointerType==="mouse")choose(r);});
      r.dot.addEventListener("keydown",e=>{
        if([" ","Enter"].includes(e.key)){e.preventDefault();choose(r);return;}
        if(!["ArrowLeft","ArrowRight","ArrowUp","ArrowDown"].includes(e.key))return;
        e.preventDefault();
        const visible=rows.filter(a=>a.dot && !a.row.classList.contains("hide"))
          .sort((a,b)=>a.returns[3]-b.returns[3]);
        const k=visible.indexOf(r),step=["ArrowLeft","ArrowDown"].includes(e.key)?-1:1;
        const target=visible[(k+step+visible.length)%visible.length];
        if(!target)return;
        r.dot.setAttribute("tabindex","-1");target.dot.setAttribute("tabindex","0");target.dot.focus();
      });
    }
    for(const b of buttons.querySelectorAll("[data-group]")){
      const n=rows.filter(r=>r.row.dataset.regime===b.dataset.group).length;
      b.querySelector("span").textContent=String(n);
      if(b.classList.contains("on") && !n)buttons.querySelector("[data-filter='']").click();
      b.hidden=n===0;
    }
    const active=buttons.querySelector(".on");
    if(active && active.dataset.group)active.click();else sync();
  }
  table.addEventListener("desk-filter",sync);
  by("mm-y").addEventListener("change",draw);
  root.hidden=false;buttons.hidden=false;draw();
})();
