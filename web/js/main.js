(function(){
const {$,toast,closeModal,navigate}=VS;
VS.actions['close-modal']=()=>closeModal();
document.addEventListener('click',e=>{const nav=e.target.closest('[data-page]');if(nav){navigate(nav.dataset.page);return}const a=e.target.closest('[data-action]');if(a){VS.actions[a.dataset.action]?.(a);return}if(e.target===$('#modalBackdrop'))closeModal()});
document.addEventListener('submit',e=>{const handler=VS.forms[e.target.id];if(handler){e.preventDefault();handler(e.target)}});
document.addEventListener('change',e=>VS.onChange.forEach(f=>f(e)));
document.addEventListener('input',e=>VS.onInput.forEach(f=>f(e)));
$('#mobileMenu').onclick=()=>document.body.classList.toggle('nav-open');$('#logoutBtn').onclick=()=>VSAuth.logout();$('#notificationBtn').onclick=()=>toast('No new notifications in this demo.');
VSAuth.init();
})();
