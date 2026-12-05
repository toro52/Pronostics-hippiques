# Copie v7 (20/11/2026) : + variable EXTRA (fichiers du jour) et OUT. Original figé inchangé.
# 18/11/2026 : signaux « idées Turfolio » (regles.md) pour chaque partant, à partir des seules courses des jours précédents.
# Historique : historique_hf/ avant 2024, historique/ à partir de 2024. Sortie : os.environ.get("OUT","/tmp/claude-0/k/turf_rows.npz")
# clés (date,R,C,num) des courses ≥ 2024 + 19 signaux. Usage : python3 -I signaux_turfolio.py [AAAA-MM-JJ fin incluse]
import json, glob, os, sys, math, numpy as np, collections
FIN = sys.argv[1] if len(sys.argv) > 1 else "9999"
files = [f for f in sorted(glob.glob("/mnt/project-files/historique_hf/2*.jsonl")) if os.path.basename(f) < "2024" and os.path.basename(f) >= "2016"]
files += sorted(glob.glob("/mnt/project-files/historique/2[0-9][0-9][0-9][0-9][0-9].jsonl"))
files += [x for x in os.environ.get("EXTRA","").split(":") if x]  # v7 : programme du jour (sans arrivée)
NOMS = ["fl_relplace", "fl_n", "fl_top3", "fl_lcote",
        "eh", "eh_rel", "eh_rang", "ed", "ed_rel", "ed_rang", "et", "et_rel", "et_rang", "eh_n",
        "rc_top3", "rc_rang", "rc_n", "fl_relplace_rel", "rc_top3_rel"]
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
    for d in sorted(jours): yield d, sorted(jours[d], key=lambda c: c.get("depart") or 0)
E = {"h": collections.defaultdict(lambda: 1500.0), "d": collections.defaultdict(lambda: 1500.0), "t": collections.defaultdict(lambda: 1500.0)}
NB = collections.Counter()
HIST = collections.defaultdict(list)  # nom -> [(relplace, top3, lcote, p3cote, rangcote, place)] plus récente d'abord
K = 32.0
def rel(v):
    f = [x for x in v if not math.isnan(x)]
    if len(f) < 3: return [math.nan] * len(v)
    m = sum(f) / len(f); return [x - m if not math.isnan(x) else math.nan for x in v]
def rang(v):
    o = sorted(range(len(v)), key=lambda i: -v[i] if not math.isnan(v[i]) else 1e9); r = [0] * len(v)
    for k, i in enumerate(o): r[i] = k + 1
    return r
keys, rows = [], []
for d, L in courses():
    upd = []
    for c in L:
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if len(P) < 2: continue
        n = len(P)
        # ---- signaux (avant mise à jour du jour)
        if d >= "2024-01-01":
            X = []
            for p in P:
                H = HIST.get(p.get("nom"), [])[:20]
                if H:
                    w = [0.5 ** (i / 5) for i in range(len(H))]; sw = sum(w)
                    fl = [sum(wi * h[0] for wi, h in zip(w, H)) / sw, len(H), sum(h[1] for h in H) / len(H),
                          np.mean([h[2] for h in H if not math.isnan(h[2])]) if any(not math.isnan(h[2]) for h in H) else math.nan]
                else: fl = [math.nan, 0, math.nan, math.nan]
                H10 = [h for h in H[:10] if not math.isnan(h[3])]
                rc = [sum(h[1] - h[3] for h in H10) / len(H10), sum(h[4] - h[5] for h in H10) / len(H10), len(H10)] if H10 else [math.nan, math.nan, 0]
                eh, ed, et = E["h"][p.get("nom")], E["d"][p.get("driver")], E["t"][p.get("entraineur")]
                X.append([fl, [eh, ed, et, NB[p.get("nom")]], rc])
            for j, key in enumerate(("eh", "ed", "et")):
                v = [x[1][j] for x in X]; rv = rel(v); rg = rang(v)
                for x, a, b in zip(X, rv, rg): x.append((a, b))
            frel = rel([x[0][0] for x in X]); rrel = rel([x[2][0] for x in X])
            for p, x, a, b in zip(P, X, frel, rrel):
                fl, (eh, ed, et, nbh), rc, sh, sd, st = x
                keys.append((d, c["R"], c["C"], p["numPmu"]))
                rows.append(fl + [eh, sh[0], sh[1], ed, sd[0], sd[1], et, st[0], st[1], nbh] + rc + [a, b])
        upd.append((c, P))
    # ---- mises à jour après la journée
    for c, P in upd:
        n = len(P)
        pl = [p.get("ordreArrivee") or 0 for p in P]
        if not any(x == 1 for x in pl): continue
        nc = [x for x in pl if x > 0]; bas = (max(nc) + 1 + n) / 2 if nc else n
        place = [x if x > 0 else bas for x in pl]
        cot = [p.get("dernierRapportDirect") or 0 for p in P]
        inv = [1 / x if x and x > 1 else 0 for x in cot]; ti = sum(inv)
        oc = sorted(range(n), key=lambda i: cot[i] if cot[i] and cot[i] > 1 else 999); rkc = [0] * n
        for k, i in enumerate(oc): rkc[i] = k + 1
        for i, p in enumerate(P):
            pw = inv[i] / ti if ti else math.nan
            HIST[p.get("nom")].insert(0, (min(place[i], n) / n, 1 if 0 < pl[i] <= 3 else 0, math.log(cot[i]) if cot[i] and cot[i] > 1 else math.nan,
                                        1 - (1 - pw) ** 3 if not math.isnan(pw) else math.nan, rkc[i], min(place[i], n)))
            del HIST[p.get("nom")][20:]
        for key, fld in (("h", "nom"), ("d", "driver"), ("t", "entraineur")):
            R = np.array([E[key][p.get(fld)] for p in P]); pa = np.array(place, float)
            Ex = (1 / (1 + 10 ** ((R[None, :] - R[:, None]) / 400))).sum(1) - 0.5
            Ac = (pa[None, :] > pa[:, None]).sum(1) + 0.5 * ((pa[None, :] == pa[:, None]).sum(1) - 1)
            dR = K * (Ac - Ex) / (n - 1)
            for p, x in zip(P, dR):
                if p.get(fld): E[key][p.get(fld)] += x
        for p in P: NB[p.get("nom")] += 1
    if d.endswith("-01"): print(d, len(keys), flush=True)
np.savez_compressed(os.environ.get("OUT","/tmp/claude-0/k/turf_rows.npz"), keys=np.array(keys, dtype=object), X=np.array(rows, np.float32), noms=np.array(NOMS))
print("fini", len(keys))
