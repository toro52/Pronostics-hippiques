import numpy as np, pandas as pd
from itertools import combinations
from model import LogitConditionnel
import quinte
feat = pd.read_parquet("data/features.parquet", columns=["course_id","num","log_p_marche","mouvement","nb_partants","quinte","categorie","corde_rel","poids_rel","recul","mus_moy","mus_fautes","mus_der","inedit_f","car_tx_place"])
mas = pd.read_parquet("data/masses.parquet")
def prep(p):
    p = p.merge(feat, on=["course_id","num"], how="left").merge(mas, on=["course_id","num"], how="left")
    p["log_sp_part"] = np.log(p["sp_part"]); return p.sort_values(["course_id","num"]).reset_index(drop=True)
cal, te = prep(pd.read_parquet("data/exp_v3_calib.parquet")), prep(pd.read_parquet("data/exp_v3_pred.parquet"))
X = ["score","log_p_marche","mouvement","log_sp_part","sp_sur_sg","dsq_pop","q_pop"]
X2 = X + ["corde_rel","poids_rel","recul","mus_moy","mus_fautes","mus_der","inedit_f","car_tx_place"]
for c in X2: 
    for d in (cal,te): d[c]=pd.to_numeric(d[c],errors="coerce").astype(float)
med = cal[X2].median()
for d in (cal,te): d[X2[7:]] = d[X2[7:]].fillna(med[X2[7:]])
tq = quinte.table_quinte(pd.read_parquet("data/rapports.parquet"))
def gros(d): return (d.nb_partants>=14) | (d.quinte==True)
def fit(c, cols):
    ms=[]
    for r in range(1,6):
        ok = c.groupby("course_id")["place_num"].transform(lambda s:(s==r).sum()==1)
        d = c[ok & ~(c.place_num<r)].dropna(subset=cols)
        ms.append(LogitConditionnel(l2=0.01).fit(d[cols].to_numpy(), d["course_id"], (d.place_num==r).to_numpy()))
    return ms
rng=np.random.default_rng(0)
def pt5(U,n=4000):
    k=U.shape[1]; pris=np.zeros((n,k),bool)
    for r in range(5):
        g=U[r][None,:]+rng.gumbel(size=(n,k)); g[pris]=-np.inf; pris[np.arange(n),g.argmax(1)]=True
    return pris.mean(0)
def ll(U,pl):
    s=0.0; rest=np.ones(len(pl),bool)
    for r in range(1,6):
        j=np.flatnonzero(pl==r)
        if len(j)!=1: return np.nan
        u=U[r-1][rest]; s+=U[r-1][j[0]]-(np.log(np.exp(u-u.max()).sum())+u.max()); rest[j[0]]=False
    return s
hist = pd.concat([cal.assign(src="c"), te.assign(src="t")])
res=[]
for fold in sorted(te.fold.unique()):
    c=cal[cal.fold==fold]
    # historique élargi : calibration du fold + tests des folds précédents (scores hors échantillon), courses « type quinté »
    big=pd.concat([c, te[te.date<fold]]); big=big[gros(big)].drop_duplicates(["course_id","num"])
    V={"general":(fit(c,X),X), "type_quinte":(fit(big,X),X), "type_quinte+":(fit(big,X2),X2)}
    t=te[(te.fold==fold)&te.course_id.isin(tq.keys())]
    for cid,g in t.groupby("course_id"):
        tt=tq[cid]
        if not tt["des"]: continue
        g=g.dropna(subset=X2); nums=g.num.astype(int).to_numpy(); pl=g.place_num.to_numpy()
        for nom,(ms,cols) in V.items():
            U=np.vstack([m.utilite(g[cols].to_numpy()) for m in ms]); p=pt5(U); o=nums[np.argsort(-p)]
            row=dict(course_id=cid,date=g.date.iloc[0],v=nom,ll=ll(U,pl),trouves=len(tt["des"][0]&set(o[:5])))
            for N in (7,8):
                pick=[int(x) for x in o[:N]]; row[f"ok{N}"]=int(tt["des"][0]<=set(pick))
                row[f"g{N}"]=sum(quinte.gain(x,tt) for x in combinations(pick,5)); row[f"m{N}"]=len(pick)*0+ {7:21,8:56}[N]
            res.append(row)
    print(fold, len(big.course_id.unique()), flush=True)
pd.DataFrame(res).to_parquet("/home/user/sel/spe.parquet")
