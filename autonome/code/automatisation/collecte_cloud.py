# Collecte PMU depuis le cloud (02/11/2026) : même travail que collecte_pmu.js en mode automatique (Raccourcis),
# lancé par une tâche programmée toutes les 20 min. Archive : /mnt/project-files/collecte/cloud/AAAAMMJJ.json
# (dossier séparé : les fichiers envoyés depuis l'iPhone n'écrasent rien). Même format que la Collecte iPhone.
# Usage : python3 collecte_cloud.py [JJMMAAAA]   (défaut : aujourd'hui, heure de Paris)
import json, math, os, sys, time, datetime, urllib.request, zoneinfo

API = "https://online.turfinfo.api.pmu.fr/rest/client/1/programme/"
API_P = "https://online.turfinfo.api.pmu.fr/rest/client/61/programme/"
Q = "?specialisation=INTERNET"
DIR = "/mnt/project-files/collecte/cloud"
PARIS = zoneinfo.ZoneInfo("Europe/Paris")

def get(u):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

# 07/11 : rapports « complets » seulement si le simple placé est publié (sinon EB5 seul = rapports provisoires)
def has_sp(C): return any(x.get("typePari") == "E_SIMPLE_PLACE" for x in (C.get("rapports") or []))
def arr0(c): return len([x for g in (c.get("ordreArrivee") or []) for x in (g if isinstance(g, list) else [g])]) > 0
def flat(c): return [x for g in (c.get("ordreArrivee") or []) for x in (g if isinstance(g, list) else [g])]
def hm(ms): return datetime.datetime.fromtimestamp(ms / 1000, PARIS).strftime("%H:%M")
def ymd(s): return s[4:8] + s[2:4] + s[0:2]
def nowms(): return int(time.time() * 1000)

# performances détaillées allégées (identique à trimPerfs du script iPhone)
def trim_perfs(pf):
    out = []
    for h in pf.get("participants") or []:
        cs = []
        for cc in h.get("coursesCourues") or []:
            ps = cc.get("participants") or []
            o = {k: v for k, v in cc.items() if k != "participants"}
            o["lui"] = next((p for p in ps if p.get("itsHim")), None)
            o["premier"] = next((p for p in ps if (p.get("place") or {}).get("place") == 1), None)
            pl = ((o["lui"] or {}).get("place") or {}).get("place")
            if isinstance(pl, int) and pl > 2:
                o["devant"] = [{"place": p["place"]["place"], "ecart": p.get("distanceAvecPrecedent")} for p in ps
                               if (p.get("place") or {}).get("place") and 1 < p["place"]["place"] < pl]
            cs.append(o)
        out.append({"numPmu": h.get("numPmu"), "nomCheval": h.get("nomCheval"), "courses": cs})
    return out

# ---- Placé valeur v2 : traduction exacte de pvCal / pvMises / pvRapport / pvValeurs (collecte_pmu.js, 31/10) ----
PV_L2, PV_L3, PV_SEUIL, PV_FENETRE = 0.8, 0.64, 1.10, 15
PV_CX = [0.05, 0.15, 0.275, 0.425, 0.6, 0.85]; PV_CY = [0.831, 1.036, 1.054, 0.998, 0.984, 0.926]
def pv_cal(q):
    if q <= PV_CX[0]: return PV_CY[0]
    for i in range(1, len(PV_CX)):
        if q <= PV_CX[i]:
            t = (q - PV_CX[i - 1]) / (PV_CX[i] - PV_CX[i - 1]); return PV_CY[i - 1] + t * (PV_CY[i] - PV_CY[i - 1])
    return PV_CY[-1]
