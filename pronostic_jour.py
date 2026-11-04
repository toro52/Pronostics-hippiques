"""Pronostics du jour pour toutes les courses françaises (quinté en tête).

    python pronostic_jour.py --date 2026-11-02

Formule par place (Plackett-Luce à coefficients propres à chaque place : score du modèle, cotes,
mouvement de cote, masses d'enjeux PMU). Une course sans cotes publiées est signalée et sautée.
Sortie : data/pronostic_du_jour.json (lu par page_quinte.py)."""
from __future__ import annotations
import argparse, json
from collections import Counter
from datetime import date
from pathlib import Path
import numpy as np, pandas as pd
from collect import jour, _get, BASE, RAW
from features import construire
from model import ModeleHippique
from positionnel_lib import ajuster_positions, utilites, simuler_arrivees
import masses as M


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--date", default=date.today().isoformat())
    a = ap.parse_args(); d = date.fromisoformat(a.date); ds = d.strftime("%d%m%Y")
    hist = pd.read_parquet("data/partants.parquet"); hist = hist[pd.to_datetime(hist.date) < pd.Timestamp(d)]
    auj = pd.DataFrame(jour(d, avec_arrivee=False, use_cache=False)[0])
    auj = auj[auj.pays == "FRA"].assign(place=np.nan)
    if auj.empty: raise SystemExit("Aucune course française ce jour-là.")
    df, feats = construire(pd.concat([hist, auj], ignore_index=True))
    jour_df = df[df.date == pd.Timestamp(d)].copy()
    passe = df[(df.date < pd.Timestamp(d)) & df.cote_ok]
    cal0 = pd.Timestamp(d) - pd.Timedelta(days=150)
    m = ModeleHippique(feats, extra_combi=["mouvement"], stern=True, pertinence="top5").fit(
        passe[passe.date < cal0], passe[passe.date >= cal0])
    fich = []
    for cid in jour_df.course_id.unique():
        r, c = cid.split("_")[1][1:].split("C")
        f = RAW / ds / f"R{r}C{c}_combi.json"
        _get(f"{BASE}/{ds}/R{r}/C{c}/combinaisons", f, use_cache=False); fich.append(f)
    mas_auj = M.lire([f for f in fich if f.exists()])

    def prep(x, mas):
        p = m.predire(x).join(x[["date", "place_num", "log_p_marche", "mouvement", "cote_ref"]])
        p = p.merge(mas, on=["course_id", "num"], how="left")
        p["log_sp_part"] = np.log(pd.to_numeric(p["sp_part"], errors="coerce").astype(float))
        for col in ("sp_sur_sg", "dsq_pop", "q_pop"): p[col] = pd.to_numeric(p[col], errors="coerce").astype(float)
        return p.sort_values(["course_id", "num"]).reset_index(drop=True)
    mas_hist = pd.read_parquet("data/masses.parquet"); recent = passe[passe.date >= cal0]
    pos = ajuster_positions(prep(recent, mas_hist))
    # formule spécialisée quinté : recalibrée sur les courses de type quinté (14 partants et plus, ou quinté)
    # test 2025-26 sur 667 quintés : meilleure lecture de l'ordre (log-vraisemblance +0,04 par course, IC95 [0,01 ; 0,08])
    gros = recent[(pd.to_numeric(recent.nb_partants, errors="coerce") >= 14) | (recent.quinte == True)]
    pos_q = ajuster_positions(prep(gros, mas_hist))
    pj = prep(jour_df, mas_auj)

    prog = json.loads((RAW / ds / "programme.json").read_text())
    noms = {}
    for reu in prog["programme"]["reunions"]:
        for cc in reu.get("courses", []):
            noms[(reu["numOfficiel"], cc["numOrdre"])] = ((reu.get("hippodrome") or {}).get("libelleCourt", ""), cc.get("libelleCourt") or cc.get("libelle", ""))
    js = {"date": d.isoformat(), "courses": []}
    for cid, g in pj.groupby("course_id"):
        info = jour_df[jour_df.course_id == cid].iloc[0]
        c = {"course": cid.split("_")[1], "reunion": int(info.reunion), "num_course": int(info.course),
             "hippodrome": noms.get((int(info.reunion), int(info.course)), (info.hippodrome, ""))[0] or info.hippodrome,
             "nom_course": noms.get((int(info.reunion), int(info.course)), ("", ""))[1], "specialite": info.specialite, "distance": int(info.distance),
             "heure": str(info.get("heure", "")), "partants": len(g), "quinte": bool(info.quinte)}
        js["courses"].append(c)
        if pd.to_numeric(g["cote_ref"], errors="coerce").isna().mean() > 0.5 and pd.to_numeric(g["cote"], errors="coerce").eq(50).mean() > 0.5:
            c["sans_cotes"] = True; continue
        n_sim = 200_000 if c["quinte"] else 40_000
        arr = simuler_arrivees(utilites(pos_q if c["quinte"] else pos, g), n=n_sim); nums = g.num.astype(int).to_numpy()
        k = len(g)
        p1 = np.bincount(arr[:, 0], minlength=k) / n_sim
        pt3 = np.array([(arr[:, :3] == i).any(1).mean() for i in range(k)])
        pt5 = np.array([(arr == i).any(1).mean() for i in range(k)])
        g = g.assign(p1=p1, pt3=pt3, pt5=pt5)
        cle = "pt5" if k >= 8 else "pt3"
        g = g.sort_values(cle, ascending=False)
        c["cle"] = cle
        c["chevaux"] = [dict(num=int(h.num), nom=h.nom, cote=float(h.cote), p1=float(h.p1), pt3=float(h.pt3), pt5=float(h.pt5),
                             place_vs_gagnant=None if pd.isna(h.sp_sur_sg) else float(h.sp_sur_sg)) for h in g.itertuples()]
        ordre = g.num.astype(int).tolist(); idx = {n: i for i, n in enumerate(nums)}
        c["champs"] = []
        for n in range(3, min(8, k - 1) + 1):
            s = np.zeros(k, bool); s[[idx[x] for x in ordre[:n]]] = True
            dedans = np.where(arr >= 0, s[np.clip(arr, 0, None)], True)
            c["champs"].append(dict(n=n, chevaux=ordre[:n],
                quinte=float(dedans.all(1).mean()) if n >= 5 and k >= 8 else None,
                quarte=float(dedans[:, :4].all(1).mean()) if n >= 4 and k >= 6 else None,
                tierce=float(dedans[:, :3].all(1).mean()),
                deux_sur_quatre=float((dedans[:, :4].sum(1) >= 2).mean())))
        # paris simples conseillés
        top2 = set(ordre[:2])
        c["deux_sur_quatre_top2"] = float(np.mean([len(top2 & set(nums[r[:4]])) >= 2 for r in arr[:20000]]))
        c["couple_place_top2"] = float(np.mean([top2 <= set(nums[r[:3]]) for r in arr[:20000]]))
        if c["quinte"]:
            sets = [frozenset(nums[r]) for r in arr]
            c["combinaisons"] = [dict(chevaux=sorted(int(x) for x in kk), p=v / len(sets)) for kk, v in Counter(sets).most_common(5)]
    js["courses"].sort(key=lambda c: (not c["quinte"], c["reunion"], c["num_course"]))
    Path("data/pronostic_du_jour.json").write_text(json.dumps(js, ensure_ascii=False, indent=1))
    print(len(js["courses"]), "courses,", sum(1 for c in js["courses"] if c.get("sans_cotes")), "sans cotes")


if __name__ == "__main__":
    main()
