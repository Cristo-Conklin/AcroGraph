const NativeNotation = (()=>{
 function operator(label){
  const source=String(label||'').trim(), t=source.toUpperCase().replace(/º/g,'°');
  const base={raw:'['+source+']',axis:'?',turns:null,degree:null,valid:false,explicit:true,steps:[]};
  if(!t||t==='?'||/^T_\w+$/.test(t)||/^C_\w+$/.test(t))return {...base,unknown:true};
  // An explicitly compact axis is one rotation in the incoming flyer frame.
  const compact=(atom)=>{
   const m=atom.match(/^(?:L:)?(R\([^()]+\)|\([+-]?[XYZ](?:[+-]?[XYZ]){0,2}\)|[+-]?[XYZ]{2,3})(?:\*([+-]?\d+(?:\.\d+)?))?\/(\d+(?:\.\d+)?)$/i);
   if(!m)return null;
   const word=m[1].toUpperCase(), turns=Number(m[2]||1)/Number(m[3]);
   if(!Number.isFinite(turns)||Math.abs(turns)>20||+m[3]<=0)return null;
   let a=[0,0,0];
   if(word.startsWith('R(')){a=word.slice(2,-1).split(',').map(Number);if(a.length!==3)return null;}
   else {for(const t of word.replace(/[()]/g,'').matchAll(/([+-]?)([XYZ])/g)){const i='XYZ'.indexOf(t[2]);if(a[i])return null;a[i]=t[1]==='-'?-1:1;}}
   const n=Math.hypot(...a);if(!Number.isFinite(n)||n<1e-12)return null;
   return {raw:atom,axis:'vector',turns,degree:turns*360,vector:a.map(x=>x/n*turns*360),reference:'edge-start'};
  };
  const grouped=t.match(/(?:L:)?(?:R\([^()]*\)|\([^()]*\))[^\s,]*|[^\s,]+/gi)||[];
  if(grouped.some(x=>compact(x))){
   const steps=grouped.map(x=>{const c=compact(x);if(c)return c;const m=x.match(/^([+-]?)([XYZ])(')?(\d*)\/(\d+)$/);if(x==='0')return {raw:x,axis:'0',turns:0,degree:0};if(!m||!+m[5])return null;const turns=(m[1]==='-'||m[3]?-1:1)*Number(m[4]||1)/+m[5];return {raw:x,axis:m[2],turns,degree:turns*360};});
   if(steps.some(x=>!x))return base;
   return {...base,axis:steps.length===1?'vector':'multi',turns:steps.length===1?steps[0].turns:null,degree:steps.length===1?steps[0].degree:null,valid:true,steps};
  }

  let steps=[];
  if(t==='0'||t==='0°')steps=[{raw:'0',axis:'0',turns:0,degree:0}];
  else {
   for(const atom of t.split(/[\s,]+/)){
    const m=atom.match(/^([+-]?)([XYZ])(')?(\d*)\/(\d+)$/);
    if(!m||!Number(m[5])){steps=[];break}
    const turns=(m[1]==='-'||m[3]?-1:1)*Number(m[4]||1)/Number(m[5]);
    steps.push({raw:atom,axis:m[2],turns,degree:turns*360});
   }
   if(!steps.length){
    const d=t.match(/^ROT(?:ATE)?\s*([+-]?\d+(?:\.\d+)?)\s*(?:°|DEG(?:REES)?)?\s*(?:ABOUT\s*)?([XYZ])$/)||t.match(/^([XYZ])\s*[:= ]\s*([+-]?\d+(?:\.\d+)?)\s*(?:°|DEG(?:REES)?)?$/);
    if(d){const a=/^[XYZ]$/.test(d[1]),axis=a?d[1]:d[2],degree=Number(a?d[2]:d[1]);steps=[{raw:t,axis,turns:degree/360,degree}];}
   }
  }
  if(!steps.length)return base;
  return {...base,axis:steps.length===1?steps[0].axis:'multi',turns:steps.length===1?steps[0].turns:null,degree:steps.length===1?steps[0].degree:null,valid:true,steps};
 }
 function route(raw){
  const s=String(raw||'').trim();if(!s)return {parts:[],ops:[]};
  if(/[→▷↔⇄⇒]|->|=>/.test(s))throw Error('Use bracketed rotations or [?], not arrows.');
  const a=s.split(/\s*(\[[^\[\]]*\])\s*/);
  if(a.length%2!==1||a.some((v,i)=>i%2===0&&(!v.trim()||/[\[\]]/.test(v))))throw Error('Expected Pose [T] Pose.');
  const parts=a.filter((_,i)=>i%2===0).map(x=>x.trim());
  const ops=a.filter((_,i)=>i%2===1).map(x=>operator(x.slice(1,-1)));
  return {parts,ops};
 }
 return {operator,route};
})();