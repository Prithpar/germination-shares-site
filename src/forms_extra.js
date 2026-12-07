(function(){
  document.querySelectorAll('form.fm').forEach(function(f){
    f.addEventListener('submit',function(e){e.preventDefault(); var c=f.closest('.card'); c.classList.add('sent'); var t=c.querySelector('.thanks'); if(t){t.setAttribute('tabindex','-1'); t.focus();}});
  });
  var h=(location.hash||'').replace('#','');
  if(h==='nonprofit'){var r=document.getElementById('as-npo'); if(r) r.checked=true;}
  if(h==='volunteer'){var v=document.getElementById('as-vol'); if(v) v.checked=true;}
})();
