"""Page HTML « Pronostics du jour » (quinté en tête puis toutes les courses françaises) + suivi des résultats.
python page_jour.py SORTIE.html"""
import json, sys, html
from datetime import datetime, timezone, timedelta
from pathlib import Path
import pandas as pd

PARIS = timezone(timedelta(hours=1))
J = json.loads(Path("data/pronostic_du_jour.json").read_text())
Path("data/predictions_jour").mkdir(exist_ok=True)
# Suivi honnête : pour une course déjà partie, on garde le pronostic enregistré AVANT son départ
# (une relance après la course verrait les cotes finales) ; on n'enregistre jamais une course partie.
fp = Path(f"data/predictions_jour/{J['date']}.json")
maintenant_ms = datetime.now(timezone.utc).timestamp() * 1000
anciens = {c["course"]: c for c in json.loads(fp.read_text())["courses"]} if fp.exists() else {}
garde = []
for c in J["courses"]:
    try: parti = int(c["heure"]) <= maintenant_ms
    except Exception: parti = False
    if parti:
        if c["course"] in anciens: garde.append(anciens[c["course"]])
    else:
        garde.append(c)
fp.write_text(json.dumps({"date": J["date"], "courses": garde}, ensure_ascii=False))
_g = {c["course"]: c for c in garde}
J["courses"] = [_g.get(c["course"], c) for c in J["courses"]]
# arrivées du jour, lues en direct
import requests
def arrivees_du(iso):
    A = {}
    try:
        ds = iso[8:10] + iso[5:7] + iso[:4]
        prog = requests.get(f"https://online.turfinfo.api.pmu.fr/rest/client/1/programme/{ds}", timeout=20).json()
        for r in prog["programme"]["reunions"]:
            for c in r["courses"]:
                if c.get("ordreArrivee"): A[f"R{r['numOfficiel']}C{c['numOrdre']}"] = [x[0] for x in c["ordreArrivee"]]
    except Exception as ex:
        print("arrivées indisponibles", iso, ex)
    return A
NB_JOURS = 10  # jours consultables dans le menu « Date »
JOURS = [(J["date"], J["courses"])]
for f in sorted(Path("data/predictions_jour").glob("*.json"), reverse=True):
    pj = json.loads(f.read_text())
    if pj["date"] != J["date"] and pj["courses"] and len(JOURS) < NB_JOURS: JOURS.append((pj["date"], pj["courses"]))
ARRD = {iso: arrivees_du(iso) for iso, _ in JOURS}
SPE = {"PLAT": "Plat", "TROT_ATTELE": "Trot attelé", "TROT_MONTE": "Trot monté", "OBSTACLE": "Obstacle"}
FR = {"Monday": "lundi", "Tuesday": "mardi", "Wednesday": "mercredi", "Thursday": "jeudi", "Friday": "vendredi", "Saturday": "samedi", "Sunday": "dimanche",
      "January": "janvier", "February": "février", "March": "mars", "April": "avril", "May": "mai", "June": "juin", "July": "juillet",
      "August": "août", "September": "septembre", "October": "octobre", "November": "novembre", "December": "décembre"}
def pct(x, d=0): return "—" if x is None else f"{x*100:.{d}f} %".replace(".", ",")
def e(s): return html.escape(str(s))
def heure(c):
    try: return datetime.fromtimestamp(int(c["heure"]) / 1000, PARIS).strftime("%Hh%M")
    except Exception: return ""
def tag(x):
    v = x.get("place_vs_gagnant")
    if v is None: return ""
    if v > 0.4: return '<span class="tag up">placé très joué</span>'
    if v < -0.1: return '<span class="tag down">placé délaissé</span>'
    return ""

