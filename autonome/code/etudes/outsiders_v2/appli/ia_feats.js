// ===== IA arrivée (14/11/2026) : signaux d'un partant, identiques à l'entraînement (Node) et au bloc du matin (Scriptable) =====
// race = {spec, dist, prix, cat, hip, jour(ms)} ; parts = [{num, ref, age, sexe, avis, deferre, oeilleres, nbc, nbv, nbp, gains, drvchg, poids, recul, corde, musique, hist:[{date,hip,disc,dist,alloc,place,rk,rk1,oeil}] (plus récente d'abord)}]
function iaKey(s){ return String(s||"").normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase().replace(/[^a-z0-9]/g,""); }
function iaFeats(race, parts){
  const P=parts.filter(p=>p.ref>1); const n=P.length; if(n<2) return [];
  const spec=String(race.spec||"").toUpperCase();
  const sc=spec.indexOf("ATTELE")>=0?1:spec.indexOf("MONTE")>=0?2:spec.indexOf("PLAT")>=0?0:3, trot=sc===1||sc===2;
  const dsc=sc===1?"a":sc===2?"m":sc===0?"p":"";
  const hk0=iaKey(race.hip), inv=P.map(p=>1/p.ref), tinv=inv.reduce((a,b)=>a+b,0);
  const ordC=P.map((p,i)=>i).sort((a,b)=>P[a].ref-P[b].ref||a-b), rc=new Array(n); ordC.forEach((i,k)=>rc[i]=k+1);
  const hc=/HANDICAP/i.test(String(race.cat||""))?1:0;
  const plc=v=>{ if("123456789".indexOf(v)>=0) return +v; if(v==="0") return 10; return "DTAR".indexOf(v)>=0?11:null; };
  const X=P.map((p,i)=>{
    const mu=String(p.musique||""), ny=(mu.match(/\(\d+\)/g)||[]).length, m2=mu.replace(/\(\d+\)/g,"");
    const toks=[...m2.matchAll(/([0-9DTARN])([a-zA-Z])/g)].map(t=>[t[1],t[2]]);
    const PL=toks.map(t=>plc(t[0])).filter(v=>v!==null), l3=PL.slice(0,3);
    const r10=toks.slice(0,10).map(t=>t[0]), reg=(r10.filter(c=>"12345".indexOf(c)>=0).length+0.8)/(r10.length+2);
    const nbc=p.nbc||0, df=String(p.deferre||"").toUpperCase(), oe=String(p.oeilleres||"SANS_OEILLERES").toUpperCase();
    const H=(p.hist||[]).filter(x=>x.date<race.jour-14*3600000).slice(0,5); // jamais les courses du jour
    const top=x=>x.place&&x.place<=5?1:0, t5=H.reduce((a,x)=>a+top(x),0), allr=H.length?t5/H.length:0.4;
    let hk=0,hn=0,dk=0,dn=0;
    for(const x of H){ const h=iaKey(x.hip); if(h&&hk0&&(h.indexOf(hk0)>=0||hk0.indexOf(h)>=0)){hn++;hk+=top(x);}
      if(String(x.disc||"").toUpperCase()===String(race.disc||"").toUpperCase()&&Math.abs((x.dist||0)-(race.dist||0))<=200){dn++;dk+=top(x);} }
    const al=H.slice(0,3).map(x=>x.alloc||0).filter(v=>v>0), am=al.length?al.reduce((a,v)=>a+v,0)/al.length:0;
    const V=trot?H.filter(x=>x.rk>0&&race.jour-x.date<=180*86400000&&/ATTELE|MONTE/.test(String(x.disc||"").toUpperCase())).slice(0,4):[];
    const vb=V.length?Math.min(...V.map(x=>x.rk))/1000:NaN, eb=V.filter(x=>x.rk1>0).length?Math.min(...V.filter(x=>x.rk1>0).map(x=>(x.rk-x.rk1)/100)):NaN;
    const last=H[0], oeilNew=last&&oe!=="SANS_OEILLERES"&&(!last.oeil||/SANS/i.test(last.oeil))?1:0;
    return [Math.log(p.ref), Math.log(inv[i]/tinv), rc[i], n, sc, hc,
      p.age||NaN, /^F/i.test(p.sexe||"")?1:/^H/i.test(p.sexe||"")?2:0, p.avis||0, df==="DEFERRE_ANTERIEURS_POSTERIEURS"?1:0, df.indexOf("DEFERRE")>=0?1:0,
      oe!=="SANS_OEILLERES"?1:0, oeilNew, nbc, nbc?(p.nbv||0)/nbc:NaN, nbc?(p.nbp||0)/nbc:NaN, nbc?(p.gains||0)/100/nbc:NaN, p.drvchg?1:0,
      p.poids>0?p.poids:NaN, trot?(p.recul||0)/25:0, p.corde>0?p.corde:NaN,
      l3.length>0?l3[0]:NaN, l3.length>1?l3[1]:NaN, l3.length>2?l3[2]:NaN, l3.length?l3.filter(v=>v<=3).length:NaN, l3.length?l3.filter(v=>v<=5).length:NaN,
      l3.length?l3.filter(v=>v===11).length:NaN, l3.length?Math.min(...l3):NaN, l3.length>=2&&l3[0]<l3[1]?1:0, reg, PL.length, ny,
      toks.length&&dsc?(toks[0][1].toLowerCase()===dsc?1:0):NaN,
      H.length?Math.floor((race.jour-H[0].date)/86400000):NaN, H.length, t5, (hk-hn*allr)/(hn+2), (dk-dn*allr)/(dn+2),
      am>0&&race.prix>0?Math.max(-2,Math.min(2,Math.log(am/race.prix))):0, vb, eb, V.length];
  });
  // signaux relatifs au champ
  const col=k=>X.map(x=>x[k]);
  const rank=(v,desc)=>{ const o=v.map((x,i)=>i).sort((a,b)=>{ const A=isNaN(v[a])?(desc?-1e9:1e9):v[a], B=isNaN(v[b])?(desc?-1e9:1e9):v[b]; return desc?B-A||a-b:A-B||a-b; }); const r=new Array(v.length); o.forEach((i,k)=>r[i]=k+1); return r; };
  const rel=v=>{ const f=v.filter(x=>!isNaN(x)); if(f.length<3) return v.map(()=>NaN); const m=f.reduce((a,b)=>a+b,0)/f.length; return v.map(x=>isNaN(x)?NaN:x-m); };
  const pl=col(15), g=col(16).map(x=>isNaN(x)?NaN:Math.log(1+x)), rg=col(29), vb=col(39), eb=col(40);
  const r1=rank(pl,true), r2=rank(col(16),true), r3=rank(rg,true), v1=rel(pl), v2=rel(g), v3=rel(vb), v4=rank(vb,false), v5=rank(eb,false), v6=rel(eb);
  return X.map((x,i)=>({num:P[i].num, f:x.concat([r1[i],r2[i],r3[i],v1[i],v2[i],isNaN(vb[i])?NaN:v3[i],isNaN(vb[i])?NaN:v4[i],isNaN(eb[i])?NaN:v5[i],isNaN(eb[i])?NaN:v6[i]])}));
}
const IA_NOMS=["lref","part","rang_cote","partants","spec","handicap","age","sexe","avis","def4","def_any","oeil","oeil_new","nbc","vic_rate","plc_rate","gain_c","drvchg","poids","recul","corde",
 "l1","l2","l3","t3_3","t5_3","dq_3","best3","prog","reg10","mus_len","nb_ans","meme_disc","repos","n5","t5_5","hip","dist","cat","vit","ecart","vit_nb",
 "plc_rang","gain_rang","reg_rang","plc_rel","gain_rel","vit_rel","vit_rang","ecart_rang","ecart_rel"];
// ===== fin signaux =====
if(typeof module!=="undefined") module.exports={iaFeats,IA_NOMS,iaKey};
