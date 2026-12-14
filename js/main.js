(function(){
var btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
function set(o){nav.classList.toggle('open',o);btn.setAttribute('aria-expanded',o);btn.querySelector('.label').textContent=o?'Close':'Menu';document.body.style.overflow=o?'hidden':''}
btn.addEventListener('click',function(){set(!nav.classList.contains('open'))});
nav.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false)});
var lb=document.getElementById('lightbox');
if(lb){document.querySelectorAll('.thumb').forEach(function(t){t.addEventListener('click',function(){
document.getElementById('lb-content').innerHTML=t.innerHTML;lb.showModal()})});
lb.querySelector('.close').addEventListener('click',function(){lb.close()});
lb.addEventListener('click',function(e){if(e.target===lb)lb.close()})}
var s=document.getElementById('service'),q=new URLSearchParams(location.search).get('service');
if(s&&q){for(var i=0;i<s.options.length;i++){if(s.options[i].text===q)s.selectedIndex=i}}
})();
