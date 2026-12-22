# 19/12/2026 : gèle les pronos PMU du jour (test « Oublié du PMU »). Usage : python3 -I gel_pmu.py AAAA-MM-JJ. Ne réécrit jamais un gel existant.
import json,sys,os,urllib.request,datetime as dt
D=sys.argv[1]; D8=D.replace('-',''); DP=D8[6:]+D8[4:6]+D8[:4]; F=f'/mnt/project-files/etudes/pronos_pmu/direct/gels/{D8}.json'
if os.path.exists(F): print('GEL_DEJA_FAIT'); sys.exit()
V8=json.load(open(f'/mnt/project-files/etudes/ia_v7/direct/pronos_v8_{D8}.json')); out={'t':dt.datetime.now(dt.UTC).isoformat(),'pronos':{}}
for code in V8:
  R,C=code[1:].split('C')
  try:
    b=urllib.request.urlopen(urllib.request.Request(f'https://online.turfinfo.api.pmu.fr/rest/client/1/programme/{DP}/R{R}/C{C}/pronostics',headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read()
    if b: out['pronos'][code]=[s['num_partant'] for s in sorted(json.loads(b)['selection'],key=lambda s:s['rang'])]
  except Exception as e: print(code,e)
json.dump(out,open(F,'w')); print('GEL_PMU_OK',len(out['pronos']),'courses sur',len(V8))
