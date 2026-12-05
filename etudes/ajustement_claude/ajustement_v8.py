"""Test à blanc figé « Ajustement Claude (v8) ». Règles : test_fige_ajustement_v8.md (ne jamais les modifier).

    python3 -I ajustement_v8.py dossier [--fenetre 75] [--date AAAAMMJJ]
    python3 -I ajustement_v8.py geler proposition.json
    python3 -I ajustement_v8.py bilan
    python3 -I ajustement_v8.py test
"""
import argparse, json, math, sys, urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

PF = Path("/mnt/project-files")
V8 = PF / "etudes/ia_v7/direct"
CLOUD = PF / "collecte/cloud"
EQ = PF / "collecte/equidia"
GELS = PF / "etudes/ajustement_claude/gels"
PARIS = ZoneInfo("Europe/Paris")
MAX_SAUT, DELAI_MIN, CIBLE = 2, 5, 300
API = "https://online.turfinfo.api.pmu.fr/rest/client/1/programme/"


def now_ms():
    return datetime.now(timezone.utc).timestamp() * 1000


def jour():
    return datetime.now(PARIS).strftime("%Y%m%d")


def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=25))


def ordre_v8(d8):
    """Classement v8 du matin : {course: [num, ...]} du meilleur au moins bon."""
    P = json.loads((V8 / f"pronos_v8_{d8}.json").read_text())
    return {c: [int(n) for n, _ in sorted(v.items(), key=lambda kv: -kv[1][1])] for c, v in P.items()}


def quintes(d8):
    try:
        I = json.loads((V8 / f"ia_v7_{d8}.json").read_text())
        return {c for c, p in I.get("paris", {}).items() if "Quinté+" in p}
    except FileNotFoundError:
        return set()


def programme(d8):
    ds = d8[6:] + d8[4:6] + d8[:4]
    p = api(API + ds)
    out = {}
    for r in p["programme"]["reunions"]:
        for c in r["courses"]:
            out[f"R{r['numOfficiel']}C{c['numOrdre']}"] = c
    return out


def geles(d8):
    f = GELS / f"{d8}.json"
    return json.loads(f.read_text()) if f.exists() else {}


def cloud_matin(d8):
    """Cote de référence au 1er relevé cloud du jour + dernière course (perfs)."""
    f = CLOUD / f"{d8}.json"
    if not f.exists():
        return {}, {}
    d = json.loads(f.read_text())
    cm, perf = {}, {}
    for code, c in d["courses"].items():
        cid = code.split("_")[0]
        if c.get("cotes"):
            x = c["cotes"][0]
            cm[cid] = {int(k): v for k, v in (x.get("ref") or x.get("c") or {}).items()}
        for p in c.get("perfs") or []:
            cs = p.get("courses") or []
            if cs:
                l = cs[0]; lui = l.get("lui") or {}
                P = lui.get("place") or {}
                pl = P.get("place") or ("Dq" if str(P.get("statusArrivee", "")).startswith("DISQ") else P.get("statusArrivee") or P.get("rawValue"))
                perf[(cid, int(p["numPmu"]))] = f"{pl}/{l.get('nbParticipants')} {l.get('hippodrome', '')[:12]} {l.get('distance')}m"
    return cm, perf


def equidia(d8):
    out = {}
    f = EQ / f"{d8}.jsonl"
    if f.exists():
        for l in f.open():
            x = json.loads(l)
            out[f"R{x['R']}C{x['C']}"] = x.get("p", {})
    return out


def a_analyser(V, prog, deja, fenetre, t):
    res = []
    for cid in V:
        c = prog.get(cid)
        if not c or cid in deja or c.get("ordreArrivee"):
            continue
        h = int(c["heureDepart"])
        if t + DELAI_MIN * 60e3 < h <= t + fenetre * 60e3:
            res.append(cid)
    return sorted(res, key=lambda k: int(prog[k]["heureDepart"]))


