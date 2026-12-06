(function(){
  'use strict';
  var doc=document, reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  doc.documentElement.classList.remove('no-js');

  // mobile nav
  var burger=doc.querySelector('.burger'), nav=doc.getElementById('main-nav');
  if(burger&&nav){
    burger.addEventListener('click',function(){
      var open=nav.classList.toggle('open'); burger.setAttribute('aria-expanded',open);
    });
    nav.addEventListener('click',function(e){ if(e.target.tagName==='A'){nav.classList.remove('open');burger.setAttribute('aria-expanded','false');} });
    doc.addEventListener('keydown',function(e){ if(e.key==='Escape'){nav.classList.remove('open');burger.setAttribute('aria-expanded','false');} });
  }

  // reveal on scroll
  var els=[].slice.call(doc.querySelectorAll('.rv'));
  if('IntersectionObserver' in window && !reduce){
    var io=new IntersectionObserver(function(en){ en.forEach(function(x){ if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);} }); },{threshold:.08,rootMargin:'0px 0px -6% 0px'});
    els.forEach(function(el){io.observe(el);});
  } else { els.forEach(function(el){el.classList.add('in');}); }

  // card pointer glow
  doc.addEventListener('pointermove',function(e){
    var c=e.target.closest&&e.target.closest('.card'); if(!c) return;
    var r=c.getBoundingClientRect(); c.style.setProperty('--mx',(e.clientX-r.left)+'px'); c.style.setProperty('--my',(e.clientY-r.top)+'px');
  },{passive:true});

  // filters (apps page)
  var fb=doc.querySelectorAll('.filters button');
  if(fb.length){
    fb.forEach(function(b){ b.addEventListener('click',function(){
      fb.forEach(function(x){x.setAttribute('aria-pressed','false');}); b.setAttribute('aria-pressed','true');
      var f=b.getAttribute('data-f');
      doc.querySelectorAll('[data-cat]').forEach(function(a){ a.classList.toggle('hidden', f!=='all' && a.getAttribute('data-cat').split(' ').indexOf(f)<0); });
      doc.querySelectorAll('[data-group]').forEach(function(g){ g.classList.toggle('hidden', !g.querySelector('[data-cat]:not(.hidden)')); });
    }); });
  }

  // contact form -> opens the visitor's own mail app (no backend, no tracking)
  var form=doc.getElementById('contact-form');
  if(form){
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var n=form.name.value.trim(), em=form.email.value.trim(), t=form.topic.value, m=form.message.value.trim();
      var body=m+'\n\n— '+n+(em?' ('+em+')':'');
      location.href='mailto:'+form.getAttribute('data-to')+'?subject='+encodeURIComponent('['+t+'] '+n)+'&body='+encodeURIComponent(body);
    });
  }

  // starfield
  var cv=doc.getElementById('stars');
  if(cv&&cv.getContext){
    var ctx=cv.getContext('2d'), W,H,dpr=Math.min(window.devicePixelRatio||1,2), stars=[], raf=null, mx=0,my=0;
    function size(){ W=cv.width=innerWidth*dpr; H=cv.height=innerHeight*dpr; cv.style.width=innerWidth+'px'; cv.style.height=innerHeight+'px';
      var n=Math.round(Math.min(160,innerWidth*innerHeight/9000)); stars=[];
      for(var i=0;i<n;i++) stars.push({x:Math.random()*W,y:Math.random()*H,z:Math.random()*.9+.1,tw:Math.random()*6.28,s:Math.random()*1.3+.3,c:Math.random()<.22?'94,231,255':(Math.random()<.4?'155,140,255':'225,228,255')});
    }
    function draw(t){
      ctx.clearRect(0,0,W,H);
      var sy=(window.scrollY||0)*dpr;
      for(var i=0;i<stars.length;i++){ var s=stars[i];
        var y=((s.y - sy*s.z*.18)%H+H)%H, x=s.x+mx*s.z*10*dpr;
        var a=.25+.55*s.z*(.55+.45*Math.sin(t/900+s.tw));
        ctx.beginPath(); ctx.fillStyle='rgba('+s.c+','+a.toFixed(3)+')'; ctx.arc(x,y,s.s*dpr*s.z+.3,0,6.283); ctx.fill();
      }
      if(!reduce) raf=requestAnimationFrame(draw);
    }
    size(); draw(0);
    addEventListener('resize',function(){size(); if(reduce) draw(0);});
    if(!reduce){
      addEventListener('pointermove',function(e){mx=(e.clientX/innerWidth-.5);my=(e.clientY/innerHeight-.5);},{passive:true});
      doc.addEventListener('visibilitychange',function(){ if(doc.hidden){cancelAnimationFrame(raf);} else {raf=requestAnimationFrame(draw);} });
    } else { addEventListener('scroll',function(){draw(0);},{passive:true}); }
  }
  var y=doc.getElementById('yr'); if(y) y.textContent=new Date().getFullYear();
})();
