# 20/11/2026 v7.1 : signaux terrain (tout l'historique) et temps par tronçon (collecte/temps, 2026 seulement), info des jours précédents seulement.
# Sortie OUT (défaut /tmp/claude-0/k/tt_rows.npz). EXTRA = programme du jour (sans arrivée) comme les autres scripts v7.
import json, glob, os, math, collections, datetime as dt, unicodedata, numpy as np
files = [f for f in sorted(glob.glob("/mnt/project-files/historique_hf/2*.jsonl")) if "2016" <= os.path.basename(f) < "2024"]
files += sorted(glob.glob("/mnt/project-files/historique/2[0-9][0-9][0-9][0-9][0-9].jsonl"))
files += [x for x in os.environ.get("EXTRA", "").split(":") if x]
NOMS = ["T_ter", "T_psf", "T_apt", "T_apt_n", "T_apt_rel", "V_fin", "V_top", "V_n", "V_jours", "V_fin_rel", "V_top_rel", "V_cache", "V_tete"]
def norm(s): return unicodedata.normalize("NFD", str(s or "")).encode("ascii", "ignore").decode().upper().strip()
TER = {"LEGER": 1, "BON LEGER": 1.5, "BON": 2, "BON SOUPLE": 3, "SOUPLE": 4, "TRES SOUPLE": 5, "COLLANT": 5.5, "LOURD": 6, "TRES LOURD": 7}
def ter(t):
    t = norm(t)
    if not t: return math.nan, math.nan
    if "PSF" in t: return math.nan, 1.0
    return TER.get(t, math.nan), 0.0
def classe(v, psf):  # 0 PSF, 1 sec/bon, 2 souple, 3 lourd
    if psf == 1: return 0
    if math.isnan(v): return None
    return 1 if v <= 2.5 else 2 if v <= 5 else 3
# ---- temps par tronçon : par jour, liste (nom, fin_z, top_z, cache, tete)
TJ = collections.defaultdict(list)
def z(v):
    a = np.array([x if x is not None else np.nan for x in v], float); m = np.nanmean(a); s = np.nanstd(a)
    return (a - m) / s if s > 0 and np.isfinite(s) else np.full(len(a), np.nan)
for f in sorted(glob.glob("/mnt/project-files/collecte/temps/2*.json")):
    try: d = json.load(open(f))
    except Exception: continue
    for c in d.get("courses", {}).values():
        lt = (c.get("letrot") or {}).get("chevaux") or []; fg = (c.get("fg") or {}).get("chevaux") or []
        if len(lt) >= 5:
            fin = -z([h.get("rk_Last500") for h in lt]); top = -z([h.get("rk_Last1000") for h in lt]); tete = [h.get("cl_20001500") or math.nan for h in lt]
            rg = [h.get("rang") or 99 for h in lt]; n = len(lt)
            for h, a, b, r, t in zip(lt, fin, top, rg, tete):
                TJ[d["date"]].append((h.get("nom"), a, b, (a if np.isfinite(a) else 0) - (-(min(r, n) - (n + 1) / 2) / (n / 3.5)), (t if t and t > 0 else math.nan) / n))
        elif len(fg) >= 5:
            d6 = [h.get("der600_ms") if h.get("der600_ms") and h["der600_ms"] < 60000 else None for h in fg]
            fin = -z(d6); top = z([h.get("vmax") for h in fg]); n = len(fg)
            for h, a, b in zip(fg, fin, top):
                r = h.get("rang") or 99; p = h.get("passages") or []
                TJ[d["date"]].append((h.get("nom"), a, b, (a if np.isfinite(a) else 0) - (-(min(r, n) - (n + 1) / 2) / (n / 3.5)), (p[1][1] / n) if len(p) > 1 and p[1][1] else math.nan))
def courses():
    seen = set(); jours = collections.defaultdict(list)
    for f in files:
        for l in open(f):
            try: c = json.loads(l)
            except Exception: continue
            if c.get("pays") != "FRA": continue
            k = (c["date"], c["R"], c["C"])
            if k in seen: continue
            seen.add(k); jours[c["date"]].append(c)
    for d in sorted(jours): yield d, jours[d]
AP = collections.defaultdict(lambda: [[0.0, 0] for _ in range(4)])  # cheval -> par classe [somme relplace, n]
ALL = collections.defaultdict(lambda: [0.0, 0])
VT = collections.defaultdict(list)  # cheval -> [(ord, fin, top, cache, tete)] récent d'abord
def rel(v):
    f = [x for x in v if not math.isnan(x)]
    if len(f) < 3: return [math.nan] * len(v)
    m = sum(f) / len(f); return [x - m if not math.isnan(x) else math.nan for x in v]
keys, rows = [], []
for d, L in courses():
    o = dt.date.fromisoformat(d).toordinal()
    for c in L:
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if len(P) < 2 or d < "2024-01-01": continue
        tv, psf = ter(c.get("terrain")); cl = classe(tv, psf); X = []
        for p in P:
            nm = p.get("nom"); a = ALL.get(nm)
            if cl is not None and a and a[1]:
                s, n = AP[nm][cl]; apt = ((s + 3 * a[0] / a[1]) / (n + 3)) - a[0] / a[1] if True else math.nan; an = n
            else: apt, an = math.nan, 0
            H = VT.get(nm, [])[:3]
            if H:
                fin = np.nanmean([h[1] for h in H]) if any(np.isfinite(h[1]) for h in H) else math.nan
                top = np.nanmean([h[2] for h in H]) if any(np.isfinite(h[2]) for h in H) else math.nan
                cache = float(np.mean([h[3] for h in H])); tete = np.nanmean([h[4] for h in H]) if any(np.isfinite(h[4]) for h in H) else math.nan
                X.append([tv, psf, apt, an, math.nan, fin, top, len(VT[nm]), o - H[0][0], math.nan, math.nan, cache, tete])
            else: X.append([tv, psf, apt, an, math.nan, math.nan, math.nan, 0, math.nan, math.nan, math.nan, math.nan, math.nan])
        for col, src in ((4, 2), (9, 5), (10, 6)):
            for x, v in zip(X, rel([x[src] for x in X])): x[col] = v
        for p, x in zip(P, X): keys.append((d, c["R"], c["C"], p["numPmu"])); rows.append(x)
    for c in L:  # mises à jour après la journée
        P = [p for p in c["p"] if p.get("statut") == "PARTANT"]
        if len(P) < 2: continue
        pl = [p.get("ordreArrivee") or 0 for p in P]
        if not any(x == 1 for x in pl): continue
        n = len(P); tv, psf = ter(c.get("terrain")); cl = classe(tv, psf)
        for p, x in zip(P, pl):
            r = (x if x > 0 else n) / n; nm = p.get("nom"); ALL[nm][0] += r; ALL[nm][1] += 1
            if cl is not None: AP[nm][cl][0] += r; AP[nm][cl][1] += 1
    for nm, a, b, cc, t in TJ.get(d, []):
        VT[nm].insert(0, (o, a, b, cc, t)); del VT[nm][6:]
np.savez(os.environ.get("OUT", "/tmp/claude-0/k/tt_rows.npz"), keys=np.array(keys, dtype=object), X=np.array(rows, np.float32), noms=np.array(NOMS))
print("fini", len(keys), "chevaux trackés", len(VT))
