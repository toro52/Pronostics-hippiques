# Copie v8 (21/11/2026) de nouvelles_donnees/signaux_n2.py + EXTRA (programme du jour). Original inchangé.
# 20/11/2026 bloc N2 : infos PMU déjà présentes jamais exploitées (voir regles.md). Info des jours précédents seulement.
# Historique : historique_hf/ 2016-2023 + historique/ 2024→ (toutes courses, y compris étranger, pour l'historique cheval).
# Sortie /tmp/claude-0/k/n2_rows.npz (keys = (date,R,C,num), même rattachement que les autres blocs)
import json, glob, os, sys, math, collections, datetime as dt, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/k/n2_rows.npz"
files = [f for f in sorted(glob.glob("/mnt/project-files/historique_hf/2*.jsonl")) if "2016" <= os.path.basename(f) < "2024"]
files += sorted(glob.glob("/mnt/project-files/historique/2[0-9][0-9][0-9][0-9][0-9].jsonl"))
files += [x for x in os.environ.get("EXTRA", "").split(":") if x]
NOMS = ["N_ent_chg", "N_ent_n", "N_d4_1re", "N_fer_chg", "N_fer_plus", "N_oeil_1re", "N_etr_der", "N_etr_365", "N_ent_etr",
        "N_c30", "N_c60", "N_rapp7", "N_ddist", "N_disc_chg", "N_hip_1re", "N_suppl", "N_recl_rel", "N_decharge",
        "N_drv_ent", "N_drv_1re", "N_drv_n"]
def niv(fer):  # 0 ferré … 4 déferré des 4 (protégé = 0,5)
    if not fer: return 0.0
    s = 0.0
    if "DEFERRE_ANTERIEURS_POSTERIEURS" in fer: return 4.0
    if "DEFERRE_ANTERIEURS" in fer or "DEFERRE_POSTERIEURS" in fer or "DEFERRRE_PO" in fer: s += 2
    if "PROTEGE" in fer: s += 1
    return s
def nm(s): return (s or "").replace(" ", "").upper()
jours = collections.defaultdict(list); seen = set()
for f in files:
    for l in open(f):
        try: c = json.loads(l)
        except Exception: continue
        k = (c["date"], c["R"], c["C"], c.get("hip"))
        if k in seen: continue
        seen.add(k); jours[c["date"]].append(c)
H = collections.defaultdict(list)  # cheval -> [dict] récent d'abord (max 30)
keys, rows = [], []
for d in sorted(jours):
    o = dt.date.fromisoformat(d).toordinal(); L = jours[d]
    for c in L:
        if c.get("pays") != "FRA" or d < "2024-01-01": continue
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if len(P) < 2: continue
        trot = c.get("disc") in ("ATTELE", "MONTE")
        recl = [p.get("tauxReclamation") or 0 for p in P]; rm = np.mean([x for x in recl if x] or [0])
        for p in P:
            h = H.get(p.get("nom"), []); last = h[0] if h else None
            ent = nm(p.get("entraineur")); drv = nm(p.get("driver")); fer = niv(p.get("deferre")) if trot else math.nan
            x = [
                (1.0 if last["ent"] != ent else 0.0) if last else math.nan,
                float(sum(1 for e in h if e["ent"] == ent)) if h else math.nan,
                (1.0 if fer == 4 and not any(e["fer"] == 4 for e in h) else 0.0) if (trot and h) else math.nan,
                (1.0 if fer != last["fer"] else 0.0) if (trot and last and not math.isnan(last["fer"])) else math.nan,
                (fer - last["fer"]) if (trot and last and not math.isnan(last["fer"])) else math.nan,
                (1.0 if p.get("oeilleres", "SANS_OEILLERES") != "SANS_OEILLERES" and not any(e["oeil"] for e in h) else 0.0) if h else math.nan,
                (1.0 if last["pays"] != "FRA" else 0.0) if last else math.nan,
                float(sum(1 for e in h if e["pays"] != "FRA" and e["o"] >= o - 365)),
                1.0 if (p.get("paysEntrainement") and p.get("paysEntrainement") != "France") else 0.0,
                float(sum(1 for e in h if e["o"] >= o - 30)), float(sum(1 for e in h if e["o"] >= o - 60)),
                (1.0 if o - last["o"] <= 7 else 0.0) if last else math.nan,
                ((c.get("dist") or 0) - last["dist"]) if (last and last["dist"]) else math.nan,
                (1.0 if last["disc"] != c.get("disc") else 0.0) if last else math.nan,
                (1.0 if not any(e["hip"] == c.get("hip") for e in h) else 0.0) if h else math.nan,
                1.0 if (p.get("supplement") or 0) > 0 else 0.0,
                (math.log((p.get("tauxReclamation") or 0) / rm) if (p.get("tauxReclamation") and rm) else math.nan),
                ((p.get("handicapPoids") or 0) - (p.get("poidsConditionMonte") or 0)) / 10 if (p.get("poidsConditionMonte") and p.get("handicapPoids")) else math.nan,
                1.0 if drv and drv == ent else 0.0,
                (1.0 if not any(e["drv"] == drv for e in h) else 0.0) if h else math.nan,
                float(sum(1 for e in h if e["drv"] == drv)) if h else math.nan,
            ]
            keys.append((d, c["R"], c["C"], p["numPmu"])); rows.append(x)
    for c in L:  # mise à jour après la journée
        trot = c.get("disc") in ("ATTELE", "MONTE")
        for p in c["p"]:
            if p.get("statut") != "PARTANT" or not p.get("nom"): continue
            e = dict(o=o, ent=nm(p.get("entraineur")), drv=nm(p.get("driver")), fer=niv(p.get("deferre")) if trot else math.nan,
                     oeil=p.get("oeilleres", "SANS_OEILLERES") != "SANS_OEILLERES", pays=c.get("pays"), dist=c.get("dist") or 0,
                     disc=c.get("disc"), hip=c.get("hip"))
            h = H[p["nom"]]; h.insert(0, e)
            if len(h) > 30: h.pop()
np.savez(OUT, keys=np.array(keys, dtype=object), X=np.array(rows, np.float32), noms=np.array(NOMS))
print("lignes", len(rows), "jusqu au", max(k[0] for k in keys))
