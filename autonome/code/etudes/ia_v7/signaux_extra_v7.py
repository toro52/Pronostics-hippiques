# 20/11/2026 IA v7 : signaux « audace » supplémentaires, information des jours précédents seulement.
# Historique : historique_hf/ 2016-2023 + historique/ 2024→. Sortie /tmp/claude-0/k/extra_rows.npz
# E : forme récente entraîneur / jockey (30 et 90 jours, top5 et victoires, lissées)
# K : notes Elo par discipline (trot / plat-obstacle) pour cheval, K=64 « nerveuse » cheval
# Q : classe : niveau Elo moyen des champs des 5 dernières courses du cheval − niveau Elo du champ du jour ; tendance Elo cheval
# J : changement de jockey : Elo jockey du jour − Elo du jockey de la dernière course
import json, glob, os, sys, math, collections, datetime as dt, numpy as np
FIN = sys.argv[1] if len(sys.argv) > 1 else "9999"
files = [f for f in sorted(glob.glob("/mnt/project-files/historique_hf/2*.jsonl")) if "2016" <= os.path.basename(f) < "2024"]
files += sorted(glob.glob("/mnt/project-files/historique/2[0-9][0-9][0-9][0-9][0-9].jsonl"))
files += [x for x in os.environ.get("EXTRA","").split(":") if x]
NOMS = ["E_ent30_t5", "E_ent90_t5", "E_ent90_v", "E_ent90_n", "E_jk30_t5", "E_jk90_v", "E_jk90_n", "E_ent30_rel",
        "K_ehd", "K_ehd_rel", "K_ehd_rang", "K_eh64", "K_eh64_rel",
        "Q_classe", "Q_tend", "Q_champ", "J_chg", "S_jours_top3", "S_nb_top3_1an"]
def courses():
    seen = set(); jours = collections.defaultdict(list)
    for f in files:
        for l in open(f):
            try: c = json.loads(l)
            except Exception: continue
            if c.get("pays") != "FRA" or c["date"] > FIN: continue
            k = (c["date"], c["R"], c["C"])
            if k in seen: continue
            seen.add(k); jours[c["date"]].append(c)
    for d in sorted(jours): yield d, jours[d]
dd = lambda: collections.defaultdict(lambda: 1500.0)
EH, ED, EHT, EHP, EH64 = dd(), dd(), dd(), dd(), dd()
ENT = collections.defaultdict(collections.deque); JK = collections.defaultdict(collections.deque)  # (ord, t5, win)
HC = collections.defaultdict(list)  # cheval -> [(champ_elo, elo_apres, jockey)] récent d'abord
T3 = collections.defaultdict(list)  # cheval -> ordinals des top3
G = [0, 0, 0]
def rel(v):
    f = [x for x in v if not math.isnan(x)]
    if len(f) < 3: return [math.nan] * len(v)
    m = sum(f) / len(f); return [x - m if not math.isnan(x) else math.nan for x in v]
def rang(v):
    o = sorted(range(len(v)), key=lambda i: -v[i] if not math.isnan(v[i]) else 1e9); r = [0] * len(v)
    for k, i in enumerate(o): r[i] = k + 1
    return r
def forme(q, o, jours, m, a=20):
    x = [e for e in q if e[0] >= o - jours]; n = len(x)
    return (sum(e[1] for e in x) + a * m[0]) / (n + a), (sum(e[2] for e in x) + a * m[1]) / (n + a), n
def elo(E, P, place, K=32.0, fld="nom"):
    n = len(P); R = np.array([E[p.get(fld)] for p in P]); pa = np.array(place, float)
    Ex = (1 / (1 + 10 ** ((R[None, :] - R[:, None]) / 400))).sum(1) - 0.5
    Ac = (pa[None, :] > pa[:, None]).sum(1) + 0.5 * ((pa[None, :] == pa[:, None]).sum(1) - 1)
    for p, x in zip(P, K * (Ac - Ex) / (n - 1)):
        if p.get(fld): E[p.get(fld)] += x
keys, rows = [], []
for d, L in courses():
    o = dt.date.fromisoformat(d).toordinal()
    for Q in (ENT, JK):
        for q in Q.values():
            while q and q[0][0] < o - 90: q.popleft()
    m = (G[0] / G[2], G[1] / G[2]) if G[2] else (0.4, 0.1)
    for c in L:
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if len(P) < 2 or d < "2024-01-01": continue
        trot = c.get("disc") in ("ATTELE", "MONTE"); EK = EHT if trot else EHP
        champ = float(np.mean([EH[p.get("nom")] for p in P]))
        X = []
        for p in P:
            e30 = forme(ENT[p.get("entraineur")], o, 30, m); e90 = forme(ENT[p.get("entraineur")], o, 90, m)
            j30 = forme(JK[p.get("driver")], o, 30, m); j90 = forme(JK[p.get("driver")], o, 90, m)
            H = HC.get(p.get("nom"), [])
            cl = float(np.mean([h[0] for h in H[:5]])) - champ if H else math.nan
            td = EH[p.get("nom")] - H[min(4, len(H) - 1)][1] if len(H) >= 2 else math.nan
            jc = ED[p.get("driver")] - ED[H[0][2]] if H and H[0][2] and H[0][2] != p.get("driver") else 0.0
            t3 = T3.get(p.get("nom"), [])
            X.append([e30[0], e90[0], e90[1], e90[2], j30[0], j90[1], j90[2], math.nan,
                      EK[p.get("nom")], math.nan, math.nan, EH64[p.get("nom")], math.nan,
                      cl, td, champ, jc, (o - t3[0]) if t3 else math.nan, sum(1 for x in t3 if x >= o - 365)])
        for col, src in ((7, 0), (9, 8), (12, 11)):
            for x, v in zip(X, rel([x[src] for x in X])): x[col] = v
        for x, r in zip(X, rang([x[8] for x in X])): x[10] = r
        for p, x in zip(P, X): keys.append((d, c["R"], c["C"], p["numPmu"])); rows.append(x)
    for c in L:  # mises à jour après la journée
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if len(P) < 2: continue
        pl = [p.get("ordreArrivee") or 0 for p in P]
        if not any(x == 1 for x in pl): continue
        n = len(P); nc = [x for x in pl if x > 0]; bas = (max(nc) + 1 + n) / 2 if nc else n
        place = [x if x > 0 else bas for x in pl]
        champ = float(np.mean([EH[p.get("nom")] for p in P]))
        trot = c.get("disc") in ("ATTELE", "MONTE")
        elo(EH, P, place); elo(ED, P, place, fld="driver"); elo(EHT if trot else EHP, P, place); elo(EH64, P, place, K=64.0)
        for p, x in zip(P, pl):
            t5 = 1 if 0 < x <= 5 else 0; w = 1 if x == 1 else 0
            if p.get("entraineur"): ENT[p["entraineur"]].append((o, t5, w))
            if p.get("driver"): JK[p["driver"]].append((o, t5, w))
            G[0] += t5; G[1] += w; G[2] += 1
            h = HC[p.get("nom")]; h.insert(0, (champ, EH[p.get("nom")], p.get("driver"))); del h[6:]
            if 0 < x <= 3: T3[p.get("nom")].insert(0, o)
    if d.endswith("-01-01"): print(d, len(keys), flush=True)
np.savez(os.environ.get("OUT","/tmp/claude-0/k/extra_rows.npz"), keys=np.array(keys, dtype=object), X=np.array(rows, np.float32), noms=np.array(NOMS))
print("fini", len(keys))
