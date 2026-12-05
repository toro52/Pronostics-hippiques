# 20/11/2026 : modèle IA v7 final (v6 + tout), appris sur tout l'historique jusqu'au 19/11/2026 ; puis score des courses du jour (v6 et v7).
# Usage : python3 -I modele_final.py [apprendre]   ; sans argument : score seulement (live_*.npz du jour)
import json, sys, numpy as np, lightgbm as lgb
O='/mnt/project-files/etudes/ia_v7/'; Kd='/tmp/claude-0/k/'
GR=[('turf',['eh','eh_rel','eh_rang','ed','ed_rel','ed_rang','et','et_rel','et_rang','eh_n']),('turf',['fl_relplace','fl_n','fl_top3','fl_lcote','fl_relplace_rel']),
    ('turf',['rc_top3','rc_rang','rc_n','rc_top3_rel']),('mus',['C_mus','C_mus_rel','C_mus_rang']),('mus',['A_recul_k','A_poids_k','A_poids_k_rel','B_jk_taux','B_jk_n','B_jk_x_lcote']),('extra',None)]
def charge(rows, src):
  K=[];Y=[];F=[]
  for l in open(rows):
    d,R,C,n,pl,ref,cf,f=json.loads(l); K.append((d,R,C,n)); Y.append(pl); F.append([np.nan if v is None else v for v in f])
  F=np.array(F,np.float32); parts=[F]
  for s,cols in GR:
    z=np.load(src[s],allow_pickle=True); T={tuple(k):i for i,k in enumerate(z['keys'])}; N=list(z['noms'])
    X=z['X'] if cols is None else z['X'][:,[N.index(c) for c in cols]]; idx=np.array([T.get(k,-1) for k in K])
    G=np.full((len(K),X.shape[1]),np.nan,np.float32); G[idx>=0]=X[idx[idx>=0]]; parts.append(G)
  return K,np.array(Y),F,np.hstack(parts)
prm=dict(objective='binary',learning_rate=0.05,num_leaves=15,min_data_in_leaf=400,feature_fraction=0.7,bagging_fraction=0.8,bagging_freq=1,lambda_l2=10,verbose=-1,num_threads=4,seed=1)
if len(sys.argv)>1 and sys.argv[1]=='apprendre':
  K,Y,F,X=charge(Kd+'ia_rows.jsonl',{'turf':Kd+'turf_rows.npz','mus':Kd+'pistes_rows.npz','extra':Kd+'extra_rows.npz'})
  y=(Y<=5).astype(float); D=np.array([k[0] for k in K]); tr=D<'2026-06-01'; va=~tr
  b=lgb.train(prm,lgb.Dataset(X[tr],y[tr]),3000,valid_sets=[lgb.Dataset(X[va],y[va])],callbacks=[lgb.early_stopping(100,verbose=False)])
  nb=b.best_iteration; print('arbres',nb)
  lgb.train(prm,lgb.Dataset(X,y),nb).save_model(O+'modele_v7_20261120.txt'); print('enregistré, lignes',len(y),'jusqu au',max(D))
else:
  K,Y,F,X=charge(Kd+'live_ia.jsonl',{'turf':Kd+'live_turf.npz','mus':Kd+'live_mus.npz','extra':Kd+'live_extra.npz'})
  p6=lgb.Booster(model_file='/mnt/project-files/etudes/outsiders_v2/appli/ia_modele_final.txt').predict(F)
  p7=lgb.Booster(model_file=O+'modele_v7_20261120.txt').predict(X)
  out={}
  for k,a,b in zip(K,p6,p7): out.setdefault('R%dC%d'%(k[1],k[2]),{})[str(k[3])]=[round(float(a),4),round(float(b),4)]
  json.dump(out,open(sys.argv[2] if len(sys.argv)>2 else Kd+'live_scores.json','w')); print(len(out),'courses notées')