def pv_mises(m, k):
    T, ids = m["totSP"], list(m["spMin"].keys())
    S0 = {i: m["sp"][i] for i in (m.get("sp") or {}) if i in m["spMin"]}
    rs = []
    for i in S0:
        o = sorted((S0[j] for j in S0 if j != i), reverse=True)
        if len(o) >= k - 1:
            rs.append(((m["spMin"][i] - 1) * k * S0[i] + S0[i] + sum(o[:k - 1])) / T)
    rs.sort()
    if len(rs) >= 3: r = rs[(len(rs) - 1) // 2] if len(rs) % 2 else (rs[len(rs) // 2 - 1] + rs[len(rs) // 2]) / 2
    else: r = 0.89
    r = min(0.95, max(0.80, r)); N = r * T
    S = {i: T / len(ids) for i in ids}
    for _ in range(60):
        nw, tot = {}, 0
        for i in ids:
            o = sorted((S[j] for j in ids if j != i), reverse=True)
            big = sum(o[:k - 1]); small = sum(o[len(o) - (k - 1):])
            e1 = (N - big) / (k * (m["spMin"][i] - 1) + 1); e2 = (N - small) / (k * (m["spMax"][i] - 1) + 1)
            nw[i] = max(1, (e1 + e2) / 2); tot += nw[i]
        for i in ids: S[i] = nw[i] * T / tot
    return S, N
def pv_rapport(i, st, S, N, k):
    v = 1 + (N - sum(S[j] for j in st)) / (k * S[i])
    v = math.floor(v * 10 + 1e-9) / 10
    return max(1.1, v)
def pv_valeurs(cotes, m):
    allk = list((m.get("spMin") or {}).keys())
    nums = [n for n in allk if isinstance(cotes.get(n), (int, float)) and cotes[n] > 1]
    if len(nums) < 4 or len(nums) < len(allk) or not m.get("totSP"): return None
    k = 3 if len(nums) >= 8 else 2
    s = sum(1 / cotes[n] for n in nums); p = {n: (1 / cotes[n]) / s for n in nums}
    w2 = {n: p[n] ** PV_L2 for n in nums}; w3 = {n: p[n] ** PV_L3 for n in nums}; S2 = sum(w2.values()); S3 = sum(w3.values())
    S, N = pv_mises(m, k); pp = {n: 0.0 for n in nums}; ev = {n: 0.0 for n in nums}
    def add(st, q):
        for x in st: pp[x] += q; ev[x] += q * pv_rapport(x, st, S, N, k)
    for i in nums:
        for j in nums:
            if j == i: continue
            pij = p[i] * w2[j] / (S2 - w2[i])
            if k == 2: add([i, j], pij); continue
            for l in nums:
                if l in (i, j): continue
                add([i, j, l], pij * w3[l] / (S3 - w3[i] - w3[j]))
    return {n: {"v": ev[n] * pv_cal(pp[n]), "pp": pp[n] * pv_cal(pp[n]), "rap": ev[n] / pp[n]} for n in nums}

def main():
    D = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now(PARIS).strftime("%d%m%Y")
    os.makedirs(DIR, exist_ok=True)
    path = os.path.join(DIR, ymd(D) + ".json")
    J = {"date": ymd(D), "source": "PMU internet (cloud)", "passages": [], "courses": {}}
    if os.path.exists(path):
        try: J = json.load(open(path))
        except Exception: pass
    now = datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z")
    st = {"t": now, "auto": True, "cloud": True, "partants": 0, "perfs": 0, "photos": 0, "arrivees": 0, "erreurs": []}
    try: prog = get(API + D + Q)
    except Exception as e: prog = None; st["erreurs"].append("programme : " + str(e))
    reunions = ((prog.get("programme") or prog).get("reunions") or []) if prog else []
    todo = [(r, c) for r in reunions if not ((r.get("pays") or {}).get("code") and (r.get("pays") or {}).get("code") != "FRA") for c in r.get("courses") or []]
    prio = lambda x: (x[1].get("heureDepart") or 0) if (not arr0(x[1]) and (x[1].get("heureDepart") or 0) > nowms()) else 9e15
    todo.sort(key=prio)
    for r, c in todo:
        R = r.get("numOfficiel") or r.get("numReunion")
        code = "R%sC%s_%s" % (R, c["numOrdre"], ymd(D))
        C0 = J["courses"].get(code)
        # comme le mode automatique iPhone : on saute les courses réglées et celles qui partent dans plus de 45 min (déjà vues)
        if C0 and (has_sp(C0) or (not arr0(c) and (c.get("heureDepart") or 0) - nowms() > 45 * 60000)): continue
        base = API_P + D + "/R%s/C%s" % (R, c["numOrdre"])
        C = J["courses"].setdefault(code, {"code": code, "cotes": []})
        C["course"] = dict(c, hippodrome=r.get("hippodrome"), reunion=R, meteo=r.get("meteo"))
        try:
            P = get(base + "/participants" + Q).get("participants") or []
            if not C.get("partants"): C["partants"] = P; st["partants"] += 1
            photo = {"t": now, "c": {}, "ref": {}}
            for p in P:
                n = str(p["numPmu"])
                if (p.get("dernierRapportDirect") or {}).get("rapport"): photo["c"][n] = p["dernierRapportDirect"]["rapport"]
                if (p.get("dernierRapportReference") or {}).get("rapport"): photo["ref"][n] = p["dernierRapportReference"]["rapport"]
                if "NON_PARTANT" in str(p.get("statut") or "").upper(): photo["c"][n] = "NP"
            if photo["c"]: C["cotes"].append(photo); st["photos"] += 1
        except Exception as e: st["erreurs"].append(code + " partants : " + str(e))
        dep = c.get("heureDepart") or 0
        if not arr0(c) and dep > nowms():
            try:
                cb = get(API + D + "/R%s/C%s/combinaisons" % (R, c["numOrdre"]) + Q)
                m = {"t": now, "avant": round((dep - nowms()) / 60000), "sg": {}, "sp": {}, "totSG": None, "totSP": None, "spMin": {}, "spMax": {}}
                for x in cb.get("combinaisons") or []:
                    if x.get("pariType") == "E_TRIO" and m["avant"] <= 30:   # 20/11 : masses Trio (l'API ne donne que les 12 combinaisons les plus jouées + total)
                        m["totTrio"] = x.get("totalEnjeu"); m["trio"] = {"-".join(str(v) for v in sorted(y["combinaison"])): y.get("totalEnjeu") for y in x.get("listeCombinaisons") or []}
                        continue
                    kk = "sg" if x.get("pariType") == "E_SIMPLE_GAGNANT" else ("sp" if x.get("pariType") == "E_SIMPLE_PLACE" else None)
                    if not kk: continue
                    for y in x.get("listeCombinaisons") or []: m[kk][str(y["combinaison"][0])] = y.get("totalEnjeu")
                    m["totSG" if kk == "sg" else "totSP"] = x.get("totalEnjeu")
                try:
                    rp = get(API + D + "/R%s/C%s/rapports/E_SIMPLE_PLACE" % (R, c["numOrdre"]) + Q)
                    for y in rp.get("rapportsParticipant") or []:
                        if y.get("minRapportProbable") is not None:
                            m["spMin"][str(y["numPmu"])] = y["minRapportProbable"]; m["spMax"][str(y["numPmu"])] = y["maxRapportProbable"]
                except Exception: pass
                if m["totSP"]:
                    if m["avant"] <= PV_FENETRE and C["cotes"]:
                        V = pv_valeurs(C["cotes"][-1]["c"], m)
                        if V:
                            m["pv"] = {n: round(100 * V[n]["v"]) / 100 for n in V}
                            m["hd"] = hm(dep); m["hc"] = datetime.datetime.now(PARIS).strftime("%H:%M")
                    C.setdefault("masses", []).append(m); st["masses"] = st.get("masses", 0) + 1
            except Exception as e: st["erreurs"].append(code + " masses : " + str(e))
        if not C.get("perfs"):
            try: C["perfs"] = trim_perfs(get(base + "/performances-detaillees/pretty" + Q)); st["perfs"] += 1
            except Exception as e: st["erreurs"].append(code + " perfs : " + str(e))
        arr = flat(c)
        if arr and not has_sp(C):
            try:
                C["arrivee"] = arr
                C["rapports"] = get(API + D + "/R%s/C%s/rapports-definitifs" % (R, c["numOrdre"]) + Q); st["arrivees"] += 1
            except Exception as e: st["erreurs"].append(code + " rapports : " + str(e))
    J["passages"].append(st)
    # lignes « PV » (identiques au script iPhone)
    lignes = []
    for code in sorted(J["courses"]):
        C = J["courses"][code]; M = [x for x in C.get("masses") or [] if x.get("pv") and 0 <= x["avant"] <= PV_FENETRE]
        if not M: continue
        m = M[-1]; ok = sorted([n for n in m["pv"] if m["pv"][n] >= PV_SEUIL], key=lambda n: -m["pv"][n])
        l = "PV %s / d %s / c %s / m2 / jeu %s" % (code, m["hd"], m["hc"], " ".join("%s:%s" % (n, m["pv"][n]) for n in ok) if ok else "-")
        sp = next((x for x in C.get("rapports") or [] if x.get("typePari") == "E_SIMPLE_PLACE"), None)
        if C.get("arrivee") and sp and sp.get("rapports"):
            pay = {str(int(y["combinaison"])): y["dividendePourUnEuro"] / 100 for y in sp["rapports"] if str(y["combinaison"]).strip().isdigit()}
            np_ = [x["numPmu"] for x in C.get("partants") or [] if "NON_PARTANT" in str(x.get("statut") or "").upper()]
            l += " / arr %s / p %s" % (",".join(map(str, C["arrivee"])), " ".join(str(pay.get(str(n), 0)) for n in C["arrivee"][:len(pay)])) + (" / np " + ",".join(map(str, np_)) if np_ else "")
        lignes.append(l)
    J["pvLignes"] = lignes
    tmp = path + ".tmp"; json.dump(J, open(tmp, "w")); os.replace(tmp, path)
    nC = len(J["courses"]); nR = sum(1 for x in J["courses"].values() if x.get("rapports"))
    print("%s.json · %d courses · %d avec arrivée · passage n°%d · photos %d · masses %d · arrivées %d · erreurs %d"
          % (ymd(D), nC, nR, len(J["passages"]), st["photos"], st.get("masses", 0), st["arrivees"], len(st["erreurs"])))
    for e in st["erreurs"][:6]: print("  ⚠️", e)

if __name__ == "__main__":
    main()
