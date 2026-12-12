(()=>{const by=id=>document.getElementById(id), query=new URLSearchParams(location.search);
 const research=by('filter-research');if(research){research.value=query.get('tk')||'';
 const filter=()=>document.querySelectorAll('.research-row').forEach(r=>{r.hidden=!r.textContent.toLowerCase().includes(research.value.trim().toLowerCase());});
 research.addEventListener('input',filter);filter();}
 const kind=by('filter-kind'),text=by('filter-event');if(!kind||!text)return;
 const filter=()=>{let label=null,shown=false;
 document.querySelectorAll('.stream .daymark,.stream article.ev').forEach(el=>{
 if(el.classList.contains('daymark')){if(label)label.hidden=!shown;label=el;shown=false;}
 else{el.hidden=Boolean(kind.value&&!el.classList.contains(kind.value))||!el.textContent.toLowerCase().includes(text.value.trim().toLowerCase());if(!el.hidden)shown=true;}});
 if(label)label.hidden=!shown;};kind.addEventListener('change',filter);text.addEventListener('input',filter);
})();
