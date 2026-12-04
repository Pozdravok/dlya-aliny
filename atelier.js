(()=>{
 const stage=document.querySelector('.keepsake-stage');
 document.querySelectorAll('[data-desk-tab]').forEach(object=>object.addEventListener('click',()=>{
  document.querySelector(`[data-tab="${object.dataset.deskTab}"]`).click();
  window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
 }));
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&matchMedia('(pointer:fine)').matches){
  stage.addEventListener('pointermove',e=>{const r=stage.getBoundingClientRect();stage.style.setProperty('--desk-ry',((e.clientX-r.left)/r.width-.5)*5+'deg');stage.style.setProperty('--desk-rx',-((e.clientY-r.top)/r.height-.5)*3+'deg')});
  stage.addEventListener('pointerleave',()=>{stage.style.setProperty('--desk-ry','0deg');stage.style.setProperty('--desk-rx','0deg')});
 }
})();
