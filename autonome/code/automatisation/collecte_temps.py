#!/usr/bin/env python3
"""Collecte des temps détaillés (créé le 17/11/2026, validé par Salut).

Usage : python3 collecte_temps.py [AAAA-MM-JJ]   (défaut : aujourd'hui, heure de Paris)
Sortie : /mnt/project-files/collecte/temps/AAAAMMJJ.json

- Trot Vincennes / Enghien : bloc « trackings » de la page LeTrot
  (réduction km par tronçon de 500 m, 1 000 et 500 derniers mètres).
- [ARRÊTÉ le 28/12/2026, CGU] Galop (plat, haies, steeple) : PDF « Statistiques Tracking » France Galop
  https://www7.france-galop.com/Casaques/Tracking//AAAAMMJJ<code PMU hippo><NN>_last_times_fr.pdf
  (temps à chaque tronçon de 200 m, vitesse max, 600 derniers m).
- Terrain : pénétromètre PMU (valeur, intitulé, heure de mesure) + météo réunion.
Lecture seule des sites ; 1 requête toutes les ~2 s. Relançable : ne refait pas ce qui est déjà là.
"""
import sys, os, json, re, time, html, subprocess, tempfile, datetime, urllib.request, urllib.error

OUT = "/mnt/project-files/collecte/temps"
PMU = "https://online.turfinfo.api.pmu.fr/rest/client/1/programme/"
LETROT = {"VINCENNES": 7500, "ENGHIEN": 7502}
UA = {"User-Agent": "Mozilla/5.0"}
PAUSE = 2.0
GALOP = ("PLAT", "HAIE", "STEEPLECHASE", "CROSS")