def dossier(a):
    d8 = a.date or jour()
    try:
        V = ordre_v8(d8)
    except FileNotFoundError:
        print("PAS_DE_V8_DU_JOUR"); return
    prog = programme(d8)
    cs = a_analyser(V, prog, geles(d8), a.fenetre, now_ms())
    if not cs:
        print("RIEN_A_ANALYSER"); return
    Q = quintes(d8); cm, perf = cloud_matin(d8); E = equidia(d8); ds = d8[6:] + d8[4:6] + d8[:4]
    for cid in cs:
        c = prog[cid]; r, n = cid[1:].split("C")
        h = datetime.fromtimestamp(int(c["heureDepart"]) / 1000, PARIS).strftime("%Hh%M")
        try:
            parts = {p["numPmu"]: p for p in api(f"{API}{ds}/R{r}/C{n}/participants?specialisation=INTERNET")["participants"]}
        except Exception as ex:
            print(f"\n### {cid} : partants indisponibles ({ex})"); continue
        ordre = [x for x in V[cid] if (parts.get(x) or {}).get("statut", "PARTANT") == "PARTANT"]
        print(f"\n### {cid} · {h} · {c.get('libelleCourt', '')} · {c.get('discipline')} {c.get('distance')} m · {len(ordre)} partants"
              f"{' · QUINTÉ' if cid in Q else ''}")
        print("rang v8 | n° | cheval | cote matin→maintenant | avis entraîneur | Equidia rang/note | dernière course | musique | divers")
        e = E.get(cid, {})
        for i, num in enumerate(ordre, 1):
            p = parts.get(num, {}); m = cm.get(cid, {}).get(num)
            now = (p.get("dernierRapportDirect") or {}).get("rapport")
            cote = f"{m}→{now}" if m and now and m != now else f"{now or m or '-'}"
            av = {"POSITIF": "POSITIF", "NEGATIF": "NEGATIF"}.get(p.get("avisEntraineur"), "-")
            x = e.get(str(num), {})
            eqs = f"{x.get('position', '-')}/{x.get('note_equidia', '-')}" if x else "-"
            div = []
            if p.get("driverChange"): div.append("changement jockey/driver")
            if (p.get("oeilleres") or "SANS").startswith("AVEC"): div.append("oeillères")
            if p.get("deferre"): div.append(p["deferre"].replace("DEFERRE_", "D").lower())
            print(f"{i} | {num} | {p.get('nom', '?')} | {cote} | {av} | {eqs} | {perf.get((cid, num), '-')} | "
                  f"{(p.get('musique') or '-')[:14]} | {', '.join(div) or '-'}")
    print(f"\nA_ANALYSER {' '.join(cs)}")


def verifier(v8, p, heure, t):
    ordre = [int(x) for x in p.get("ordre", [])]
    if sorted(ordre) != sorted(v8): return "l'ordre doit contenir exactement les partants du classement v8"
    if heure - t < DELAI_MIN * 60e3: return "trop tard, départ dans moins de 5 min ou déjà parti"
    raisons = {int(k): v for k, v in (p.get("raisons") or {}).items()}
    for i, n in enumerate(ordre):
        saut = v8.index(n) - i
        if abs(saut) > MAX_SAUT: return f"le n°{n} bouge de {abs(saut)} rangs (maximum {MAX_SAUT})"
        if (saut > 0 or saut <= -2) and not str(raisons.get(n, "")).strip(): return f"le n°{n} bouge sans raison écrite"
    return None


def geler(a):
    d8 = jour(); V = ordre_v8(d8); prog = programme(d8); Q = quintes(d8)
    prop = json.loads(Path(a.fichier).read_text()); t = now_ms(); deja = geles(d8); ok = 0
    ds = d8[6:] + d8[4:6] + d8[:4]
    for cid, p in prop.items():
        if cid in deja: print(f"{cid} : déjà gelé, ignoré"); continue
        if cid not in V or cid not in prog: print(f"{cid} : course inconnue"); continue
        r, n = cid[1:].split("C")
        try:
            st = {x["numPmu"]: x.get("statut") for x in api(f"{API}{ds}/R{r}/C{n}/participants?specialisation=INTERNET")["participants"]}
        except Exception:
            st = {}
        v8 = [x for x in V[cid] if st.get(x, "PARTANT") == "PARTANT"]
        err = verifier(v8, p, int(prog[cid]["heureDepart"]), t)
        if err: print(f"{cid} : REFUSÉ, {err}"); continue
        deja[cid] = {"gel": datetime.now(PARIS).strftime("%Y-%m-%dT%H:%M"), "quinte": cid in Q, "v8": v8,
                     "ordre": [int(x) for x in p["ordre"]],
                     "raisons": {str(k): v for k, v in (p.get("raisons") or {}).items() if str(v).strip()},
                     "avis": str(p.get("avis", "")).strip(), "statut": "en test"}
        ok += 1
    GELS.mkdir(parents=True, exist_ok=True)
    (GELS / f"{d8}.json").write_text(json.dumps(deja, ensure_ascii=False, indent=1))
    print(f"GEL_OK {ok} course(s)")


