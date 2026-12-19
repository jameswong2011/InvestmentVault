document.querySelectorAll('#keywords .pill').forEach(p=>p.addEventListener('click',()=>{
 const c=document.getElementById('kw-'+p.dataset.id);if(c){c.hidden=!c.hidden;p.setAttribute('aria-pressed',String(!c.hidden));}
}));
