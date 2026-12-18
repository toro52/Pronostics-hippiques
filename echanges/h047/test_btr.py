# #H-047 BTR/CD — règle finale de Salut (15/12 21h06), tests A, B, C. Aucun re-seuillage.
# Source BTR : extraction IFCE (infochevaux) du 16/08/2026 via api-equides.org ; ITR le plus récent = 2025 (saison close 14/09/2025) -> pas de course 2026 dans le BTR.
import json,glob,re,unicodedata,math,random,collections,numpy as np,sys
B='/mnt/project-files/'; E=B+'etudes/btr_h047/'
LAM,TAU=0.78,0.61
def norm(s): s=re.sub(r'\(.*?\)','',s or ''); s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().upper(); return re.sub(r'[^A-Z0-9]+',' ',s).strip()
def ptop3(p):
  p=np.asarray(p,float);p=p/p.sum();n=len(p);p2=p**LAM;p3=p**TAU;out=np.zeros(n)
  for a in range(n):
    out[a]+=p[a];q2=p2.copy();q2[a]=0;s2=q2.sum()
    for b in range(n):
      if b==a: continue
      pab=p[a]*p2[b]/s2;out[b]+=pab;q3=p3.copy();q3[a]=0;q3[b]=0;out+=pab*q3/q3.sum()
  return out
# --- IFCE
IX=collections.defaultdict(list)
for l in open(E+'ifce_trotteurs_20260816.jsonl'):
  r=json.loads(l); IX[norm(r['nom'])].append(r)
def btr_of(p,year):
  c=IX.get(norm(p.get('nom')),[])
  if p.get('age'): c=[r for r in c if r.get('an')==year-p['age']] or ([] if any(r.get('an') for r in c) else c)
  if len(c)>1:
    mere=norm((p.get('idCheval') or '').split('-')[1] if '-' in (p.get('idCheval') or '') else '')
    c2=[r for r in c if mere and norm(r.get('mere'))==mere]; c=c2 or c
  if len(c)!=1: return None,('ambigu' if c else 'introuvable')
  b=c[0]['btr']
  if not b or b[1] is None: return None,'sans_btr'
  return (float(b[0].replace('+','')),float(b[1])),'ok'
def trot(c): return c.get('pays')=='FRA' and (c.get('disc') in ('ATTELE','MONTE') or 'TROT' in (c.get('spec') or ''))
def courses(prefix):
  for fn in sorted(glob.glob(B+f'historique/{prefix}*.jsonl')):
    for l in open(fn): yield json.loads(l)
# --- mu_global sur les trotteurs partants 2025
seen={}
for c in courses('2025'):
  if not trot(c): continue
  for p in c['p']:
    if p.get('statut')!='PARTANT': continue
    k=(norm(p.get('nom')),p.get('age') and int(c['date'][:4])-p['age'])
    if k not in seen: seen[k]=btr_of(p,int(c['date'][:4]))[0]
vals=[v[0] for v in seen.values() if v]; MU=float(np.mean(vals))
print(f"mu_global 2025 = {MU:.2f} ({len(vals)} trotteurs 2025 avec BTR / {len(seen)} distincts)")
# --- v8 hors échantillon + rapports placé
z=np.load(B+'etudes/ia_v7/fautes/v8_2026.npz',allow_pickle=True); V={}
for k,p in zip(z['keys'],z['p']): V.setdefault((k[0],int(k[1]),int(k[2])),{})[int(k[3])]=float(p)
SP={}
for l in open(B+'historique/rapports_tous.jsonl'):
  r=json.loads(l)
  if r['k'][0]>='2026':
    for x in r['r']:
      if x['typePari']=='E_SIMPLE_PLACE': SP[tuple(r['k'])]=x
def placed(k,n):
  t=SP.get(k)
  if not t or t.get('rembourse'): return None
  for x in t['rapports']:
    if x['combinaison'].strip()==str(n): return x['dividendePourUnEuro']/100
  return 0.0
# --- population trot 2026 (sans exclusion) ; chevaux = dict par partant
H=[]; why=collections.Counter(); D=[]  # D = candidats Placé désaccord toutes disciplines
for c in courses('2026'):
  k=(c['date'],c['R'],c['C']); P=[p for p in c['p'] if p.get('statut')=='PARTANT']
  a=c.get('arr')
  if not P or not a or len(a)<3 or any(len(x)!=1 for x in a[:3]): continue
  top3={x[0] for x in a[:3]}; half='H1' if c['date']<'2026-07-01' else 'H2'
  # Placé désaccord (règle figée, cote = cote de référence avant départ, >=8 partants avec v8)
  if k in V and len(P)>=8:
    Q=[p for p in P if p['numPmu'] in V[k] and p.get('dernierRapportReference')]
    if len(Q)>=8:
      r8={p['numPmu']:i+1 for i,p in enumerate(sorted(Q,key=lambda p:-V[k][p['numPmu']]))}
      rc={p['numPmu']:i+1 for i,p in enumerate(sorted(Q,key=lambda p:p['dernierRapportReference']))}
      for p in Q:
        n=p['numPmu']
        if r8[n]<=4 and p['dernierRapportReference']>15 and rc[n]>=r8[n]+3: D.append(dict(k=k,n=n,half=half,trot=trot(c),hit=n in top3,ref=p['dernierRapportReference']))
  if not trot(c) or not all(p.get('dernierRapportDirect') for p in P): continue
  e=ptop3([1/p['dernierRapportDirect'] for p in P]); year=int(c['date'][:4])
  rows=[]
  for p,ei in zip(P,e):
    b,w=btr_of(p,year); why[w]+=1
    rows.append(dict(k=k,n=p['numPmu'],half=half,hit=p['numPmu'] in top3,e=float(ei),cf=p['dernierRapportDirect'],b=b,sig=0,P=None))
  K=[r for r in rows if r['b']]
  for r in K: r['s']=r['b'][1]*r['b'][0]+(1-r['b'][1])*MU
  if len(K)>=2:
    o=sorted(K,key=lambda r:r['s'])  # rang croissant ; ex aequo : ordre stable
    for i,r in enumerate(o): r['P']=i/(len(K)-1); r['sig']=int(r['P']>=0.70)
  H+=rows
