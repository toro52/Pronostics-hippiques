# 28/11/2026 : ajoute la clé « sens » (courses sensibles, test_fige_sensibles.md) au fichier IA du jour.
# Usage : python3 -I sens_jour.py AAAA-MM-JJ
import json,sys,urllib.request,math
D=sys.argv[1]; D8=D.replace('-',''); O='/mnt/project-files/etudes/ia_v7/direct/'
P=json.load(open(O+f'pronos_v8_{D8}.json')); F=O+f'ia_v7_{D8}.json'; out=json.load(open(F))
u=f"https://online.turfinfo.api.pmu.fr/rest/client/1/programme/{D[8:10]}{D[5:7]}{D[0:4]}?specialisation=INTERNET"
prog=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read())
C={}
for r in prog['programme']['reunions']:
  for c in r['courses']: C['R%dC%d'%(r['numOfficiel'],c['numOrdre'])]=c
sens={}
for k,s in P.items():
  c=C.get(k)
  if not c or len(s)<8: continue
  p=[max(float(v[1]),1e-9) for v in s.values()]; t=sum(p); ent=-sum(x/t*math.log(x/t) for x in p)
  cat=c.get('categorieParticularite') or ''; spec=c.get('specialite') or ''; disc=c.get('discipline') or ''
  plat=('TROT' not in spec) and disc not in ('HAIES','STEEPLECHASE','CROSS')
  quinte=any(x.get('typePari')=='E_QUINTE_PLUS' for x in (c.get('paris') or []))
  why=[w for w,ok in (('handicap','HANDICAP' in cat),('plat ≥14',plat and len(s)>=14),('Quinté',quinte),('très ouverte',ent>=2.5)) if ok]
  if why: sens[k]=why
out['sens']=sens
json.dump(out,open(F,'w'),separators=(',',':'))
print('sensibles :',len(sens),'courses sur',len(P),':',' '.join(sorted(sens)))
