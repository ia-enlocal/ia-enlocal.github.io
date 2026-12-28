{const D=document,$=s=>D.querySelector(s),P=[...D.querySelectorAll('.paso')],N=P.length,K='guia-'+D.body.dataset.id,di=t=>{$('#voz').textContent=t};
// 0 = portada, 1..N = pasos, N+1 = final. Sin JavaScript se ven todos los pasos seguidos.
let v=0;try{v=Math.min(N,+localStorage.getItem(K)||0)}catch{}
const pon=(x,foco)=>{v=x;try{localStorage.setItem(K,x>N?0:x)}catch{}
$('#inicio').hidden=x>0;P.forEach((p,i)=>p.hidden=i+1!==x);$('#fin').hidden=x<=N;$('.tira').hidden=x===0||x>N;$('.prog i').style.width=Math.min(100,x/(N+1)*100+(x>N?100:0))+'%';
if(foco){scrollTo(0,0);(x>N?$('#fin'):x?P[x-1]:$('.empezar')).focus({preventScroll:true})}};
$('.empezar').onclick=()=>pon(1,1);$('.otravez').onclick=()=>pon(0,1);
P.forEach((p,i)=>{p.querySelector('.sig').onclick=()=>pon(i+2,1);const a=p.querySelector('.atras');if(a)a.onclick=()=>pon(i,1);const t=p.querySelector('.salta');if(t)t.onclick=()=>pon(i+1+ +t.dataset.n,1)});
const L=$('#lupa');D.querySelectorAll('.amp').forEach(b=>b.onclick=()=>{const q=L.querySelector('img'),o=b.firstChild;q.src=o.src;q.alt=o.alt;L.showModal()});$('.tanca').onclick=()=>L.close();
D.querySelectorAll('.copiar').forEach(b=>b.onclick=async()=>{const e=b.previousElementSibling;try{await navigator.clipboard.writeText(e.textContent);b.textContent='Copiado';di('Copiado')}catch{const r=D.createRange();r.selectNodeContents(e);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Seleccionado: cópialo'}setTimeout(()=>b.textContent='Copiar',2500)});
$('.compartir').onclick=async e=>{const u=location.href.split('#')[0],b=e.currentTarget;try{if(navigator.share)await navigator.share({title:D.title,url:u});else{await navigator.clipboard.writeText(u);b.textContent='Enlace copiado';di('Enlace copiado')}}catch{}};
pon(v)}
