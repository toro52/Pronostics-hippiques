# 08/11/2026 : télécharge l'historique PMU (programme + participants) jour par jour → /mnt/project-files/historique/AAAAMM.jsonl
# Une ligne = une course : infos course + participants allégés (cote finale, arrivée, réduction km, temps…). Reprend où il s'est arrêté.
# Usage : python3 historique_pmu.py AAAA-MM-JJ AAAA-MM-JJ
import json, sys, os, datetime, urllib.request, time, concurrent.futures as cf
API = "https://online.turfinfo.api.pmu.fr/rest/client/1/programme/"; Q = "?specialisation=INTERNET"
DIR = "/mnt/project-files/historique"
DROP = {"urlCasaque", "eleveur", "proprietaire", "nomMere", "nomPere", "robe", "race", "engagement", "jumentPleine", "poidsConditionMonteChange", "nomPereMere"}
def get(u, n=4):
    for i in range(n):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (204, 404): return None
            time.sleep(2 * (i + 1))
        except Exception:
            time.sleep(2 * (i + 1))
    return None
def jour(d):
    d8 = d.strftime("%d%m%Y"); P = get(API + d8 + Q)
    if not P: return []
    out = []
    for r in (P.get("programme") or {}).get("reunions") or []:
        R = r.get("numOfficiel")
        for c in r.get("courses") or []:
            C = c.get("numOrdre"); pa = get(f"{API}{d8}/R{R}/C{C}/participants{Q}")
            if not pa: continue
            parts = []
            for p in pa.get("participants") or []:
                q = {k: v for k, v in p.items() if k not in DROP}
                for k in ("dernierRapportDirect", "dernierRapportReference"):
                    if isinstance(q.get(k), dict): q[k] = q[k].get("rapport")
                if isinstance(q.get("gainsParticipant"), dict): q["gainsParticipant"] = q["gainsParticipant"].get("gainsCarriere")
                parts.append(q)
            out.append({"date": d.isoformat(), "R": R, "C": C, "pays": (r.get("pays") or {}).get("code"),
                        "hip": (r.get("hippodrome") or {}).get("libelleCourt"), "disc": c.get("discipline"), "spec": c.get("specialite"),
                        "dist": c.get("distance"), "prix": c.get("montantPrix"), "cat": c.get("categorieParticularite"),
                        "cond": c.get("conditionSexe"), "terrain": (c.get("penetrometre") or {}).get("intitule"), "corde": c.get("corde"),
                        "depart": c.get("heureDepart"), "nb": c.get("nombreDeclaresPartants"), "arr": c.get("ordreArrivee"),
                        "paris": [x.get("typePari") for x in c.get("paris") or []], "duree": c.get("dureeCourse"), "p": parts})
    return out
a, b = [datetime.date.fromisoformat(x) for x in sys.argv[1:3]]
done = set()
for f in os.listdir(DIR):
    if f.endswith(".done"): done |= set(open(os.path.join(DIR, f)).read().split())
days = [a + datetime.timedelta(i) for i in range((b - a).days + 1) if (a + datetime.timedelta(i)).isoformat() not in done]
with cf.ThreadPoolExecutor(6) as ex:
    for d, res in zip(days, ex.map(jour, days)):
        m = d.strftime("%Y%m")
        with open(f"{DIR}/{m}.jsonl", "a") as fo:
            for x in res: fo.write(json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n")
        with open(f"{DIR}/{m}.done", "a") as fo: fo.write(d.isoformat() + "\n")
        print(d, len(res), flush=True)
