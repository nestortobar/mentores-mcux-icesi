(()=>{
const $=id=>document.getElementById(id), root=document.documentElement, dlg=$('dlg');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let cur=0, opener=null;
const setHash=h=>{try{history.replaceState(null,'',h||location.pathname+location.search)}catch(e){}};
document.querySelectorAll('.art[data-slug]').forEach(a=>{const m=MENTORS.find(x=>x.slug===a.dataset.slug); if(m&&m.photo){const img=new Image(); img.alt=''; img.src=m.photo; a.append(img)}});
function fill(el,items){el.replaceChildren(...items.map(t=>{const li=document.createElement('li');li.textContent=t;return li}))}
function render(i,dir){
  cur=(i+MENTORS.length)%MENTORS.length; const m=MENTORS[cur], n=MENTORS.length;
  const art=$('d-art'); art.className='art t'+m.tone;
  const ini=document.createElement('span'); ini.className='ini'; ini.textContent=m.ini; ini.setAttribute('aria-hidden','true');
  art.replaceChildren(ini);
  if(m.photo){const img=new Image(); img.alt='Foto de '+m.name; img.src=m.photo; art.append(img)}
  $('d-name').textContent=m.name; const flag=document.createElement('i'); flag.className='flag f-'+m.cc; flag.setAttribute('aria-hidden','true'); $('d-country').replaceChildren(flag,m.country); $('d-role').textContent=m.role;
  fill($('d-courses'),m.courses); fill($('d-high'),m.high);
  $('d-bio').textContent=m.bio; $('d-company').textContent=m.company; $('d-headline').textContent='En LinkedIn: '+m.headline;
  $('d-li').href=m.li;
  const p=MENTORS[(cur-1+n)%n], x=MENTORS[(cur+1)%n];
  $('d-pn').textContent=p.name.split(' ')[0]; $('d-nn').textContent=x.name.split(' ')[0];
  $('d-prev').setAttribute('aria-label','Mentor anterior: '+p.name); $('d-next').setAttribute('aria-label','Mentor siguiente: '+x.name);
  $('d-count').textContent=(cur+1)+' de '+n;
  $('info').scrollTop=0; $('pane').scrollTop=0;
  // Solo se anima con clic o gesto; con teclado el cambio es inmediato.
  if(dir&&!reduce) $('pane').animate([{opacity:0,transform:`translateX(${dir*22}px)`},{opacity:1,transform:'none'}],{duration:240,easing:'cubic-bezier(.23,1,.32,1)'});
  setHash('#'+m.slug);
}
function open(i,from){opener=from; render(i); if(!dlg.open){dlg.showModal(); root.classList.add('locked')} $('d-name').focus({preventScroll:true})}
dlg.addEventListener('close',()=>{root.classList.remove('locked'); setHash(''); const c=document.querySelector(`.card[data-i="${cur}"]`);
  const back=opener&&opener.classList.contains('card')?c:opener; back&&back.focus({preventScroll:false})});
document.querySelectorAll('[data-i]').forEach(b=>b.addEventListener('click',()=>open(+b.dataset.i,b)));
$('d-close').onclick=()=>dlg.close();
$('d-prev').onclick=e=>render(cur-1,e.detail?-1:0);
$('d-next').onclick=e=>render(cur+1,e.detail?1:0);
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
dlg.addEventListener('keydown',e=>{
  if(e.altKey||e.ctrlKey||e.metaKey)return;
  const k={ArrowLeft:()=>render(cur-1),ArrowRight:()=>render(cur+1),Home:()=>render(0),End:()=>render(MENTORS.length-1)}[e.key];
  if(k){e.preventDefault();k()}
});
let sx=0,sy=0;
$('pane').addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
$('pane').addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;
  if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.6) render(cur+(dx<0?1:-1),dx<0?1:-1)},{passive:true});
document.querySelectorAll('[data-scroll]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();$(a.dataset.scroll).scrollIntoView({behavior:reduce?'auto':'smooth'})}));
if('IntersectionObserver'in window){
  root.classList.add('js');
  const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{rootMargin:'0px 0px -6% 0px'});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
  const fab=document.querySelector('.fab'), seen=new Map();
  const f=new IntersectionObserver(es=>{es.forEach(x=>seen.set(x.target,x.isIntersecting));fab.classList.toggle('show',![...seen.values()].some(Boolean))});
  document.querySelectorAll('.hero,.close').forEach(el=>f.observe(el));
}else document.querySelector('.fab').classList.add('show');
function fromHash(){const i=MENTORS.findIndex(m=>'#'+m.slug===location.hash); if(i>=0)open(i,null)}
addEventListener('hashchange',fromHash); fromHash();
})();
