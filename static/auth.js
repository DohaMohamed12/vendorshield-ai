(function(){
const permissions={Admin:['dashboard','vendors','assessments','questionnaire','documents','analysis','reports','audit','users','settings'],Analyst:['dashboard','vendors','assessments','questionnaire','documents','analysis','reports','audit'],Vendor:['questionnaire','documents']};
let user=null;
const $=id=>document.getElementById(id);
function renderLogin(){
  const root=$('loginScreen');
  root.innerHTML=`<div class="login-art"><div class="login-art-overlay"></div><div class="login-brand"><span class="brand-mark">⬡</span><span><b>VendorShield <em>AI</em></b><small>THIRD-PARTY RISK INTELLIGENCE</small></span></div><div class="login-copy"><span class="eyebrow">SECURE YOUR SUPPLY CHAIN</span><h1>Trust, but<br><span>verify.</span></h1><p>One workspace to assess vendors, uncover security gaps, and make risk visible.</p><div class="login-stat-row"><div><b>360°</b><small>Risk visibility</small></div><div><b>RBAC</b><small>Role-aware access</small></div><div><b>AI-ready</b><small>Evidence intelligence</small></div></div></div><div class="image-credit">VENDOR RISK · SECURITY OPERATIONS</div></div><div class="login-panel"><div class="login-form-wrap"><div class="mobile-brand"><span class="brand-mark">⬡</span><b>VendorShield <em>AI</em></b></div><span class="eyebrow">WELCOME BACK</span><h2>Sign in to your workspace</h2><p class="muted">Use the account your administrator created.</p><form id="loginForm"><label for="loginEmail">Email address</label><input id="loginEmail" type="email" autocomplete="username" required><label for="loginPassword">Password</label><input id="loginPassword" type="password" autocomplete="current-password" required><p id="loginError" class="form-error" role="alert"></p><button class="btn btn-primary full" type="submit">Sign in <span>→</span></button></form><div class="login-note">Access is role-based. Sign-in attempts are recorded.</div></div></div>`;
  $('loginForm').onsubmit=async e=>{
    e.preventDefault();$('loginError').textContent='';
    try{const u=await VSApi.request('/api/login',{method:'POST',body:{email:$('loginEmail').value,password:$('loginPassword').value}});enter(u)}
    catch(err){$('loginError').textContent=err.message}
  };
}
function enter(u){
  const name=u.email.split('@')[0];
  user={id:u.id,name,email:u.email,vendorId:u.vendor_id,role:u.role[0].toUpperCase()+u.role.slice(1),initials:name.slice(0,2).toUpperCase()};
  $('loginScreen').classList.add('hidden');$('appShell').classList.remove('hidden');
  $('sideName').textContent=user.name;$('sideRole').textContent=user.role;$('sideAvatar').textContent=user.initials;$('topAvatar').textContent=user.initials;
  document.querySelectorAll('.nav-item').forEach(b=>b.classList.toggle('hidden',!permissions[user.role].includes(b.dataset.page)));
  window.VSApp.navigate(user.role==='Vendor'?'questionnaire':'dashboard');
}
function showLogin(){user=null;$('pageContent').innerHTML='';$('appShell').classList.add('hidden');$('loginScreen').classList.remove('hidden');renderLogin()}
async function logout(){try{await VSApi.request('/api/logout',{method:'POST'})}catch(e){}showLogin()}
function can(page){return !!user&&permissions[user.role].includes(page)}
async function init(){try{enter(await VSApi.request('/api/me'))}catch(e){showLogin()}}
window.VSAuth={get user(){return user},can,logout,showLogin,init};
})();
