(async function () {
  const $=id=>document.getElementById(id), el=(t,text)=>{const n=document.createElement(t);n.textContent=text;return n;};
  const a=(row)=>{const n=el('a',row.h);n.href=row.u;return n;};
  const qs=new URLSearchParams(location.search), timeline=$('catalog').dataset.timeline==='1';
  try{
    const res=await fetch('catalog.json');if(!res.ok)throw Error();const all=await res.json(),by=new Map(all.map(r=>[r.p,r]));
    function opts(id,vs){if(!$(id))return;for(const [v,t] of vs){const o=el('option',t);o.value=v;$(id).append(o);}}
    const research=all.filter(r=>r.k==='research');
    opts('month',[...new Set(research.map(r=>r.d.slice(0,7)||'undated'))].sort().reverse().map(v=>[v,v]));
    opts('source_type',[...new Set(research.map(r=>r.t||'~'))].sort().map(v=>[v,v==='~'?'Unspecified':v]));
    opts('related',all.filter(r=>r.k!=='research').map(r=>[r.p,r.h]));
    for(const id of ['q','month','source_type','related'])if($(id))$(id).value=qs.get(id)||'';
    let page=Math.max(1,Number(qs.get('page'))||1);
    function draw(){
      const val=id=>$(id)?$(id).value:'',terms=val('q').trim().toLowerCase().split(/\s+/).filter(Boolean),rel=val('related');
      let rows=(timeline?research:all).filter(r=>(!qs.get('kind')||r.k===qs.get('kind'))&&terms.every(t=>(r.p+' '+r.tk).toLowerCase().includes(t))&&(!val('month')||(r.d.slice(0,7)||'undated')===val('month'))&&(!val('source_type')||(r.t||'~')===val('source_type'))&&(!rel||(rel==='unlinked'?r.subjects.length===0:r.subjects.includes(rel))));
      if(timeline)rows.sort((a,b)=>b.d.localeCompare(a.d)||a.h.localeCompare(b.h));
      const pages=Math.max(1,Math.ceil(rows.length/40));page=Math.min(page,pages);const box=$('catalog-rows');box.replaceChildren();
      for(const row of rows.slice((page-1)*40,page*40)){
        const line=el('article','');line.className='card';const title=el('h3','');title.append(a(row));line.append(title);
        line.append(el('p',timeline?(row.d||'Undated')+' · '+(row.t||'Unspecified'):row.k+' · '+row.outgoing+' outgoing links · '+row.incoming+' backlinks'));
        if(timeline&&row.subjects.length){const p=el('p','Linked notes: ');row.subjects.slice(0,4).forEach((k,i)=>{if(i)p.append(' · ');p.append(a(by.get(k)));});line.append(p);}
        box.append(line);
      }
      $('catalog-status').textContent=rows.length+' notes · page '+page+' of '+pages;$('newer').disabled=page===1;$('older').disabled=page===pages;
      for(const id of ['q','month','source_type','related']){if(val(id))qs.set(id,val(id));else qs.delete(id);}
      if(page>1)qs.set('page',page);else qs.delete('page');history.replaceState(null,'',location.pathname+(qs.toString()?'?'+qs:''));
    }
    for(const id of ['q','month','source_type','related'])if($(id))$(id).addEventListener(id==='q'?'input':'change',()=>{page=1;draw();});
    $('newer').onclick=()=>{page--;draw();};$('older').onclick=()=>{page++;draw();};draw();
  }catch(_){$('catalog-status').textContent='The published index could not be loaded.';}
})();
