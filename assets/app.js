document.documentElement.classList.add('js');
addEventListener('DOMContentLoaded',()=>{
 const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12});
 document.querySelectorAll('.rv').forEach((el,i)=>{if(!el.style.getPropertyValue('--d'))el.style.setProperty('--d',(i%4)*90+'ms');io.observe(el)});
 const pr=document.querySelector('.prog');
 const f=()=>{const h=document.documentElement;pr.style.transform='scaleX('+(h.scrollTop/(h.scrollHeight-h.clientHeight||1))+')'};
 addEventListener('scroll',f,{passive:true});f();
});