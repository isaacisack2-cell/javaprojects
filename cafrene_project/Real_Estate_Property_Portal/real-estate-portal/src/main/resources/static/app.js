const API = '/api';
let authTab = 'login';
const grid = document.querySelector('#listingGrid');
const money = n => new Intl.NumberFormat('en-TZ',{style:'currency',currency:'TZS',maximumFractionDigits:0}).format(n || 0);
async function request(url, options={}) {
  const response = await fetch(API + url, {credentials:'same-origin',headers:{'Content-Type':'application/json',...(options.headers||{})},...options});
  const data = response.status === 204 ? null : await response.json().catch(()=>({}));
  if (!response.ok) throw new Error(data.error || data.message || 'Request failed');
  return data;
}
function safe(value=''){return String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
async function loadListings(){
  grid.innerHTML='<p>Loading properties…</p>';
  try {
    const q = encodeURIComponent(document.querySelector('#search').value.trim());
    const type = encodeURIComponent(document.querySelector('#type').value);
    const properties = await request(`/properties/search?q=${q}&type=${type}`);
    if(!properties.length){grid.innerHTML='<p>No approved properties yet. Register as a seller and submit a listing.</p>';return;}
    grid.innerHTML=properties.map(p=>`<article class="property-card">
      <img src="${safe(p.coverImageUrl || 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800')}" alt="Property image">
      <div class="property-info"><span class="tag">${safe(p.propertyType)}</span><h3>${safe(p.title)}</h3>
      <p class="muted">⌖ ${safe(p.location)}</p><div class="price">${money(p.price)}</div>
      <p class="muted">${p.bedrooms||0} bedrooms · ${p.bathrooms||0} bathrooms</p>
      <button class="outline" onclick="viewProperty(${p.id})">View details</button></div></article>`).join('');
  } catch(e){grid.innerHTML=`<p>${safe(e.message)}. Make sure the application and database are running.</p>`;}
}
window.viewProperty = async id => {
  try {
    const p=await request(`/properties/${id}`);
    const tours=await request(`/properties/${id}/tours`);
    let extra=tours.length? '\n\nVirtual tours:\n'+tours.map(t=>`${t.title} (${t.tourType}): ${t.tourUrl}`).join('\n'):'\n\nNo virtual tour has been added yet.';
    alert(`${p.title}\n${p.location}\n${money(p.price)}\n\n${p.description}${extra}\n\nLog in as a buyer to place a bid or save a favorite.`);
  } catch(e){alert(e.message);}
};
document.querySelector('#searchBtn').addEventListener('click',loadListings);
document.querySelector('#openAuth').addEventListener('click',()=>document.querySelector('#authModal').classList.remove('hidden'));
document.querySelector('#closeAuth').addEventListener('click',()=>document.querySelector('#authModal').classList.add('hidden'));
document.querySelectorAll('[data-tab]').forEach(b=>b.addEventListener('click',()=>{
  authTab=b.dataset.tab;document.querySelectorAll('[data-tab]').forEach(x=>x.classList.toggle('active',x===b));
  document.querySelector('#nameField').classList.toggle('hidden',authTab!=='register');
  document.querySelector('#roleField').classList.toggle('hidden',authTab!=='register');
}));
document.querySelector('#authForm').addEventListener('submit',async e=>{
  e.preventDefault();const f=new FormData(e.target);const payload=Object.fromEntries(f.entries());
  try{
    const result=await request(authTab==='login'?'/auth/login':'/auth/register',{method:'POST',body:JSON.stringify(payload)});
    document.querySelector('#authMessage').textContent=authTab==='login'?`Welcome ${result.fullName}. Your session is active.`:'Account created. Please switch to Login.';
    if(authTab==='login')document.querySelector('#openAuth').textContent=result.fullName;
  }catch(err){document.querySelector('#authMessage').textContent=err.message;}
});
loadListings();
