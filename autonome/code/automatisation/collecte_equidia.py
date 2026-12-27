# 20/11/2026 : rapatriement Equidia (page publique de chaque course, état serveur intégré) → collecte/equidia/AAAAMMJJ.jsonl
# Infos d'AVANT course, datées (note_created_at ≈ veille 8h) : pronostic Equidia (position, note 1-3, cote journaliste),
# note Equidia /20 et ses composantes (aptitudes, forme, conditions, tandem, chronos, pronos = consensus presse, bruits d'écuries),
# 1re fois déferré / œillères, tendance de cote. + « comm » = commentaire APRÈS course (notule), pour la course suivante. Une ligne = une course. Sans compte. Poli : 1 page à la fois + pause.
# Usage : python3 -I collecte_equidia.py DEBUT FIN [pause_s]   (dates AAAA-MM-JJ ; FIN → DEBUT si DEBUT > FIN : ordre inverse)
# Courses : FR ≥ 8 partants d'après historique/ (jour J : programme PMU). Jour déjà fait (fichier .done) sauté.
import json, sys, os, time, datetime as dt, urllib.request, glob
OUT = os.environ.get("EQ_OUT", "/mnt/project-files/collecte/equidia"); os.makedirs(OUT, exist_ok=True)  # 27/12 : EQ_OUT pour essai
UA = {"User-Agent": "Mozilla/5.0 (collecte personnelle, 1 page/2 s)"}
def get(u):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r: return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (404, 410): return None
            time.sleep(10 * (i + 1))
        except Exception: time.sleep(10 * (i + 1))
    return None
def state(t):
    tag = '<script id="serverApp-state" type="application/json">'; i = t.find(tag)
    if i < 0: return None
    i += len(tag); return json.loads(t[i:t.find("</script>", i)])
def extraire(S):
    P = {}
    for k, v in S.items():
        if k.startswith("v2/note") and isinstance(v, list):
            for p in v:
                n = p.get("interne_note_partant") or {}; o = P.setdefault(str(p.get("num_partant")), {})
                o.update({x: y for x, y in n.items() if not x.startswith("com_") and x != "note_id_nav_partant"})
                o.update(d4_1re=p.get("deferrer_partant_first_time"), oeil_1re=p.get("oeil_partant_first_time"))
        elif k.endswith("/pronostic") and isinstance(v, dict):
            for a in v.get("pronostic_analyses") or []:
                pa = a.get("partant") or {}; o = P.setdefault(str(pa.get("num_partant")), {})
                o.update(position=a.get("position"), note_num=a.get("note_numerique"), cote_j=a.get("cote_journaliste"),
                         cote_evol=pa.get("get_last_cote_off"), avis=pa.get("code_avis_entraineur"))
                if pa.get("deferrer_partant_first_time") is not None: o["d4_1re"] = pa.get("deferrer_partant_first_time")
        elif k.endswith("/notule") and isinstance(v, dict):  # commentaire APRÈS course (sert à la course suivante du cheval)
            for a in v.get("notule_partants") or []:
                pa = a.get("partant") or {}
                if a.get("texte"): P.setdefault(str(pa.get("num_partant")), {})["comm"] = a.get("texte")
    return P
def courses(d):
    m = d.replace("-", "")[:6]; L = []
    for f in glob.glob(f"/mnt/project-files/historique/{m}.jsonl"):
        for l in open(f):
            if f'"date":"{d}"' not in l[:30]: continue
            c = json.loads(l)
            if c.get("pays") == "FRA" and sum(p.get("statut") == "PARTANT" for p in c["p"]) >= 8: L.append((c["R"], c["C"]))
    if not L:  # jour sans historique : programme PMU
        try:
            P = json.loads(get("https://online.turfinfo.api.pmu.fr/rest/client/1/programme/%s?specialisation=INTERNET" % dt.date.fromisoformat(d).strftime("%d%m%Y")))
            for r in P["programme"]["reunions"]:
                if (r.get("pays") or {}).get("code") != "FRA": continue
                for c in r["courses"]:
                    if (c.get("nombreDeclaresPartants") or 0) >= 8: L.append((r["numOfficiel"], c["numOrdre"]))
        except Exception: pass
    return sorted(set(L))
a, b = sys.argv[1], sys.argv[2]; pause = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
d0, d1 = dt.date.fromisoformat(a), dt.date.fromisoformat(b); step = 1 if d1 >= d0 else -1
d = d0
while (d <= d1) if step > 0 else (d >= d1):
    ds = d.isoformat(); fn = f"{OUT}/{ds.replace('-', '')}.jsonl"
    if not os.path.exists(fn + ".done"):
        n = 0
        with open(fn, "w") as fo:
            for R, C in courses(ds):
                t = get(f"https://www.equidia.fr/courses/{ds}/R{R}/C{C}"); time.sleep(pause)
                S = state(t) if t else None
                if not S: continue
                P = extraire(S)
                if P: fo.write(json.dumps({"date": ds, "R": R, "C": C, "p": P}, ensure_ascii=False, separators=(",", ":")) + "\n"); n += 1
        if n: open(fn + ".done", "w").write(str(n))  # 27/12 : jour vide = pas de .done, pour pouvoir réessayer
        print(ds, n, flush=True)
    d += dt.timedelta(days=step)