# --- suivi -------------------------------------------------------------------------------------
part = pd.read_parquet("data/partants.parquet", columns=["course_id", "num", "place"])
part["pl"] = pd.to_numeric(part.place, errors="coerce")
arrivees = {cid: g.sort_values("pl").num.astype(int).tolist()[:5] for cid, g in part.dropna(subset=["pl"]).groupby("course_id") }
stats, quintes = [], []
for f in sorted(Path("data/predictions_jour").glob("*.json")) + sorted(Path("data/predictions").glob("*.json")):
    p = json.loads(f.read_text())
    for c in p["courses"]:
        a = arrivees.get(f"{p['date']}_{c['course']}")
        if not a or len(a) < 3 or "chevaux" not in c: continue
        ordre = [x["num"] for x in c["chevaux"]]
        champ = {ch["n"]: set(ch["chevaux"]) for ch in c["champs"]}
        if f.parent.name == "predictions_jour":
            stats.append(dict(sp=ordre[0] in a[:3], sg=ordre[0] == a[0], d24=len(set(ordre[:2]) & set(a[:4])) >= 2,
                              t5=set(a[:3]) <= champ.get(5, set()) if 5 in champ else None))
        if c.get("quinte", True) and len(a) == 5 and 8 in champ:
            quintes.append(dict(date=p["date"], hippo=c["hippodrome"], arrivee=a, q8=set(a) <= champ[8], q7=set(a) <= champ.get(7, set()),
                                t5=set(a[:3]) <= champ.get(5, set())))
quintes = list({q["date"]: q for q in quintes}.values()); quintes.sort(key=lambda q: q["date"], reverse=True)

def table_chevaux(c, n=None, classe_top=8):
    cle = c["cle"]; mx = max(x[cle] for x in c["chevaux"]) or 1
    lab = "Dans les 5" if cle == "pt5" else "Dans les 3"
    rows = []
    for i, x in enumerate(c["chevaux"][:n] if n else c["chevaux"], 1):
        rows.append(f'''<tr class="{'in8' if i <= classe_top else ''}"><td class="rk">{i}</td><td><span class="num">{x['num']}</span></td>
<td class="nom">{e(x['nom'])} {tag(x)}</td><td class="r" data-l="Cote :">{f"{x['cote']:.1f}".replace(".", ",")}</td><td class="r" data-l="Gagner :">{pct(x['p1'],1)}</td>
<td class="barcell" data-l="{lab} :"><div class="bar"><i style="width:{x[cle]/mx*100:.0f}%"></i></div><span>{pct(x[cle])}</span></td></tr>''')
    return f'''<div class="scroll"><table class="tab ch-tab"><thead><tr><th>Rang</th><th>N°</th><th>Cheval</th><th class="r">Cote</th><th class="r">Gagner</th><th>{lab}</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>'''

def table_champs(c):
    rows = "".join(f'''<tr><td class="nom"><b>{ch['n']} chevaux :</b> <span class="mono">{'-'.join(map(str, ch['chevaux']))}</span></td>
<td class="r" data-l="Quinté désordre :">{pct(ch['quinte'],1)}</td><td class="r" data-l="Quarté désordre :">{pct(ch['quarte'],1)}</td><td class="r" data-l="Tiercé désordre :">{pct(ch['tierce'],1)}</td><td class="r" data-l="2 sur 4 :">{pct(ch['deux_sur_quatre'])}</td></tr>''' for ch in c["champs"])
    return f'''<div class="scroll"><table class="tab ch-tab champs"><thead><tr><th>Chevaux pris</th><th class="r">Quinté désordre</th><th class="r">Quarté désordre</th><th class="r">Tiercé désordre</th><th class="r">2 sur 4</th></tr></thead><tbody>{rows}</tbody></table></div>'''

def entete(c, h2=True):
    titre = f"<h2>{e(c['hippodrome'])}</h2>" if h2 else f"<h4>{c['course'][c['course'].index('C'):]} · {e(c.get('nom_course',''))}</h4>"
    return f'''<header class="ch"><div><p class="eyebrow">{c['course']}{' · Quinté+' if c['quinte'] else ''}</p>{titre}</div>
<dl><div><dt>Départ :</dt><dd>{heure(c)}</dd></div><div><dt>Discipline :</dt><dd>{SPE.get(c['specialite'], c['specialite'])}</dd></div>
<div><dt>Distance :</dt><dd>{c['distance']} m</dd></div><div><dt>Partants :</dt><dd>{c['partants']}</dd></div></dl></header>'''

