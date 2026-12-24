(function(){
document.querySelectorAll('form.lead').forEach(function(f){
  f.addEventListener('submit', async function(ev){
    ev.preventDefault();
    var msg=f.querySelector('.msg'); var btn=f.querySelector('button[type=submit]');
    var data={}; new FormData(f).forEach(function(v,k){data[k]=v});
    data.site=f.dataset.site;
    if(data.estimate){data.details=(data.details||'')+'\n[Estimator: '+data.estimate+']';}
    msg.className='msg'; msg.textContent='Sending...'; btn.disabled=true;
    try{
      var r=await fetch('/api/lead',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(data)});
      var j=await r.json().catch(function(){return {}});
      if(r.ok&&j.ok){msg.className='msg ok';msg.textContent=j.message||'Thanks! Your request was received.';f.reset();}
      else{msg.className='msg err';msg.textContent=j.message||'Something went wrong. Please try again.';}
    }catch(e){msg.className='msg err';msg.textContent='Network error. Please try again.';}
    btn.disabled=false;
  });
});
var est=document.getElementById('estimator');
if(est){
  var cfg=JSON.parse(est.dataset.cfg);
  var t=est.querySelector('[name=etype]'), q=est.querySelector('[name=eqty]'), out=est.querySelector('.out'), qv=est.querySelector('.qv');
  var use=document.getElementById('use-estimate');
  function calc(){
    var o=cfg.types[+t.value]; var n=+q.value; if(qv)qv.textContent=n.toLocaleString();
    var lo,hi;
    if(cfg.unit==='bedrooms'){lo=o[3]+o[1]*(n-1);hi=o[3]+o[2]*(n-1);}
    else if(o[1]===0&&o[2]===0){lo=o[3]*n*0.8;hi=o[3]*n*1.4;}
    else {lo=o[1]*n+o[3];hi=o[2]*n+o[3];}
    var f=function(x){return (Math.round(x/50)*50).toLocaleString('en-US')};
    var s='$'+f(lo)+' - $'+f(hi);
    out.textContent=s;
    est.dataset.result=o[0]+', '+n+' '+cfg.unit+': '+s;
    var lf=document.querySelectorAll('form.lead [name=estimate]'); lf.forEach(function(i){i.value=est.dataset.result});
  }
  t.addEventListener('change',calc); q.addEventListener('input',calc); calc();
  if(use){use.addEventListener('click',function(){var sel=document.querySelector('form.lead [name=project_type]'); if(sel){var want=cfg.types[+t.value][0];} document.getElementById('quote').scrollIntoView();});}
}
})();
