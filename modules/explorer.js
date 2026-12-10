
/* Graph Explorer: read-only projection of authored routes; no inferred edges. */
function explorerIndex(mode){
 const groups=new Map();
 function add(key,label,m,detail){
  if(!groups.has(key))groups.set(key,{key,label,machines:new Map()});
  const g=groups.get(key);
  if(!g.machines.has(m.id))g.machines.set(m.id,{m,occurrences:[]});
  g.machines.get(m.id).occurrences.push(detail);
 }
 function ident(v){
  const p=poseForVariant(v);
  if(!p)return null;
  return {key:JSON.stringify([p.id,v.side||'',v.qualifier||'']),label:naturalPose(v)};
 }
 function tkey(t){return JSON.stringify(t.steps.map(s=>[s.axis,s.degree]));}
 function tlabel(t){return t.steps.map(s=>s.axis==='0'?'0':`${s.degree>0?'+':''}${s.degree}° ${s.axis}`).join(' then ');}
 for(const m of db.machines){
  if(!String(m.raw||'').trim())continue;
  const r=parseRoute(m.raw);
  if(mode==='pose'||mode==='family'){
   r.nodes.forEach((v,i)=>{
    const p=poseForVariant(v),k=ident(v);if(!p||!k)return;
    if(mode==='family'&&!p.family)return;
    add(mode==='family'?String(p.family):k.key,mode==='family'?String(p.family):k.label,m,`#${i+1} ${v.raw}`);
   });
  }else for(const e of r.edges){
   const t=e.t, detail=`#${e.i+1} ${e.from.raw} ${t.raw||'→'} ${e.to.raw}`;
   if(mode==='pair'){
    const f=ident(e.from),to=ident(e.to);if(f&&to)add(JSON.stringify([f.key,to.key]),f.label+' → '+to.label,m,detail);
   }else if(t.explicit&&t.valid&&t.steps?.length){
    if(mode==='component'){
     t.steps.forEach((s,i)=>{if(s.axis!=='0')add(JSON.stringify([s.axis,s.degree]),`${s.degree>0?'+':''}${s.degree}° ${s.axis}`,m,detail+` · component ${i+1}`)});
    }else if(mode==='transition'){
     const f=ident(e.from),to=ident(e.to);if(f&&to)add(JSON.stringify([f.key,tkey(t),to.key]),f.label+' · '+tlabel(t)+' · '+to.label,m,detail);
    }else add(tkey(t),tlabel(t),m,detail);
   }
  }
 }
 return [...groups.values()].sort((a,b)=>b.machines.size-a.machines.size||a.label.localeCompare(b.label));
}
let explorerSelection='';
function renderExplorer(){
 const mode=$('exMode').value,q=$('exSearch').value.trim().toLowerCase(),shared=$('exShared').checked,classified=$('exClassified').checked;
 const all=explorerIndex(mode);
 const groups=all.map(g=>({...g,machines:new Map([...g.machines].filter(([,v])=>!classified||categoryOf(v.m)!=='Unclassified'))}))
 .filter(g=>(shared?g.machines.size>=2:g.machines.size>0)&&(!q||g.label.toLowerCase().includes(q)||[...g.machines.values()].some(v=>v.m.name.toLowerCase().includes(q))));
 const select=$('exGroup');select.replaceChildren();
 for(const g of groups){const o=el('option',null,`${g.label} (${g.machines.size})`);o.value=g.key;select.append(o)}
 const selected=groups.find(g=>g.key===explorerSelection)||groups[0];
 explorerSelection=selected?.key||'';select.value=explorerSelection;
 $('exSummary').textContent=`${groups.length} matching groups · ${new Set(groups.flatMap(g=>[...g.machines.keys()])).size} machine records · ${db.machines.length} total records`;
 $('exGroupList').replaceChildren();
 for(const g of groups){
  const b=el('button','btn small',`${g.label} · ${g.machines.size}`);
  if(g.key===explorerSelection)b.classList.add('primary');
  b.onclick=()=>{explorerSelection=g.key;renderExplorer()};
  $('exGroupList').append(b);
 }
 const graph=$('exGraph'),detail=$('exDetails');graph.replaceChildren();detail.replaceChildren();
 if(!selected){$('exTitle').textContent='No matching groups';detail.textContent='No matching groups. Try another feature or clear filters.';graph.setAttribute('viewBox','0 0 700 180');return}
 const members=[...selected.machines.values()].sort((a,b)=>a.m.name.localeCompare(b.m.name));
 const NS='http://www.w3.org/2000/svg',height=Math.max(200,members.length*64+40);
 graph.setAttribute('viewBox',`0 0 700 ${height}`);
 const make=(tag,attrs,txt)=>{const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(txt!==undefined)n.textContent=txt;return n};
 const mid=height/2;
 members.forEach((v,i)=>{
  const y=38+i*64;
  graph.append(make('path',{d:`M210 ${mid} C 320 ${mid}, 330 ${y}, 390 ${y}`,stroke:'#6c849a','stroke-width':1.5,fill:'none'}));
  const g=make('g',{tabindex:'0',role:'button','aria-label':'Open '+v.m.name,style:'cursor:pointer'});
  g.append(make('rect',{x:390,y:y-23,width:290,height:46,rx:9,fill:'#193b39',stroke:'#7cccb6'}));
  g.append(make('text',{x:402,y:y-3,fill:'#ebf0f5','font-size':13},v.m.name.length>37?v.m.name.slice(0,36)+'…':v.m.name));
  g.append(make('text',{x:402,y:y+14,fill:'#a7bdc8','font-size':10},`${v.occurrences.length} occurrence(s) · ${v.m.status||'unknown status'}`));
  g.append(make('title',{},v.m.name));g.onclick=()=>selectMachine(v.m.id);g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();g.onclick()}};
  graph.append(g);
  const card=el('div','resultitem');
  const title=el('strong',null,v.m.name);card.append(title,el('div','resultmeta',`${categoryOf(v.m)} · ${v.m.status||'unknown'} · ${v.m.sourceName||'source not specified'}`));
  const list=el('ul');v.occurrences.forEach(o=>list.append(el('li',null,o)));card.append(list);
  const b=el('button','btn small','Open machine');b.onclick=()=>selectMachine(v.m.id);card.append(b);detail.append(card);
 });
 graph.append(make('rect',{x:14,y:mid-38,width:196,height:76,rx:12,fill:'#443a59',stroke:'#bba9fa'}));
 graph.append(make('text',{x:112,y:mid-6,'text-anchor':'middle',fill:'#ebf0f5','font-size':13},selected.label.length>26?selected.label.slice(0,25)+'…':selected.label));
 graph.append(make('text',{x:112,y:mid+15,'text-anchor':'middle',fill:'#c7bce8','font-size':12},`${members.length} machine records`));
 graph.append(make('title',{},selected.label));
 $('exTitle').textContent=selected.label;
}
function setupExplorer(){
 for(const id of ['exMode','exShared','exClassified'])$(id).addEventListener('change',()=>{explorerSelection='';renderExplorer()});
 $('exSearch').addEventListener('input',renderExplorer);
 $('exGroup').addEventListener('change',()=>{explorerSelection=$('exGroup').value;renderExplorer()});
}
