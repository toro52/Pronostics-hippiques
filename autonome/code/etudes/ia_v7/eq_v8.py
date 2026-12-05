# Copie v8 (21/11/2026) de nouvelles_donnees/signaux_eq.py + EXTRA (programme du jour). Original inchangé.
# 20/11/2026 bloc EQ : Equidia avant course (veille) + commentaire de la DERNIÈRE course du cheval (excuse, fin de course…).
# Entrées : collecte/equidia/AAAAMMJJ.jsonl (collecte_equidia.py), historique/ (nom ↔ numéro, cote de référence).
# 20/11 : cote_evol (get_last_cote_off) EXCLU : relevé après la course = dernière évolution de cote, fuite du futur.
# Sortie : /tmp/claude-0/k/eq_rows.npz (keys = (date,R,C,num)). Information des jours précédents seulement pour les commentaires.
import json, glob, os, re, math, sys, collections, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/k/eq_rows.npz"
EQ = {}
for f in sorted(glob.glob("/mnt/project-files/collecte/equidia/2*.jsonl")):
    if not os.path.exists(f + ".done"): continue
    for l in open(f):
        c = json.loads(l); EQ[(c["date"], c["R"], c["C"])] = c["p"]
RX = {k: re.compile(v, re.I) for k, v in dict(
    exc=r"gên|enferm|sans (?:espace|ouverture)|ouverture|bouscul|heurt|coinc|bloqu|patient|retenu|freiné|n'a pu placer|n'a pas pu placer|pas trouvé|trop tard|tardivement|perdu (?:du|beaucoup de) terrain|mal parti|départ (?:manqué|raté)|manqué son départ|a dû|contrari|serré",
    large=r"nez au vent|sans abri|troisième ligne|quatrième ligne|en dehors|à l'extérieur|large",
    fin=r"bien fini|fini fort|finit fort|bien venu|bien terminé|terminé (?:vite|fort|avec)|vite en fin|bonne fin|progress|bien soutenu|en trombe|fort",
    faible=r"céd|faibli|dominé|n'a pu suivre|décroch|rétrograd|éteint|recul|sans réaction|sans ressource|à la peine|lâché",
    faute=r"fauti|faute|galop|disqualifi|tombé|arrêté|dérob",
    abri=r"à l'abri|dans le dos|caché|bien placé|en bonne position|économis").items()}
NOMS = ["Q_pos", "Q_pos_rel", "Q_notenum", "Q_lcotej", "Q_cotej_vs_ref", "Q_note", "Q_note_rel", "Q_apt", "Q_forme", "Q_cond", "Q_tandem",
        "Q_chrono", "Q_terrain", "Q_pronos", "Q_bruits", "Q_d4_1re", "Q_oeil_1re",
        "X_exc", "X_large", "X_fin", "X_faible", "X_faute", "X_abri", "X_len", "X_jours", "X_exc_place"]
def f(x):
    try: return float(x)
    except Exception: return math.nan
races = []; seen = set()
for fn in sorted(glob.glob("/mnt/project-files/historique/2[0-9][0-9][0-9][0-9][0-9].jsonl")) + [x for x in os.environ.get("EXTRA", "").split(":") if x]:
    for l in open(fn):
        c = json.loads(l); k = (c["date"], c["R"], c["C"])
        if c.get("pays") != "FRA" or k in seen: continue
        seen.add(k); races.append(c)
races.sort(key=lambda c: (c["date"], c.get("depart") or 0))
LAST = {}  # nom -> (date, dict de mots, place)
keys, rows = [], []; jour = None; pend = []
import datetime as dt
def flush():
    for c, P in pend:
        e = EQ.get((c["date"], c["R"], c["C"])) or {}
        for p in P:  # dernière course du cheval : son commentaire, sinon rien (pas de commentaire périmé)
            t = (e.get(str(p["numPmu"])) or {}).get("comm")
            if not t: LAST.pop(p["nom"], None)
            else: LAST[p["nom"]] = (c["date"], {k: len(r.findall(t)) for k, r in RX.items()}, p.get("ordreArrivee") or 99, len(t))
for c in races:
    if c["date"] != jour: flush(); pend = []; jour = c["date"]
    P = [p for p in c["p"] if p.get("statut") == "PARTANT"]; pend.append((c, P))
    if len(P) < 2: continue
    e = EQ.get((c["date"], c["R"], c["C"])) or {}
    notes = [f((e.get(str(p["numPmu"])) or {}).get("note_equidia")) for p in P]; nm_ = np.nanmean(notes) if any(not math.isnan(x) for x in notes) else math.nan
    for p, note in zip(P, notes):
        q = e.get(str(p["numPmu"])) or {}; ref = p.get("dernierRapportReference") or p.get("dernierRapportDirect")
        cj = f(q.get("cote_j")); ev = q.get("cote_evol") or {}
        evv = f(ev.get("rapp_evol")) * (-1 if ev.get("tendance_signe") == "-" else 1) if ev else math.nan
        x = [f(q.get("position")), f(q.get("position")) / len(P), f(q.get("note_num")), math.log(cj) if cj > 0 else math.nan,
             (math.log(cj) - math.log(ref)) if (cj > 0 and ref) else math.nan, note, note - nm_, f(q.get("aptitudes")), f(q.get("forme_cheval")),
             f(q.get("conditions")), f(q.get("tandem")), f(q.get("chronos")), f(q.get("apt_terrain")), f(q.get("pronos")), f(q.get("bruits_ecuries")),
             f(q.get("d4_1re")) if q.get("d4_1re") is not None else math.nan, f(q.get("oeil_1re")) if q.get("oeil_1re") is not None else math.nan]
        L = LAST.get(p["nom"])
        if L:
            w = L[1]; j = (dt.date.fromisoformat(c["date"]) - dt.date.fromisoformat(L[0])).days
            x += [w["exc"], w["large"], w["fin"], w["faible"], w["faute"], w["abri"], L[3], j, w["exc"] * (1 if L[2] > 5 else 0)]
        else: x += [math.nan] * 9
        keys.append((c["date"], c["R"], c["C"], p["numPmu"])); rows.append(x)
np.savez(OUT, keys=np.array(keys, dtype=object), X=np.array(rows, np.float32), noms=np.array(NOMS))
X = np.array(rows, np.float32); print("lignes", len(rows), "avec prono Equidia", int((~np.isnan(X[:, 0])).sum()), "avec commentaire précédent", int((~np.isnan(X[:, 18])).sum()))