def bloc_arrivee(c, ARR):
    a = ARR.get(c["course"])
    if not a or "chevaux" not in c or c.get("sans_cotes"): return ""
    o = [x["num"] for x in c["chevaux"]]; rang = {n: i for i, n in enumerate(o, 1)}
    k = 5 if c["quinte"] else 3; seuil = 8 if c["quinte"] else 5
    chips = "".join(f'<li class="{"vu" if rang.get(n, 99) <= seuil else ""}"><span class="pl">{i}<sup>{"er" if i == 1 else "e"}</sup></span><span class="num">{n}</span>'
                    f'<small>{"rang " + str(rang[n]) if n in rang else "—"}</small></li>' for i, n in enumerate(a[:k], 1))
    def pl(n):
        return f"{a.index(n) + 1}<sup>{'er' if a.index(n) == 0 else 'e'}</sup>" if n in a else f"pas dans les {len(a)} premiers"
    v = [f'1er choix <b class="mono">{o[0]}</b> : {pl(o[0])}' + (" (placé)" if o[0] in a[:3] else ""),
         f'2 sur 4 <b class="mono">{o[0]}-{o[1]}</b> : ' + ('<span class="chip ok">gagné</span>' if len(set(o[:2]) & set(a[:4])) >= 2 else '<span class="chip ko">perdu</span>')]
    ch = {x["n"]: set(x["chevaux"]) for x in c.get("champs", [])}
    if c["quinte"]:
        for n in (8, 7, 5):
            if n in ch and len(a) >= 5:
                v.append(f'Quinté avec {n} chevaux : ' + ('<span class="chip ok">couvert</span>' if set(a[:5]) <= ch[n] else f'<span class="chip ko">{len(set(a[:5]) & ch[n])} sur 5</span>'))
    elif 5 in ch:
        v.append('Tiercé avec 5 chevaux : ' + ('<span class="chip ok">couvert</span>' if set(a[:3]) <= ch[5] else f'<span class="chip ko">{len(set(a[:3]) & ch[5])} sur 3</span>'))
    return (f'<div class="arrivee"><h3>Arrivée : <span class="mono">{"-".join(map(str, a[:5]))}</span></h3><ol class="arr">{chips}</ol>'
            f'<p class="note">Sous chaque cheval, son rang dans le classement de l\'outil (en couleur : dans les {seuil} premiers de l\'outil).</p>'
            f'<ul class="reperes">' + "".join(f"<li>{x}</li>" for x in v) + '</ul></div>')

blocs_q, reunions, menu = [], {}, {}
def date_fr(iso, court=False):
    s = datetime.fromisoformat(iso).strftime("%a %d/%m" if court else "%A %d %B %Y")
    for k, v in {**FR, "Mon": "lun.", "Tue": "mar.", "Wed": "mer.", "Thu": "jeu.", "Fri": "ven.", "Sat": "sam.", "Sun": "dim."}.items(): s = s.replace(k, v)
    return s
