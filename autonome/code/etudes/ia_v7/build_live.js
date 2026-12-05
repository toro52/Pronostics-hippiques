// v7 (20/11/2026) : signaux IA (ia_feats.js, même code que le bloc) pour les courses d'un jour sans arrivée, historique des chevaux depuis historique/.
// Usage : node build_live.js jour.jsonl sortie.jsonl   (cote = référence du matin, comme le bloc)
const fs=require('fs'),{iaFeats}=require('../outsiders_v2/appli/ia_feats.js');
const [JOUR,OUT]=process.argv.slice(2);
const files=fs.readdirSync('/mnt/project-files/historique').filter(f=>/^2\d{5}\.jsonl$/.test(f)).sort().map(f=>'/mnt/project-files/historique/'+f).concat([JOUR]);
let races=[]; const seen=new Set();
for(const f of files) for(const l of fs.readFileSync(f,'utf8').split('\n')){ if(!l) continue; let c; try{c=JSON.parse(l)}catch(e){continue}
  const k=c.date+'|'+c.R+'|'+c.C; if(seen.has(k)) continue; seen.add(k); races.push(c); }
races.sort((a,b)=>a.date<b.date?-1:a.date>b.date?1:(a.depart||0)-(b.depart||0));
const jourDate=JSON.parse(fs.readFileSync(JOUR,'utf8').split('\n')[0]).date;
const H={}; const out=fs.createWriteStream(OUT); let day=null,pend=[],nr=0;
const jourMs=d=>Date.parse(d+'T12:00:00Z');
function flush(){ for(const c of pend){ const P=c.p.filter(p=>p.statut==='PARTANT'); const w=P.find(p=>p.ordreArrivee===1);
  for(const p of P){ (H[p.nom]=H[p.nom]||[]).unshift({date:Date.parse(c.date+'T00:00:00Z')-3600000,hip:c.hip,disc:c.disc,dist:c.dist,alloc:c.prix,place:p.ordreArrivee||null,rk:p.reductionKilometrique||0,rk1:w?(w.reductionKilometrique||0):0,oeil:p.oeilleres||null});
    if(H[p.nom].length>8) H[p.nom].length=8; } } pend=[]; }
for(const c of races){
  if(c.date!==day){ flush(); day=c.date; }
  pend.push(c);
  if(c.date!==jourDate||c.pays!=='FRA') continue;
  const P=c.p.filter(p=>p.statut==='PARTANT').map(p=>Object.assign({},p,{dernierRapportReference:p.dernierRapportReference||99}));
  if(P.length<8) continue;
  const race={spec:c.spec,disc:c.disc,dist:c.dist,prix:c.prix,cat:c.cat,hip:c.hip,jour:jourMs(c.date)};
  const parts=P.map(p=>({num:p.numPmu,ref:p.dernierRapportReference,age:p.age,sexe:p.sexe,avis:{POSITIF:1,NEGATIF:-1}[p.avisEntraineur]||0,deferre:p.deferre,oeilleres:p.oeilleres,
    nbc:p.nombreCourses,nbv:p.nombreVictoires,nbp:p.nombrePlaces,gains:p.gainsParticipant,drvchg:p.driverChange,poids:c.spec==='TROT_ATTELE'?0:(p.handicapPoids||0)/10,
    recul:(p.handicapDistance&&c.dist)?p.handicapDistance-c.dist:0,corde:p.placeCorde,musique:p.musique,hist:H[p.nom]||[]}));
  const F=iaFeats(race,parts);
  for(const r of F) out.write(JSON.stringify([c.date,c.R,c.C,r.num,99,parts.find(x=>x.num===r.num).ref,null,r.f.map(v=>Number.isFinite(v)?Math.round(v*1e5)/1e5:null)])+'\n');
  nr++;
}
out.end(()=>console.log('courses du jour',nr));
