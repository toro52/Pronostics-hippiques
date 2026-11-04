import numpy as np, pandas as pd
from itertools import combinations
from model import LogitConditionnel
import quinte
feat = pd.read_parquet("data/features.parquet", columns=["course_id","num","log_p_marche","mouvement"])
mas = pd.read_parquet("data/masses.parquet")
def prep(p):
    p = p.merge(feat, on=["course_id","num"], how="left").merge(mas, on=["course_id","num"], how="left")
    p["log_sp_part"] = np.log(p["sp_part"]); return p.sort_values(["course_id","num"]).reset_index(drop=True)
cal, te = prep(pd.read_parquet("data/exp_v3_calib.parquet")), prep(pd.read_parquet("data/exp_v3_pred.parquet"))
X = ["score","log_p_marche","mouvement","log_sp_part","sp_sur_sg","dsq_pop","q_pop"]
tq = quinte.table_quinte(pd.read_parquet("data/rapports.parquet"))
def fit(c):
    ms=[]
    for r in range(1,6):
        ok = c.groupby("course_id")["place_num"].transform(lambda s:(s==r).sum()==1)
        d = c[ok & ~(c.place_num<r)]
        ms.append(LogitConditionnel(l2=0.01).fit(d[X].to_numpy(), d["course_id"], (d.place_num==r).to_numpy()))
    return ms
rng = np.random.default_rng(0)
def sims(U, n=20000):
    k=U.shape[1]; pris=np.zeros((n,k),bool)
    for r in range(5):
        g=U[r][None,:]+rng.gumbel(size=(n,k)); g[pris]=-np.inf; pris[np.arange(n),g.argmax(1)]=True
    return pris
out=[]
for fold in sorted(te.fold.unique()):
    ms=fit(cal[cal.fold==fold]); t=te[(te.fold==fold)&te.course_id.isin(tq.keys())]
    for cid,g in t.groupby("course_id"):
        tt=tq[cid]
        if not tt["des"]: continue
        g=g[g[X].notna().all(1)]
        U=np.vstack([m.utilite(g[X].to_numpy()) for m in ms]); P=sims(U); pt5=P.mean(0)
        o=np.argsort(-pt5); nums=g.num.astype(int).to_numpy()
        row=dict(course_id=cid,date=g.date.iloc[0],partants=len(g),cote_fav=float(np.exp(-g.log_p_marche.max())) if g.log_p_marche.notna().any() else np.nan)
        for N in (5,6,7,8,9,10):
            sel=o[:N]; row[f"pc{N}"]=P[:,sel].sum(1).__eq__(5).mean()
            pick=[int(x) for x in nums[sel]]
            row[f"g{N}"]=sum(quinte.gain(c,tt) for c in combinations(pick,5)); row[f"m{N}"]=len(list(combinations(pick,5)))
            row[f"ok{N}"]=int(tt["des"][0]<=set(pick))
        out.append(row)
    print(fold,len(out),flush=True)
pd.DataFrame(out).to_parquet("/home/user/sel/sel.parquet")