for iso, courses in JOURS:
  ARR = ARRD[iso]
  courses = sorted(courses, key=lambda c: (not c["quinte"], c["reunion"], c["num_course"]))
  md = menu.setdefault(iso, {"label": ("Aujourd'hui · " if iso == J["date"] else "") + date_fr(iso, True), "reunions": {}})
  for c in courses:
    sid = f'd{iso}-{c["course"].lower()}'
    r = md["reunions"].setdefault(str(c["reunion"]), {"nom": c["hippodrome"], "courses": []})
    r["courses"].append({"id": sid, "n": c["num_course"], "label": f"{c['course'][c['course'].index('C'):]} · {heure(c)} · {c.get('nom_course','')}{' · QUINTÉ+' if c['quinte'] else ''}{' · arrivée ' + '-'.join(map(str, ARR[c['course']][:5])) if c['course'] in ARR else ''}"})
    if c.get("sans_cotes"):
        corps = '<p class="note">Cotes pas encore publiées : le pronostic apparaîtra à la prochaine mise à jour.</p>'
    elif c["quinte"]:
        combis = "".join(f'<li><span class="mono">{"-".join(map(str, k["chevaux"]))}</span> <small>{pct(k["p"],2)}</small></li>' for k in c.get("combinaisons", []))
        corps = f'''<h3>Classement par chance de finir dans les 5</h3>{table_chevaux(c)}
<p class="note">Les 8 premiers (fond teinté) forment le champ réduit conseillé. « Placé très joué » : les parieurs du simple placé misent beaucoup plus sur ce cheval que ceux du gagnant, un bon signe pour les places.</p>
<h3>Champs réduits</h3>{table_champs(c)}<p class="note">Probabilité que l'arrivée soit entièrement couverte par les chevaux pris. 8 chevaux = 56 combinaisons au quinté.</p>
<h3>Combinaisons les plus probables</h3><ol class="combis">{combis}</ol>'''
    else:
        o = [x["num"] for x in c["chevaux"]]; ch5 = next((x for x in c["champs"] if x["n"] == 5), None)
        reperes = [f'Simple placé : <b class="mono">{o[0]}</b> ({pct(c["chevaux"][0]["pt3"])} d\'être dans les 3)',
                   f'2 sur 4 : <b class="mono">{o[0]}-{o[1]}</b> ({pct(c["deux_sur_quatre_top2"])})',
                   f'Couplé placé : <b class="mono">{o[0]}-{o[1]}</b> ({pct(c["couple_place_top2"])})']
        if ch5: reperes.append(f'Tiercé/trio avec 5 chevaux : <b class="mono">{"-".join(map(str, ch5["chevaux"]))}</b> ({pct(ch5["tierce"])})')
        corps = table_chevaux(c, n=6, classe_top=0) + '<ul class="reperes">' + "".join(f"<li>{r}</li>" for r in reperes) + "</ul>"
    html_c = f'<section class="course" id="{sid}" data-d="{iso}" data-r="{c["reunion"]}" hidden>{entete(c, h2=True)}{bloc_arrivee(c, ARR)}{corps}</section>'
    blocs_q.append(html_c)

for md in menu.values():
    for r in md["reunions"].values(): r["courses"].sort(key=lambda x: x["n"])
defaut = next((f'd{J["date"]}-{c["course"].lower()}' for c in J["courses"] if c["quinte"]), f'd{J["date"]}-{J["courses"][0]["course"].lower()}')
blocs_r = ""
script = """<script>
const MENU = %s, DEFAUT = "%s";
const selD = document.getElementById("sel-date"), selR = document.getElementById("sel-reunion"), selC = document.getElementById("sel-course");
function remplirReunions(d, choixR) {
  selR.innerHTML = "";
  for (const [r, v] of Object.entries(MENU[d].reunions)) selR.add(new Option("R" + r + " · " + v.nom, r));
  if (choixR && MENU[d].reunions[choixR]) selR.value = choixR;
}
function remplirCourses(d, r, choix) {
  selC.innerHTML = "";
  const cs = MENU[d].reunions[r].courses;
  for (const c of cs) selC.add(new Option(c.label, c.id));
  selC.value = choix && cs.some(c => c.id === choix) ? choix : cs[0].id;
}
function aller(id) {
  if (!document.getElementById(id)) id = DEFAUT;
  const s = document.getElementById(id), d = s.dataset.d, r = s.dataset.r;
  selD.value = d; remplirReunions(d, r); remplirCourses(d, r, id);
  document.querySelectorAll("section.course").forEach(x => { x.hidden = x.id !== id; });
}
const premier = (d, r) => { r = r || Object.keys(MENU[d].reunions)[0]; return MENU[d].reunions[r].courses[0].id; };
for (const [d, v] of Object.entries(MENU)) selD.add(new Option(v.label, d));
selD.addEventListener("change", () => { location.hash = premier(selD.value); });
selR.addEventListener("change", () => { location.hash = premier(selD.value, selR.value); });
selC.addEventListener("change", () => { location.hash = selC.value; });
addEventListener("hashchange", () => aller(location.hash.slice(1)));
document.getElementById("btn-quinte").addEventListener("click", () => { location.hash = DEFAUT; });
aller(location.hash.slice(1) || DEFAUT);
</script>""" % (json.dumps(menu, ensure_ascii=False), defaut)

