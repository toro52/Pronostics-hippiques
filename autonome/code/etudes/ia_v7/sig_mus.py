# Copie v7 (20/11/2026) : + variable EXTRA (fichiers du jour) et OUT. Original figé inchangé.
# 20/11/2026 : signaux candidats A, B, C (regles.md), information des jours précédents seulement.
# Sortie /tmp/claude-0/k/pistes_rows.npz : clés (date,R,C,num) + signaux. Usage : python3 -I signaux.py
import os, json, glob, math, collections, unicodedata, numpy as np, datetime as dt
files = sorted(glob.glob("/mnt/project-files/historique/2[0-9][0-9][0-9][0-9][0-9].jsonl"))
files += [x for x in os.environ.get("EXTRA","").split(":") if x]  # v7 : programme du jour (sans arrivée)
jours = collections.defaultdict(list); seen = set()
for f in files:
    for l in open(f):
        try: c = json.loads(l)
        except Exception: continue
        if c.get("pays") != "FRA": continue
        k = (c["date"], c["R"], c["C"])
        if k in seen: continue
        seen.add(k); jours[c["date"]].append(c)
NOMS = ["A_recul_k", "A_poids_k", "A_poids_k_rel", "B_jk_taux", "B_jk_n", "B_jk_x_lcote", "C_mus", "C_mus_rel", "C_mus_rang"]
def norm(s): return unicodedata.normalize("NFD", str(s or "")).encode("ascii", "ignore").decode().upper().replace(" ", "_")
def lourd(t): t = norm(t); return 1.0 if ("LOURD" in t or "COLLANT" in t or "TRES_SOUPLE" in t) else 0.0
JK = collections.defaultdict(collections.deque)  # jockey -> deque[(jour_ord, top5)]
HS = collections.defaultdict(list)  # cheval -> [(jour_ord, disc, alloc, place)] plus récente d'abord
glob_k = glob_n = 0
VAL = {1: 1, 2: .8, 3: .65, 4: .5, 5: .4, 6: .2, 7: .2, 8: .2, 9: .2}
keys, rows = [], []
for d in sorted(jours):
    o = dt.date.fromisoformat(d).toordinal(); L = jours[d]
    for q in JK.values():
        while q and q[0][0] < o - 365: q.popleft()
    m = glob_k / glob_n if glob_n else 0.5
    for c in L:
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if len(P) < 2: continue
        dist = c.get("dist") or 0; fk = (1 + lourd(c.get("terrain"))) * (math.sqrt(dist / 1600) if dist > 0 else 1)
        trot = c.get("disc") in ("ATTELE", "MONTE")
        X = []
        for p in P:
            rec = ((p.get("handicapDistance") or dist) - dist) / 25 if (trot and dist) else 0.0
            po = (p.get("handicapPoids") or 0) / 10 if c.get("spec") != "TROT_ATTELE" else 0
            po = po if po > 0 else math.nan
            q = JK.get(p.get("driver")); n = len(q) if q else 0; k = sum(x[1] for x in q) if q else 0
            tx = (k + 20 * m) / (n + 20); ref = p.get("dernierRapportReference") or p.get("dernierRapportDirect") or 0
            H = HS.get(p.get("nom"), [])[:8]; sw = sv = 0.0
            for i, (oj, ds, al, pl) in enumerate(H):
                v = VAL.get(pl, 0.05); w = 0.8 ** i * 0.5 ** ((o - oj) / 90) * (0.5 + math.log(1 + (al or 0) / 10000)) * (1 if ds == c.get("disc") else 0.6)
                sw += w; sv += w * v
            mus = sv / (sw + 1) if H else math.nan
            X.append([rec * fk, po * fk, math.nan, tx, n, tx * math.log(ref) if ref > 1 else math.nan, mus, math.nan, math.nan])
        pk = [x[1] for x in X if not math.isnan(x[1])]; mp = sum(pk) / len(pk) if len(pk) >= 3 else None
        mu = [x[6] for x in X if not math.isnan(x[6])]; mm = sum(mu) / len(mu) if len(mu) >= 3 else None
        ordm = sorted(range(len(X)), key=lambda i: -X[i][6] if not math.isnan(X[i][6]) else 1e9)
        for r, i in enumerate(ordm): X[i][8] = r + 1
        for x in X:
            if mp is not None and not math.isnan(x[1]): x[2] = x[1] - mp
            if mm is not None and not math.isnan(x[6]): x[7] = x[6] - mm
        if d >= "2024-03-01":
            for p, x in zip(P, X): keys.append((d, c["R"], c["C"], p["numPmu"])); rows.append(x)
    # mise à jour après la journée
    for c in L:
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if not any(p.get("ordreArrivee") == 1 for p in P): continue
        for p in P:
            pl = p.get("ordreArrivee"); t5 = 1 if pl and pl <= 5 else 0
            if p.get("driver"): JK[p["driver"]].append((o, t5))
            glob_k += t5; glob_n += 1
            h = HS[p.get("nom")]; h.insert(0, (o, c.get("disc"), c.get("prix"), pl)); del h[8:]
np.savez(os.environ.get("OUT","/tmp/claude-0/k/pistes_rows.npz"), keys=np.array(keys, dtype=object), X=np.array(rows, np.float32), noms=np.array(NOMS))
print("lignes", len(rows), "jusqu'au", max(jours))
