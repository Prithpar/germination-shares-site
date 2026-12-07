(function(){
  var inp=document.getElementById('c-amt'), rng=document.getElementById('c-rng'); if(!inp||!rng) return;
  var PRICE=150, MIN=7500, PERQ=500; /* sample: Shares the network can fill for new commitments per quarter */
  function fmt(n){return Math.round(n).toLocaleString('en-US');}
  function upd(v){
    v=Math.max(MIN,Math.min(1000000,Math.round(v/500)*500||MIN));
    var shares=Math.floor(v/PRICE), np=Math.max(2,Math.min(31,Math.round(shares/25)));
    var tranches=v>=50000?4:1, per=v/tranches, q=Math.max(1,Math.ceil(shares/PERQ)), qhi=Math.min(8,q+1);
    document.getElementById('o-sh').textContent=fmt(shares);
    document.getElementById('o-np').textContent=np;
    document.getElementById('o-fill').textContent=q>=4?'4+ qtrs':(q+'–'+(q+1)+' qtrs');
    var cells=document.querySelectorAll('.qbar div');
    for(var i=0;i<cells.length;i++){var on=i<tranches; cells[i].classList.toggle('on',on); cells[i].querySelector('b').textContent=on?'$'+fmt(per):'—';}
    document.getElementById('o-tr').textContent=tranches>1?'OPENS IN 4 QUARTERLY TRANCHES':'OPENS AT ONCE';
    return v;
  }
  rng.addEventListener('input',function(){inp.value=fmt(rng.value);upd(+rng.value);});
  inp.addEventListener('input',function(){var v=+inp.value.replace(/[^0-9]/g,'');if(v>=MIN){rng.value=Math.min(1000000,v);upd(v);}});
  inp.addEventListener('blur',function(){var v=upd(+inp.value.replace(/[^0-9]/g,''));inp.value=fmt(v);rng.value=v;});
  upd(+rng.value);
})();