if stats:
    s = pd.DataFrame(stats)
    st = f'''<div class="kpis"><div><b>{len(s)}</b><span>courses suivies</span></div><div><b>{pct(s.sg.mean())}</b><span>1er choix gagnant</span></div>
<div><b>{pct(s.sp.mean())}</b><span>1er choix placé</span></div><div><b>{pct(s.d24.mean())}</b><span>2 sur 4 avec les 2 premiers</span></div>
<div><b>{pct(s.t5.dropna().astype(float).mean())}</b><span>tiercé couvert avec 5 chevaux</span></div></div>'''
else:
    st = '<p class="note">Le suivi de toutes les courses commence avec cette journée.</p>'
rq = "".join(f'''<tr><td>{datetime.fromisoformat(q['date']).strftime('%d/%m')}</td><td>{e(q['hippo'])}</td><td class="mono">{'-'.join(map(str, q['arrivee']))}</td>
<td><span class="chip {'ok' if q['q8'] else 'ko'}">{'oui' if q['q8'] else 'non'}</span></td><td><span class="chip {'ok' if q['q7'] else 'ko'}">{'oui' if q['q7'] else 'non'}</span></td>
<td><span class="chip {'ok' if q['t5'] else 'ko'}">{'oui' if q['t5'] else 'non'}</span></td></tr>''' for q in quintes[:30])
suivi = f'''<section class="suivi" id="suivi"><h2>Suivi des résultats</h2>{st}
<h3>Quintés</h3><div class="scroll"><table class="tab"><thead><tr><th>Date</th><th>Hippodrome</th><th>Arrivée</th><th>Quinté avec 8</th><th>Quinté avec 7</th><th>Tiercé avec 5</th></tr></thead><tbody>{rq}</tbody></table></div></section>'''

jour = datetime.fromisoformat(J["date"]).strftime("%A %d %B %Y")
for k, v in FR.items(): jour = jour.replace(k, v)
maj = datetime.now(PARIS).strftime("%d/%m/%Y à %Hh%M")
css = Path(__file__).with_name("page_style.css").read_text()
page = f'''<title>Pronostics du jour</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Source+Sans+3:wght@400;600&family=IBM+Plex+Mono:wght@500&display=swap">
<style>{css}</style>
<main>
<div class="top"><p class="eyebrow">Pronostic statistique · mis à jour le {maj}</p><h1>Courses du {jour}</h1>
<p>Toutes les courses françaises, quinté en tête. Probabilités calculées à partir des cotes PMU, des masses d'enjeux et d'un modèle appris sur 56 000 courses depuis 2023.</p>
<div class="choix"><label for="sel-date">Date :</label><select id="sel-date"></select>
<label for="sel-reunion">Réunion :</label><select id="sel-reunion"></select>
<label for="sel-course">Course :</label><select id="sel-course"></select>
<button id="btn-quinte" type="button" class="pill q">Voir le quinté</button></div></div>
{''.join(blocs_q)}
{blocs_r}
{suivi}
<footer><p>Repères du backtest 2025-2026 : avec 8 chevaux, le quinté désordre est couvert environ une fois sur 5 ; sur l'ensemble des courses, le 1er choix gagne environ une fois sur 3 et finit placé 6 fois sur 10, comme le favori des cotes. Aucune formule ne garantit une arrivée, et jouer systématiquement a toujours coûté plus qu'il n'a rapporté.</p>
<p>Jouer comporte des risques : endettement, dépendance. Appelez le 09 74 75 13 13 (appel non surtaxé).</p></footer>
</main>
{script}'''
Path(sys.argv[1]).write_text(page)
print("page écrite", sys.argv[1], len(page) // 1024, "Ko")
