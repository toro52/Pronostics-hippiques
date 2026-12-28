# 21/11/2026 : IA v8 = v7 + EQ (Equidia veille) + N2 (21 signaux PMU) + V (temps par tronçon). Choisie sur 09-12/2025 (regles_v8.md).
# Usage : python3 -I modele_v8.py apprendre   |   python3 -I modele_v8.py score sortie.json   (fichiers live_* du jour)
import json, sys, numpy as np, lightgbm as lgb
MODE=sys.argv[1] if len(sys.argv)>1 else 'score'; OUTF=sys.argv[2] if len(sys.argv)>2 else '/tmp/claude-0/k/live_scores_v8.json'
sys.argv=['x','apprendre']; exec(open('/mnt/project-files/etudes/ia_v7/modele_final.py').read().split("if len(sys.argv)>1")[0])
O='/mnt/project-files/etudes/ia_v7/'; Kd='/tmp/claude-0/k/'
def plus(K,X,src):
  out=[X]
  for fn,pref in ((src.get('eq'),None),(src['n2'],None),(src.get('tt'),'V_')):
    if fn is None: continue  # 28/12 : v8 sans Equidia
    z=np.load(fn,allow_pickle=True); T={tuple(k):i for i,k in enumerate(z['keys'])}; N=list(z['noms']); cols=[i for i,c in enumerate(N) if pref is None or c.startswith(pref)]
    idx=np.array([T.get(k,-1) for k in K]); G=np.full((len(K),len(cols)),np.nan,np.float32); G[idx>=0]=z['X'][idx[idx>=0]][:,cols]; out.append(G)
  return np.hstack(out)
if MODE=='apprendre':
  K,Y,F,X=charge(Kd+'ia_rows.jsonl',{'turf':Kd+'turf_rows.npz','mus':Kd+'pistes_rows.npz','extra':Kd+'extra_rows.npz'})
  X=plus(K,X,{'eq':Kd+'eq_rows.npz','n2':Kd+'n2_rows.npz','tt':Kd+'tt_rows.npz'})
  y=(Y<=5).astype(float); D=np.array([k[0] for k in K]); tr=D<'2026-06-01'; va=~tr
  b=lgb.train(prm,lgb.Dataset(X[tr],y[tr]),3000,valid_sets=[lgb.Dataset(X[va],y[va])],callbacks=[lgb.early_stopping(100,verbose=False)])
  lgb.train(prm,lgb.Dataset(X,y),b.best_iteration).save_model(O+'modele_v8_20261121.txt'); print('arbres',b.best_iteration,'signaux',X.shape[1],'jusqu au',max(D))
else:
  K,Y,F,X=charge(Kd+'live_ia.jsonl',{'turf':Kd+'live_turf.npz','mus':Kd+'live_mus.npz','extra':Kd+'live_extra.npz'})
  p7=lgb.Booster(model_file=O+'modele_v7_20261120.txt').predict(X)
  X8=plus(K,X,{'n2':Kd+'live_n2.npz'})  # 28/12 soir : aussi SANS chronos (France Galop, CGU). Version précédente : modele_v8.py.valide_2812  # 28/12/2026 (choix de Toro) : v8 SANS Equidia (robots.txt). Retour : modele_v8.py.avant_2812
  p8=lgb.Booster(model_file=O+'modele_v8se_sansV_20261228.txt').predict(X8)
  neq=0.0
  out={}
  for k,a,b in zip(K,p7,p8): out.setdefault('R%dC%d'%(k[1],k[2]),{})[str(k[3])]=[round(float(a),4),round(float(b),4)]
  json.dump(out,open(OUTF,'w')); print(len(out),'courses notées v7/v8 ; part des partants avec Equidia',round(float(neq),2))
