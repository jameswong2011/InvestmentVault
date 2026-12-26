(() => {
 const body=document.body, menu=document.querySelector('#desk-menu'),nav=document.querySelector('#desk-navigation');
 if(!body.classList.contains('published-desk')||!menu||!nav)return;
 const narrow=matchMedia('(max-width:850px)');
 function set(open){body.classList.toggle('menu-open',open);menu.setAttribute('aria-expanded',String(open));menu.textContent=open?'Close menu':'Menu';}
 menu.hidden=false;body.classList.add('menu-ready');menu.onclick=()=>set(!body.classList.contains('menu-open'));
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&body.classList.contains('menu-open')){set(false);menu.focus();}});
 nav.addEventListener('click',()=>set(false));narrow.addEventListener('change',()=>set(false));
 function tables(){
  document.querySelectorAll('main table').forEach(t=>{
   if(t.closest('.table-window,.scroll,.dr-scroll'))return;
   const box=document.createElement('div');box.className='table-window';t.before(box);box.append(t);
  });
  document.querySelectorAll('.table-window,.scroll').forEach(box=>{
   const wide=box.scrollWidth>box.clientWidth+1;
   if(wide){box.tabIndex=0;box.setAttribute('role','region');box.setAttribute('aria-label','Scrollable table');}
   else {box.removeAttribute('tabindex');box.removeAttribute('role');box.removeAttribute('aria-label');}
   let hint=box.previousElementSibling;
   if(wide&&narrow.matches&&(!hint||!hint.classList.contains('table-hint'))){hint=document.createElement('small');hint.className='table-hint';hint.textContent='Swipe or scroll for more columns →';box.before(hint);}
   if(hint?.classList.contains('table-hint'))hint.hidden=!wide||!narrow.matches;
  });
 }
 tables();const results=document.getElementById('sres');if(results)new MutationObserver(tables).observe(results,{childList:true});
 window.addEventListener('resize',tables);document.addEventListener('toggle',tables,true);
 document.querySelectorAll('main svg[viewBox]').forEach(svg=>{
  if(svg.viewBox.baseVal.width<600)return;
  let box=svg.parentElement;
  if(!box.classList.contains('viz')){box=document.createElement('div');svg.before(box);box.append(svg);}
  box.classList.add('chart-window');box.style.setProperty('--chart-detail',Math.min(1160,svg.viewBox.baseVal.width)+'px');
  const tools=document.createElement('div'),b=document.createElement('button'),o=document.createElement('output');
  tools.className='chart-tools';b.type='button';o.setAttribute('aria-live','polite');tools.append(b,o);box.before(tools);
  function size(detail){box.classList.toggle('chart-detail',detail);box.tabIndex=detail?0:-1;b.setAttribute('aria-pressed',String(detail));b.textContent=detail?'Fit chart':'Enlarge chart';o.textContent=detail?'Swipe horizontally for detail.':'';}
  size(false);b.onclick=()=>size(!box.classList.contains('chart-detail'));
  svg.addEventListener('click',e=>{if(!narrow.matches||e.target.closest('a'))return;const tip=e.target.closest('[data-tip]')?.dataset.tip||e.target.querySelector('title')?.textContent;if(tip)o.textContent=tip;});
 });
})();
