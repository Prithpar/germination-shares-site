(function(){
  var f=document.getElementById('rg-form'); if(!f) return;
  var rec=document.getElementById('rg-rec'), inp=document.getElementById('rg-id'), body=rec;
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var v=(inp.value||'').trim().toUpperCase().replace(/\s+/g,'');
    rec.classList.toggle('miss', v!=='GS-2027-004812');
    body.classList.remove('flash'); void body.offsetWidth; body.classList.add('flash');
  });
})();
