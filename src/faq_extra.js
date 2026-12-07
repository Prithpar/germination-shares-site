(function(){
  var inp=document.getElementById('fq-q'); if(!inp) return;
  var secs=[].slice.call(document.querySelectorAll('.fq-sec')), all=[].slice.call(document.querySelectorAll('.fq-sec details')), none=document.querySelector('.fq-none'), ct=document.getElementById('fq-ct');
  all.forEach(function(d){d._q=d.querySelector('summary').textContent; d._a=d.querySelector('p').innerHTML;});
  function esc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}
  function run(){
    var q=inp.value.trim().toLowerCase(), n=0;
    all.forEach(function(d){
      var s=d.querySelector('summary'), p=d.querySelector('p');
      var hit=!q||(d._q+' '+p.textContent).toLowerCase().indexOf(q)>-1;
      d.classList.toggle('hide',!hit); if(hit) n++;
      if(q) d.open=hit;
      if(q&&hit){var re=new RegExp('('+esc(q)+')','ig'); s.innerHTML=d._q.replace(re,'<mark>$1</mark>'); d.open=true;}
      else {s.textContent=d._q; if(!q) d.open=false;}
    });
    secs.forEach(function(sc){sc.classList.toggle('hide',!sc.querySelector('details:not(.hide)'));});
    none.classList.toggle('on',n===0); ct.textContent=q?(n+(n===1?' MATCH':' MATCHES')):all.length+' QUESTIONS';
    if(q) secs.forEach(function(sc){sc.classList.add('in');});
  }
  inp.addEventListener('input',run);
  var links=[].slice.call(document.querySelectorAll('.fq-side a'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id);});}});},{rootMargin:'-30% 0px -60% 0px'});
    secs.forEach(function(s){io.observe(s);});
  }
})();