def score(ordre, arr, k):
    return len(set(ordre[:k]) & set(arr[:k])) + (ordre[0] == arr[0])


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def bilan(a):
    diffs, base = [], []
    for f in sorted(GELS.glob("*.json")):
        g = json.loads(f.read_text())
        if not g: continue
        try:
            prog = programme(f.stem)
        except Exception as ex:
            print(f"{f.stem} : arrivées indisponibles ({ex})"); continue
        for cid, x in g.items():
            arr = [y[0] for y in (prog.get(cid) or {}).get("ordreArrivee") or []]
            if arr and x["ordre"] != x["v8"]:
                k = 5 if x["quinte"] else 3
                s8 = score(x["v8"], arr, k)
                diffs.append(score(x["ordre"], arr, k) - s8); base.append(s8)
    n = len(diffs)
    nmod = sum(1 for f in GELS.glob("*.json") for x in json.loads(f.read_text()).values() if x["ordre"] != x["v8"])
    ngel = sum(len(json.loads(f.read_text())) for f in GELS.glob("*.json"))
    if n < 2:
        print(f"BILAN {n}/{CIBLE} courses modifiées arrivées ({ngel} gelées, {nmod} modifiées) · trop peu pour conclure · en cours"); return
    moy = sum(diffs) / n; sd = math.sqrt(sum((d - moy) ** 2 for d in diffs) / (n - 1)) or 1e-9
    z = moy / (sd / math.sqrt(n))
    delta = 0.10 * (sum(base) / n); reste = max(CIBLE - n, 0)
    chance = phi((sum(diffs) + reste * delta - 2 * sd * math.sqrt(CIBLE)) / (sd * math.sqrt(reste))) if reste else float(z >= 2)
    if n >= CIBLE: etat = "VERDICT GAGNÉ" if (moy > 0 and z >= 2) else "VERDICT non prouvé"
    elif n >= 100 and z <= -2: etat = "ARRÊT ANTICIPÉ (ÉCHEC)"
    elif n >= 50 and chance < 0.05: etat = "CLOS ÉCHEC (règle 04/12)"
    else: etat = "en cours"
    print(f"BILAN {n}/{CIBLE} courses modifiées · Claude {moy:+.3f} point/course vs v8 · "
          f"mieux {sum(d > 0 for d in diffs)} / pire {sum(d < 0 for d in diffs)} / égal {sum(d == 0 for d in diffs)} · "
          f"z {z:+.2f} · chance de verdict {chance * 100:.0f} % · {etat}")


def _test():
    t = now_ms(); h = t + 3600e3; v = [5, 3, 8, 1]
    assert verifier(v, {"ordre": [5, 3, 8, 1]}, h, t) is None
    assert verifier(v, {"ordre": [3, 5, 8, 1], "raisons": {"3": "cote en baisse"}}, h, t) is None
    assert "sans raison" in verifier(v, {"ordre": [3, 5, 8, 1]}, h, t)
    assert "rangs" in verifier(v, {"ordre": [1, 5, 3, 8], "raisons": {"1": "x", "5": "x", "3": "x", "8": "x"}}, h, t)
    assert "exactement" in verifier(v, {"ordre": [5, 3, 8]}, h, t)
    assert "trop tard" in verifier(v, {"ordre": v}, t + 60e3, t)
    assert score([5, 3, 8], [5, 8, 2], 3) == 3 and score([3, 5, 8], [5, 8, 2], 3) == 2
    print("AUTO_TEST_OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("dossier"); s.add_argument("--fenetre", type=int, default=75); s.add_argument("--date"); s.set_defaults(f=dossier)
    s = sp.add_parser("geler"); s.add_argument("fichier"); s.set_defaults(f=geler)
    s = sp.add_parser("bilan"); s.set_defaults(f=bilan)
    s = sp.add_parser("test"); s.set_defaults(f=lambda a: _test())
    a = ap.parse_args(); a.f(a)
