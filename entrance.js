/* Demonstration only. This client-side screen is not server authentication.
   Never publish private customer content behind this demonstration gate. */
(()=>{
 const gate=document.querySelector('#entrance'),content=document.querySelector('#greeting-content');
 const input=document.querySelector('#entrance-answer'),error=document.querySelector('#entrance-error');
 const normalize=s=>s.normalize('NFKC').toLocaleLowerCase('ru').replace(/ё/g,'е').replace(/[.,!?]+$/g,'').trim().replace(/\s+/g,' ');
 const unlock=()=>{content.inert=false;content.removeAttribute('aria-hidden');document.body.classList.remove('entrance-locked');gate.classList.add('leaving');setTimeout(()=>{gate.hidden=true;document.querySelector('[data-desk-tab=letter]').focus({preventScroll:true})},650)};
 try{if(sessionStorage.getItem('greeting-demo-open')==='yes')unlock()}catch{}
 document.querySelector('#entrance-form').addEventListener('submit',e=>{
  e.preventDefault();
  if(!['на набережной','у набережной','набережная'].includes(normalize(input.value))){error.textContent='Кажется, это другое место. Попробуй вспомнить ещё раз ♡';input.setAttribute('aria-invalid','true');return}
  error.textContent='Да, это наше место. Открываю твой сюрприз…';input.removeAttribute('aria-invalid');
  try{sessionStorage.setItem('greeting-demo-open','yes')}catch{}
  unlock();
 });
 input.addEventListener('input',()=>{error.textContent='';input.removeAttribute('aria-invalid')});
})();
