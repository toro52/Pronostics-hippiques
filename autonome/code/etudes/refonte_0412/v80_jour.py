# Appli v8.0 (refonte 05/12/2026) : ajoute la clé « v80 » au fichier IA du jour (ia_v7/direct/ia_v7_AAAAMMJJ.json, publié sur GitHub).
# Par course (≥8 partants v8) :
#   c3 : chance (‰) que les 3 premiers de la v8 soient les 3 premiers (Trio), Plackett-Luce v8 seule (a=2,48) + correction 2e/3e (λ 0,72 τ 0,57),
#        réglages appris janv.-juin 2026 (etudes/refonte_0412/cible.py) ; 🎯 si c3 ≥ 80 ‰.
#   ordre : ordre LR 1-2-3-4 du test figé « Ordre » si le gel du matin existe (lecture seule, aucun recalcul).
# Usage : python3 -I v80_jour.py AAAA-MM-JJ
import json,sys,itertools,os,numpy as np
D=sys.argv[1]; D8=D.replace('-',''); O='/mnt/project-files/etudes/ia_v7/direct/'
A0,LAM,TAU,SEUIL=2.48,0.72,0.57,80
P=json.load(open(O+f'pronos_v8_{D8}.json')); F=O+f'ia_v7_{D8}.json'; out=json.load(open(F))
FO=f'/mnt/project-files/etudes/ordre_arrivee/direct/ordre_{D8}.json'
ORD=json.load(open(FO))['courses'] if os.path.exists(FO) else {}
def pset(p,idx):
  s=0
  for i,j,k in itertools.permutations(idx):
    q2=p**LAM; q3=p**TAU; s+=p[i]*q2[j]/(q2.sum()-q2[i])*q3[k]/(q3.sum()-q3[i]-q3[j])
  return s
V={}
for k,s in P.items():
  if len(s)<8: continue
  n=sorted(s,key=lambda x:-s[x][1]); p8=np.array([max(s[x][1],1e-6) for x in n])
  u=np.exp(A0*np.log(p8)); p=u/u.sum()
  c3=round(1000*pset(p,[0,1,2]))
  e={'top':n[:6],'c3':c3,'cible':c3>=SEUIL,'p1':{x:round(1000*p[i]) for i,x in enumerate(n)}}
  if k in ORD: e['ordre']=[str(x) for x in ORD[k]['lr']]
  V[k]=e
out['v80']=V; out['v80_ordre']=bool(ORD)
json.dump(out,open(F,'w'),separators=(',',':'))
print('v80 :',len(V),'courses ;',sum(e['cible'] for e in V.values()),'🎯 ;','ordre' if ORD else 'sans ordre')
