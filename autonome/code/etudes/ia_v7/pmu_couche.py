# 28/12/2026 : ajoute aux chances v8 sans Equidia la couche « pronos officiels PMU » (couche_pmu_sansV_20261228.json, v8 sans Equidia ni chronos, apprise hors échantillon 07-12/2026).
# Usage : python3 -I pmu_couche.py AAAA-MM-JJ. Réécrit la 2e valeur de direct/pronos_v8_AAAAMMJJ.json ; garde l'original dans pronos_v8se_brut_AAAAMMJJ.json.
# Course sans pronos PMU (API muette, erreur) : valeur v8 sans Equidia inchangée.
import json, sys, re, math, os, urllib.request
D=sys.argv[1]; D8=D.replace('-',''); DP=D8[6:]+D8[4:6]+D8[:4]; O='/mnt/project-files/etudes/ia_v7/'
F=f'{O}direct/pronos_v8_{D8}.json'; FB=f'{O}direct/pronos_v8se_brut_{D8}.json'
L=json.load(open(O+'couche_pmu_sansV_20261228.json')); a=L['coef']; b=L['b']
S=json.load(open(FB)) if os.path.exists(FB) else json.load(open(F))  # toujours repartir du brut (relance sans double couche)
if not os.path.exists(FB): json.dump(S,open(FB,'w'))
def cp(s):
  m=re.match(r'\s*(\d+(?:[.,]\d+)?)\s*/\s*(\d+)',s or '')
  return float(m.group(1).replace(',','.'))/float(m.group(2))+1 if m else None
out={}; n=0
for code,ch in S.items():
  R,C=code[1:].split('C'); sel={}
  try:
    t=urllib.request.urlopen(urllib.request.Request(f'https://online.turfinfo.api.pmu.fr/rest/client/1/programme/{DP}/R{R}/C{C}/pronostics',headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read()
    sel={s['num_partant']:s for s in (json.loads(t).get('selection') or [])} if t else {}
  except Exception as e: print(code,'pronos PMU absents :',e)
  if not sel: out[code]=ch; continue
  nb=len(ch); n+=1; out[code]={}
  for num,v in ch.items():
    p=min(max(v[1],1e-3),1-1e-3); s=sel.get(int(num)); rg=s['rang'] if s else 9; cj=(cp(s.get('cote_prob')) if s else None) or L['cj_absent']
    x=b+a[0]*math.log(p/(1-p))+a[1]*nb+a[2]*(-math.log(rg))+a[3]*(1 if s else 0)+a[4]*(-math.log(cj))
    out[code][num]=[v[0],round(1/(1+math.exp(-x)),4)]
json.dump(out,open(F,'w')); print('PMU_OK couche pronos PMU :',n,'courses sur',len(S))
