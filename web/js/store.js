(function(){
const seedVendors=[
{id:1,name:'Northstar Cloud Services',category:'Cloud infrastructure',contact:'security@northstar.example',owner:'M. Hassan',status:'Active',score:22,updated:'Dec 18, 2026'},
{id:2,name:'Apex Payment Systems',category:'Payment processing',contact:'trust@apexpay.example',owner:'F. Mohamed',status:'Under review',score:78,updated:'Dec 16, 2026'},
{id:3,name:'BluePeak Analytics',category:'Data analytics',contact:'compliance@bluepeak.example',owner:'O. Adel',status:'Active',score:46,updated:'Dec 12, 2026'},
{id:4,name:'Vertex HR Platform',category:'Human resources',contact:'security@vertex.example',owner:'S. Ali',status:'Pending',score:64,updated:'Dec 10, 2026'},
{id:5,name:'Cedar Communications',category:'Communications',contact:'it@cedar.example',owner:'M. Hassan',status:'Active',score:18,updated:'Dec 08, 2026'}
];
const seedAssessments=[{id:'AS-1048',vendorId:2,title:'Annual security review',status:'In progress',due:'Dec 29, 2026',score:78},{id:'AS-1047',vendorId:3,title:'Data protection assessment',status:'Completed',due:'Dec 20, 2026',score:46},{id:'AS-1046',vendorId:4,title:'Initial vendor screening',status:'Pending',due:'Jan 05, 2027',score:null}];
const seedAudit=[{date:'Dec 23, 2026 · 16:20',actor:'Fatma Mohamed',action:'Signed in',detail:'Analyst demo session'},{date:'Dec 22, 2026 · 11:04',actor:'System',action:'Assessment updated',detail:'BluePeak Analytics · AS-1047'},{date:'Dec 21, 2026 · 09:32',actor:'Omar Adel',action:'Evidence uploaded',detail:'Data Processing Agreement.pdf'}];
const read=(k,f)=>{try{const v=JSON.parse(localStorage.getItem('vs_'+k));return v??f}catch{return f}};
const write=(k,v)=>localStorage.setItem('vs_'+k,JSON.stringify(v));
const state={vendors:read('vendors',seedVendors),assessments:read('assessments',seedAssessments),audit:read('audit',seedAudit),documents:read('documents',[]),answers:read('answers',{}),reports:read('reports',[])};
const persist=()=>Object.entries(state).forEach(([k,v])=>write(k,v));
function log(action,detail){state.audit.unshift({date:new Date().toLocaleString(),actor:window.VSAuth?.user?.name||'Demo user',action,detail});state.audit=state.audit.slice(0,100);persist()}
function scoreAnswers(a){let total=0,weight=0;const qs=window.VSQuestions||[];qs.forEach(q=>{if(a[q.id]!==undefined){total+=(Number(a[q.id])||0)*q.weight;weight+=q.weight*4}});return weight?Math.round(total/weight*100):null}
function level(score){return score===null?'Not assessed':score>=65?'High':score>=35?'Medium':'Low'}
window.VSStore={state,persist,log,scoreAnswers,level,addVendor(v){v.id=Date.now();state.vendors.unshift(v);persist();log('Vendor created',v.name)},addAssessment(a){a.id='AS-'+String(Date.now()).slice(-6);state.assessments.unshift(a);persist();log('Assessment created',a.title)},addDocument(d){state.documents.unshift(d);persist();log('Evidence added',d.name)},removeDocument(id){const d=state.documents.find(x=>x.id===id);state.documents=state.documents.filter(x=>x.id!==id);persist();log('Evidence removed',d?.name||id)},addReport(r){state.reports.unshift(r);persist();log('Report generated',r.name)}};
})();