def get(url, binary=False, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                b = r.read()
            time.sleep(PAUSE)
            if not binary:
                b = b.decode("utf-8", "replace")
                if "Acces refuse" in b[:400]:
                    raise urllib.error.URLError("accès refusé (pare-feu)")
            return b
        except urllib.error.HTTPError as e:
            time.sleep(PAUSE)
            if e.code == 404:
                return None
            if i == tries - 1:
                raise
        except Exception:
            time.sleep(PAUSE * (3 + 3 * i))
            if i == tries - 1:
                raise


def red_ms(s):
    """'1970-01-01 00:01:14.2' -> 74200 ms."""
    if not s:
        return None
    m = re.search(r"(\d+):(\d+):(\d+)(?:\.(\d+))?$", s)
    if not m:
        return None
    h, mi, se, fr = m.groups()
    return ((int(h) * 60 + int(mi)) * 60 + int(se)) * 1000 + int((fr or "0").ljust(3, "0")[:3])


def letrot(date, code, num):
    url = "https://www.letrot.com/courses/%s/%s/%s" % (date, code, num)
    t = get(url)
    if not t:
        return {"url": url, "statut": "404"}
    t = html.unescape(t)
    i = t.find('"trackings":{')
    if i < 0:
        return {"url": url, "statut": "pas de tracking"}
    j = t.index("{", i)
    depth, k = 0, j
    while k < len(t):
        ch = t[k]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                break
        k += 1
    raw = t[j:k + 1].replace('\\"', '"').replace("\\/", "/")
    try:
        tr = json.loads(raw)
    except Exception as e:
        return {"url": url, "statut": "erreur lecture : %s" % e}
    chevaux = []
    for h in tr.values():
        row = {"num": h.get("leavingNumber"), "nom": h.get("horseName"), "rang": h.get("rank"),
               "distance": h.get("distance"), "ecart_1er_m": h.get("distanceRapportPremier"),
               "ferrure": h.get("ferrure")}
        for key, val in h.items():
            if key.startswith("reduction"):
                row["rk_" + key[len("reduction"):]] = red_ms(val)
            elif key.startswith("classement"):
                row["cl_" + key[len("classement"):]] = val
        chevaux.append(row)
    chevaux.sort(key=lambda r: (r["num"] or 0))
    return {"url": url, "statut": "ok", "chevaux": chevaux}


def mmss(s):
    m = re.match(r"(\d+):(\d+)\.(\d+)$", s)
    return (int(m.group(1)) * 60 + int(m.group(2))) * 1000 + int(m.group(3).ljust(3, "0")[:3]) if m else None


def fg_pdf(ymd, hip, num):
    url = "https://www7.france-galop.com/Casaques/Tracking//%s%s%02d_last_times_fr.pdf" % (ymd, hip, num)
    b = get(url, binary=True)
    if not b or not b.startswith(b"%PDF"):
        return {"url": url, "statut": "absent"}
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(b)
        f.flush()
        txt = subprocess.run(["pdftotext", "-layout", f.name, "-"], capture_output=True, text=True).stdout
    page1 = txt.split("Statistiques Tracking")[1] if txt.count("Statistiques Tracking") > 1 else txt
    res = {"url": url, "statut": "ok", "texte": page1.strip()[:20000], "chevaux": []}
    m = re.search(r"Tronçons de 200m\s+(.*)", page1)
    res["troncons"] = re.findall(r"\S+\s-\s\S+", m.group(1)) if m else None
    m = re.search(r"Redk du 1er:\s*(\S+)", page1)
    res["redk_1er"] = m.group(1) if m else None
    lines = page1.splitlines()
    for a, line in enumerate(lines):
        m = re.match(r"^\s*(\d+)\s+(.+?)\s{2,}(\d+)\s+([\d,]+)\s+(\d\d:\d\d\.\d\d)\s+(.*)$", line)
        if not m:
            continue
        num_, nom, rang, vmax, best200, rest = m.groups()
        toks = rest.split()
        passages, rest_toks = [], []
        idx = 0
        while idx + 1 < len(toks) and re.match(r"\d\d:\d\d\.\d\d$", toks[idx]) and re.match(r"\d+$", toks[idx + 1]):
            passages.append([mmss(toks[idx]), int(toks[idx + 1])])
            idx += 2
        rest_toks = toks[idx:]
        row = {"num": int(num_), "nom": nom.strip(), "rang": int(rang), "vmax": float(vmax.replace(",", ".")),
               "best200_ms": mmss(best200), "passages": passages}
        for tk in rest_toks:
            if re.match(r"\d+'\d+\"\d+$", tk):
                mi, se, ce = re.match(r"(\d+)'(\d+)\"(\d+)", tk).groups()
                row["temps_ms"] = (int(mi) * 60 + int(se)) * 1000 + int(ce.ljust(3, "0")[:3])
            elif re.match(r"\d\d:\d\d\.\d\d$", tk):
                row["der600_ms"] = mmss(tk)
            elif re.match(r"-?\d+,\d+$", tk):
                row["parcouru_vs_1er_m"] = float(tk.replace(",", "."))
        if a + 1 < len(lines):
            m2 = re.match(r"^\s*\((\d+)\)\s+(.+?)\s{2,}(T\d+)\s+(T\d+)\s+(.*)$", lines[a + 1])
            if m2:
                row["corde"] = int(m2.group(1))
                row["jockey"] = m2.group(2).strip()
                row["troncon_vmax"], row["troncon_best"] = m2.group(3), m2.group(4)
                row["durees_ms"] = [mmss(x) for x in m2.group(5).split() if re.match(r"\d\d:\d\d\.\d\d$", x)]
        res["chevaux"].append(row)
    return res


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        D = datetime.date.fromisoformat(args[0])
    else:
        D = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).date()
    ymd = D.strftime("%Y%m%d")
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, ymd + ".json")
    J = {"date": D.isoformat(), "courses": {}}
    if os.path.exists(path):
        try:
            J = json.load(open(path))
        except Exception:
            pass
    if J.get("complet") and "--force" not in sys.argv:
        print("%s : déjà complet" % ymd)
        return
    prog = json.loads(get(PMU + D.strftime("%d%m%Y")))
    n = {"trot": 0, "galop": 0, "terrain": 0, "erreurs": 0}
    for r in prog["programme"]["reunions"]:
        if (r.get("pays") or {}).get("code") != "FRA":
            continue
        hip = r.get("hippodrome") or {}
        R = r.get("numOfficiel")
        for c in r.get("courses") or []:
            code = "R%sC%s_%s" % (R, c["numOrdre"], ymd)
            C = J["courses"].setdefault(code, {"code": code})
            C.update({"hip": hip.get("libelleCourt"), "hip_code": hip.get("code"), "disc": c.get("discipline"),
                      "dist": c.get("distance"), "penetrometre": c.get("penetrometre"),
                      "meteo": r.get("meteo"), "duree_ms": c.get("dureeCourse"),
                      "arrivee": c.get("ordreArrivee")})
            if c.get("penetrometre"):
                n["terrain"] += 1
            if not c.get("ordreArrivee"):
                continue  # pas encore courue
            try:
                lt = LETROT.get((hip.get("libelleCourt") or "").upper())
                if lt and c.get("discipline") in ("ATTELE", "MONTE"):
                    if (C.get("letrot") or {}).get("statut") != "ok":
                        C["letrot"] = letrot(D.isoformat(), lt, c["numOrdre"])
                    n["trot"] += C["letrot"]["statut"] == "ok"
                elif False and c.get("discipline") in GALOP and hip.get("code"):  # 28/12/2026 (choix de Toro) : plus de lecture France Galop (CGU). Retour : collecte_temps.py.avant_2812
                    if (C.get("fg") or {}).get("statut") != "ok":
                        C["fg"] = fg_pdf(ymd, hip["code"], c["numOrdre"])
                    n["galop"] += C["fg"]["statut"] == "ok"
            except Exception as e:
                C["erreur"] = str(e)
                n["erreurs"] += 1
    aujourdhui = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).date()
    J["complet"] = (aujourdhui - D).days >= 3 and n["erreurs"] == 0
    J["maj"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    tmp = path + ".tmp"
    json.dump(J, open(tmp, "w"), ensure_ascii=False)
    os.replace(tmp, path)
    print("%s : trot tracké %d, galop tracké %d, courses avec terrain %d, erreurs %d" % (ymd, n["trot"], n["galop"], n["terrain"], n["erreurs"]))


if __name__ == "__main__":
    main()
