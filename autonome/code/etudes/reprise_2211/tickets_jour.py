# 22/11/2026 (demande de Salut) : ajoute au fichier IA du jour (direct/ia_v7_AAAAMMJJ.json, publié sur GitHub) :
#  paris  : paris PMU réellement proposés par course ; val : chances v8 1er / dans les 3 (‰, Plackett-Luce ajusté sur la v8, exposant 1,3 calibré 2026) ;
#  tickets: tickets emboîtés « sans le 3e » et « avec le 3e », seulement pour les paris proposés (mise de base PMU).
# Usage : python3 -I tickets_jour.py AAAA-MM-JJ
import json,sys,urllib.request,itertools,numpy as np
D=sys.argv[1]; D8=D.replace('-',''); O='/mnt/project-files/etudes/ia_v7/direct/'
P=json.load(open(O+f'pronos_v8_{D8}.json')); F=O+f'ia_v7_{D8}.json'; out=json.load(open(F))
u=f"https://online.turfinfo.api.pmu.fr/rest/client/1/programme/{D[8:10]}{D[5:7]}{D[0:4]}?specialisation=INTERNET"
prog=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read())
PAR={}
for r in prog['programme']['reunions']:
  for c in r['courses']:
    PAR['R%dC%d'%(r['numOfficiel'],c['numOrdre'])]={p['typePari']:(p.get('miseBase') or 100)/100 for p in (c.get('paris') or [])}
NOM={'E_SIMPLE_GAGNANT':'Simple gagnant','E_SIMPLE_PLACE':'Simple placé','E_COUPLE_GAGNANT':'Couplé gagnant','E_COUPLE_PLACE':'Couplé placé','E_COUPLE_ORDRE':'Couplé ordre',
 'E_DEUX_SUR_QUATRE':'2 sur 4','E_TRIO':'Trio','E_TRIO_ORDRE':'Trio ordre','E_TIERCE':'Tiercé','E_QUARTE_PLUS':'Quarté+','E_QUINTE_PLUS':'Quinté+','E_MULTI':'Multi','E_MINI_MULTI':'Mini Multi',
 'E_SUPER_QUATRE':'Super 4','E_PICK5':'Pick 5','E_SUPER_PICK5':'Super Pick 5'}
FAM={'trio':['E_TRIO','E_TIERCE'],'multi':['E_MULTI','E_MINI_MULTI','E_QUARTE_PLUS'],'quinte':['E_QUINTE_PLUS','E_SUPER_PICK5','E_PICK5']}
rng=np.random.default_rng(int(D8))
def pl(t5,n=4000,a=1.3):
  m=len(t5); t5=np.clip(t5,0.01,0.99); w=t5/(1-t5)
  def pos(w):
    g=rng.gumbel(size=(n,m))+np.log(w); rk=np.argsort(-g,1); p=np.empty_like(rk); np.put_along_axis(p,rk,np.arange(m)[None,:].repeat(n,0),1); return p
  for _ in range(8): w*=np.clip(t5/np.maximum((pos(w)<min(5,m)).mean(0),1e-3),0.5,2)**0.8
  p=pos(w**a); return (p==0).mean(0),(p<3).mean(0)
out['paris']={};out['val']={};out['tickets']={};out['rang']={}  # 05/12 v8.3 : ordre v8 complet pour « Tous les tickets »
for k,s in P.items():
  par=PAR.get(k,{}); v=sorted(s,key=lambda n:-s[n][1])
  out['paris'][k]=[NOM.get(t,t) for t in par if t in NOM]
  out['rang'][k]=v
  if len(v)<6: continue
  p1,p3=pl(np.array([s[n][1] for n in v])); out['val'][k]={n:[round(1000*p1[i]),round(1000*p3[i])] for i,n in enumerate(v)}
  T={}
  for fam,typs in FAM.items():
    t=next((x for x in typs if x in par),None)
    if not t: continue
    if fam=='trio': sans=[v[:2]+[x] for x in v[3:6]]; avec=[v[:2]+[x] for x in v[2:6]]
    elif fam=='multi': sans=[v[:2]+v[3:5]]; avec=[v[:2]+list(c) for c in itertools.combinations(v[2:6],2)]
    else: sans=[v[:2]+v[3:6]]; avec=[list(c) for c in itertools.combinations(v[:6],5)]
    T[fam]={'pari':NOM[t],'type':t,'mise':par[t],'sans':sans,'avec':avec}
  out['tickets'][k]=T
json.dump(out,open(F,'w'),separators=(',',':'))
print('tickets :',len(out['tickets']),'courses ; paris :',len(out['paris']))
