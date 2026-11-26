
function toggleNav(){document.querySelector('.sidebar').classList.toggle('open');}
document.addEventListener('click',(e)=>{
  const sb=document.querySelector('.sidebar'); const btn=document.querySelector('.menu-btn');
  if(window.innerWidth<=900 && sb.classList.contains('open') && !sb.contains(e.target) && btn && !btn.contains(e.target)){sb.classList.remove('open');}
});