N=len(H); nk=sum(1 for r in H if r['b'])
print(f"Population trot 2026 : {N} partants, BTR_connu {nk} ({100*nk/N:.1f} %) ; manquants : {dict(why)}")
rng=np.random.default_rng(42)
def zboot(L):  # z apparié : écart (dans les 3 − attendu cote finale), bootstrap 10 000 par course, graine 42
  by=collections.defaultdict(float)
  for r in L: by[r['k']]+=r['hit']-r['e']
  v=np.array(list(by.values())); obs=v.sum()/len(L)
  bs=np.array([v[rng.integers(0,len(v),len(v))].sum() for _ in range(10000)])/len(L)
  return obs, obs/bs.std()
def temoin(L,pool,draws=200,seed=42):
  pool=sorted(pool,key=lambda r:r['cf']); cfs=np.array([r['cf'] for r in pool]); rr=random.Random(seed); out=[]
  for _ in range(draws):
    h=0
    for r in L:
      i0,i1=np.searchsorted(cfs,r['cf']/1.15),np.searchsorted(cfs,r['cf']*1.15); h+=pool[rr.randrange(i0,max(i1,i0+1))]['hit']
    out.append(h/len(L))
  return float(np.mean(out))
res={}
print("\nTest A — Signal_BTR=1 (population BTR_connu)")
for hf in ('H1','H2'):
  L=[r for r in H if r['half']==hf and r['sig']]; pool=[r for r in H if r['half']==hf and r['b'] and not r['sig']]
  g,zz=zboot(L); t=temoin(L,pool); hr=np.mean([r['hit'] for r in L]); ee=np.mean([r['e'] for r in L])
  ok=len(L)>=150 and 100*g>=3 and zz>=2 and 100*(hr-t)>=2; res[('A',hf)]=ok
  print(f" {hf}: n {len(L)} · dans les 3 {100*hr:.1f} % vs cote {100*ee:.1f} % · gain {100*g:+.2f} pts · z {zz:+.2f} · témoin même cote {100*t:.1f} % (écart {100*(hr-t):+.1f}) -> {'OK' if ok else 'non'}")
print("\nTest B — BTR_manquant vs BTR_connu (population trot complète)")
for hf in ('H1','H2'):
  for lab,f in (('manquant',lambda r:not r['b']),('connu',lambda r:bool(r['b']))):
    L=[r for r in H if r['half']==hf and f(r)]; g,zz=zboot(L)
    print(f" {hf} {lab}: n {len(L)} · dans les 3 {100*np.mean([r['hit'] for r in L]):.1f} % vs cote {100*np.mean([r['e'] for r in L]):.1f} % · gain {100*g:+.2f} pts · z {zz:+.2f}")
    if lab=='manquant': res[('B',hf)]='+' if (100*g>=3 and zz>=2) else '-' if (100*g<=-3 and zz<=-2) else '0'
print("\nTest C — Placé désaccord ∩ Signal_BTR=1 (SP 1 €, rapports réels)")
SIG={(r['k'],r['n']) for r in H if r['sig']}
def roi(L):
  g=[x for x in (placed(d['k'],d['n']) for d in L) if x is not None]; return (100*(np.mean(g)-1) if g else float('nan')),len(g),(100*np.std(g)/math.sqrt(len(g)) if g else 0)
for hf in ('H1','H2'):
  Dg=[d for d in D if d['half']==hf]; Dt=[d for d in Dg if d['trot']]; X=[d for d in Dt if (d['k'],d['n']) in SIG]
  rg,ng,_=roi(Dg); rt,nt,_=roi(Dt); rx,nx,se=roi(X)
  ok=nx>=80 and rx>rg+5; res[('C',hf)]=ok
  print(f" {hf}: global {ng} paris ROI {rg:+.1f} % · trot {nt} ROI {rt:+.1f} % · croisement {nx} paris ROI {rx:+.1f} % ±{se:.0f} -> {'OK' if ok else 'non'}")
print("\nVERDICT A:",'VALIDÉ' if res[('A','H1')] and res[('A','H2')] else 'ÉCHEC',
      "| B:",res[('B','H1')],res[('B','H2')],'->','positif' if res[('B','H1')]==res[('B','H2')]=='+' else 'négatif' if res[('B','H1')]==res[('B','H2')]=='-' else 'neutre',
      "| C:",'VALIDÉ' if res[('C','H1')] and res[('C','H2')] else 'ÉCHEC')
