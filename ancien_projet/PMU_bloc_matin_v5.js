// Variables used by Scriptable.
// These must be at the very top of the file. Do not edit.
// icon-color: teal; icon-glyph: magic;
// Variables used by Scriptable.
// These must be at the very top of the file. Do not edit.
// icon-color: teal; icon-glyph: magic;
// Scriptable (iPhone) : fabrique les blocs # du matin pour Grille v90 depuis l'API PMU + météo Open-Meteo.
// Le texte est copié : colle-le dans la zone de la grille puis 🚀 Analyser (lot de plusieurs courses).
// Remplit : partants, jockey/driver, cote PMU du moment, musique, entraîneur, corde, valeur, ferrage,
// poids, œillères, âge, sexe, gains, recul, NP ; en-tête : distance, type, pluie 72 h / jour J, vent, température,
// terrain et pénétromètre PMU. Option : liens Canalturf => presse (Canalturf, Zeturf). Cote Zeturf pas encore fiable, laissée vide.
// Aptitude et historique hippodrome restent à saisir.
// Version 5 (13/11/2026) : allocation en 13e champ de l'en-tête ; colonne 26 (index 25) = 5 dernières courses du cheval
//   « hk,hn,dk,dn,t5,n5,jours,alloc » (dans les 5 sur cet hippodrome / courues ; idem distance ±200 m même discipline ;
//   dans les 5 / courues ; jours depuis la dernière ; allocation moyenne des 3 dernières) pour « Outsiders à surveiller ».
// Version 4 (12/11/2026) : heure de départ de chaque course en 12e champ de l'en-tête.
// Version 3 (10/11/2026) : la presse Canalturf se lit depuis la page de liste des courses du jour.
// Version 1, non testée sur l'API réelle : vérifie un bloc avec l'app PMU la première fois.

const API = "https://online.turfinfo.api.pmu.fr/rest/client/1/programme/";
const API_P = "https://online.turfinfo.api.pmu.fr/rest/client/61/programme/";
const Q = "?specialisation=INTERNET"; // 27/10 : cotes internet et numérotation de l'appli PMU
const HIP = {"H":[["Vincennes",48.822,2.442],["Enghien",48.97,2.301],["Cagnes-sur-Mer",43.658,7.148],["Cabourg",49.291,-0.124],["Caen",49.174,-0.37],["Nantes",47.218,-1.553],["Laval",48.073,-0.768],["Reims",49.244,4.031],["Beaumont-de-Lomagne",43.884,0.972],["Mauquenchy",49.605,1.398],["La Capelle",49.977,3.918],["Argentan",48.744,-0.02],["Les Sables-d'Olonne",46.497,-1.783],["Graignes",49.233,-1.202],["Amiens",49.894,2.296],["Le Mans",48.006,0.199],["Agen",44.203,0.621],["Chartres",48.447,1.489],["Vire",48.838,-0.889],["Alençon",48.43,0.092],["Lisieux",49.146,0.226],["Le Croisé-Laroche",50.646,3.089],["Cholet",47.06,-0.879],["Angers",47.472,-0.552],["Lyon-La Soie",45.762,4.93],["Marseille-Borély",43.283,5.393],["Marseille-Vivaux",43.275,5.408],["Salon-de-Provence",43.64,5.094],["Cavaillon",43.837,5.039],["Hyères",43.12,6.128],["Carpentras",44.055,5.048],["Nîmes",43.837,4.36],["Montpellier",43.611,3.877],["Toulouse",43.604,1.444],["Bordeaux-Le Bouscat",44.85,-0.589],["Châteaubriant",47.717,-1.376],["Pornichet",47.265,-2.34],["Saint-Malo",48.649,-2.025],["Chantilly",49.194,2.468],["Deauville",49.359,0.075],["ParisLongchamp",48.859,2.236],["Saint-Cloud",48.837,2.209],["Compiègne",49.417,2.826],["Fontainebleau",48.404,2.701],["Clairefontaine",49.206,0.083],["Maisons-Laffitte",48.954,2.142],["Strasbourg",48.573,7.752],["Nancy",48.692,6.184],["Vichy",46.127,3.426],["Lyon-Parilly",45.729,4.87],["La Teste-de-Buch",44.632,-1.145],["Dax",43.708,-1.055],["Mont-de-Marsan",43.89,-0.5],["Tarbes",43.233,0.078],["Auch",43.646,0.586],["Craon",47.848,-0.949],["Granville",48.837,-1.597],["Quimper",47.996,-4.103],["Vannes",47.658,-2.76],["Morlaix",48.578,-3.828],["Saint-Brieuc",48.514,-2.765],["Lannion",48.732,-3.459],["Pont de Vivaux",43.27,5.415],["Auteuil",48.856,2.262],["Pau",43.295,-0.37],["Dieppe",49.923,1.078],["Le Lion-d'Angers",47.63,-0.711]],"A":{"longchamp":"parislongchamp","lebouscat":"bordeauxlebouscat","borely":"marseilleborely","vivaux":"marseillevivaux","cepiere":"toulouse","lacepiere":"toulouse","toulouselacepiere":"toulouse","badenbaden":"badenbaden","iffezheim":"badenbaden"}};

function d8(d) { return String(d.getDate()).padStart(2, "0") + String(d.getMonth() + 1).padStart(2, "0") + d.getFullYear(); }
function ymd(s) { return s.slice(4, 8) + s.slice(2, 4) + s.slice(0, 2); }
function key(s) { return String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z0-9]/g, ""); }
async function get(u) { const r = new Request(u); r.headers = { "User-Agent": "Mozilla/5.0" }; return await r.loadJSON(); }
function findHip(name) {
  let k = key(name); k = HIP.A[k] || k;
  return HIP.H.find(h => key(h[0]) === k) || HIP.H.find(h => { const hk = key(h[0]); return hk.indexOf(k) === 0 || k.indexOf(hk) === 0; }) || null;
}

// type de course au format de la grille
function typeOf(c) {
  const d = String(c.discipline || c.specialite || "").toUpperCase();
  const t = (String(c.libelle || "") + " " + String(c.categorieParticularite || "")).toUpperCase();
  if (d.indexOf("PLAT") >= 0) return t.indexOf("RECLAM") >= 0 ? "reclamer" : (t.indexOf("HANDICAP") >= 0 ? "plat_handicap" : "plat");
  if (d.indexOf("ATTELE") >= 0) return t.indexOf("HANDICAP") >= 0 ? "trot_handicap" : "trot";
  if (d.indexOf("MONTE") >= 0) return "trot_monte";
  if (d.indexOf("STEEPLE") >= 0 || d.indexOf("CROSS") >= 0) return "steeple";
  if (d.indexOf("HAIE") >= 0) return "obstacle";
  return "standard";
}
function terrain(c) {
  const s = key(c.penetrometre && (c.penetrometre.intitule || c.penetrometre.libelle));
  if (!s) return "";
  if (s.indexOf("treslourd") >= 0) return "tres_lourd";
  if (s.indexOf("lourd") >= 0) return "lourd";
  if (s.indexOf("bonsouple") >= 0) return "bon_souple";
  if (s.indexOf("tressouple") >= 0 || s.indexOf("souple") >= 0) return "souple";
  if (s.indexOf("leger") >= 0 || s.indexOf("sec") >= 0) return "bon_leger";
  if (s.indexOf("bon") >= 0) return "bon";
  return "";
}
function ferr(s) {
  s = String(s || "").toUpperCase();
  if (!s || s.indexOf("DEFERRE") < 0) return "";
  const a = s.indexOf("ANTERIEUR") >= 0, p = s.indexOf("POSTERIEUR") >= 0;
  return a && p ? "D4" : (a ? "DA" : (p ? "DP" : ""));
}

// v5 : 5 dernières courses de chaque cheval (API performances-detaillees) -> « hk,hn,dk,dn,t5,n5,jours,alloc »
function perfs(pd, hipPmu, c, D) {
  const out = {}, hk0 = key(hipPmu), jour = new Date(D.slice(4, 8) + "-" + D.slice(2, 4) + "-" + D.slice(0, 2) + "T12:00:00").getTime();
  const disc = String(c.discipline || "").toUpperCase(), dist = c.distance || 0;
  for (const p of (pd && pd.participants) || []) {
    const L = (p.coursesCourues || []).filter(x => x.date < jour - 6 * 3600000).slice(0, 5);
    let hk = 0, hn = 0, dk = 0, dn = 0, t5 = 0;
    for (const x of L) {
      const me = (x.participants || []).find(y => y.itsHim) || {}, pl = me.place && me.place.place, top = pl && pl <= 5 ? 1 : 0;
      t5 += top;
      const h = key(x.hippodrome);
      if (h && hk0 && (h.indexOf(hk0) >= 0 || hk0.indexOf(h) >= 0)) { hn++; hk += top; }
      if (String(x.discipline || "").toUpperCase() === disc && Math.abs((x.distance || 0) - dist) <= 200) { dn++; dk += top; }
    }
    const jours = L.length ? Math.round((jour - L[0].date) / 86400000) : -1;
    const al = L.slice(0, 3).map(x => x.allocation || 0).filter(v => v > 0);
    const am = al.length ? Math.round(al.reduce((a, v) => a + v, 0) / al.length) : 0;
    out[p.numPmu] = [hk, hn, dk, dn, t5, L.length, jours, am].join(",");
  }
  return out;
}
function clean(s) { return String(s == null ? "" : s).replace(/;/g, ",").trim(); }

// météo : pluie des 72 dernières heures et du jour J, vent et température à l'heure de la 1re course
async function meteo(hp, D) {
  const day = D.slice(4, 8) + "-" + D.slice(2, 4) + "-" + D.slice(0, 2);
  const u = "https://api.open-meteo.com/v1/forecast?latitude=" + hp[1] + "&longitude=" + hp[2] +
    "&hourly=precipitation,windspeed_10m,temperature_2m&timezone=Europe%2FParis&past_days=4&forecast_days=2";
  const d = await get(u), h = d.hourly, now = new Date(day + "T13:00:00");
  let p72 = 0, pj = 0, v = 0, t = 20;
  for (let i = 0; i < h.time.length; i++) {
    const ti = new Date(h.time[i]), dh = (now - ti) / 3600000, p = h.precipitation[i] || 0;
    if (dh > 0 && dh <= 72) p72 += p;
    if (h.time[i].slice(0, 10) === day && dh <= 0) pj += p;
    if (h.time[i] === day + "T13:00") { v = h.windspeed_10m[i] || 0; t = h.temperature_2m[i]; }
  }
  return [Math.round(p72 * 10) / 10, Math.round(pj * 10) / 10, Math.round(v), Math.round(t)];
}


// ---- Canalturf (optionnel) : presse Canalturf + Zeturf et cote Zeturf, lues dans la page affichée ----
// Texte complet de la page (onglets cachés compris), cellules séparées par des tabulations.
const JS_CANAL = `(function(){
  var BL=/^(DIV|P|TR|LI|UL|OL|H1|H2|H3|H4|H5|H6|TABLE|TBODY|THEAD|SECTION|ARTICLE|HEADER|FOOTER|BR|DL|DT|DD)$/;
  function t(n){ if(n.nodeType===3) return n.nodeValue.replace(/\\s+/g,' ');
    if(n.nodeType!==1||/^(SCRIPT|STYLE|NOSCRIPT|SVG)$/.test(n.tagName)) return '';
    var s='';for(var i=0;i<n.childNodes.length;i++)s+=t(n.childNodes[i]);
    if(n.tagName==='TD'||n.tagName==='TH')return s.replace(/\\s+/g,' ').trim()+'\\t';
    return BL.test(n.tagName)?s+'\\n':s; }
  var txt=t(document.body).split('\\n').map(function(l){return l.replace(/ +/g,' ').trim();}).filter(Boolean).join('\\n');
  var links=[].slice.call(document.querySelectorAll('a[href*="/pronostics-PMU/"]')).map(function(a){return a.href.split('#')[0];});
  return JSON.stringify({txt:txt,links:links,url:location.href});
})()`;

// v2 : lecture directe du code HTML (rapide, sans navigateur) ; cellules séparées par des tabulations
function htmlText(h, base) {
  const links = [];
  h.replace(/href="([^"]*\/pronostics-PMU\/[^"#]*)"/g, (m, l) => { links.push(l.indexOf("http") === 0 ? l : "https://www.canalturf.com" + (l[0] === "/" ? "" : "/") + l); return m; });
  let t = h.replace(/<(script|style|noscript|svg)[\s\S]*?<\/\1>/gi, " ")
    .replace(/<\/(td|th)>/gi, "\t").replace(/<(td|th)[^>]*>/gi, "")
    .replace(/<br\s*\/?>/gi, " ")
    .replace(/<\/?(div|p|tr|li|ul|ol|h[1-6]|table|tbody|thead|section|article|header|footer|dl|dt|dd)[^>]*>/gi, "\n")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&#39;|&rsquo;/g, "'").replace(/&eacute;/g, "é").replace(/&egrave;/g, "è").replace(/&#(\d+);/g, (m, n) => String.fromCharCode(+n));
  // une ligne de tableau = cellules jointes par tabulation, sans retour à la ligne parasite à l'intérieur
  t = t.split("\n").map(l => l.replace(/ +/g, " ").replace(/ *\t */g, "\t").trim()).filter(Boolean).join("\n");
  return { txt: t, links: links, url: base };
}
function numsIn(block) { // numéros en début de ligne suivis d'un nom en majuscules, dans l'ordre
  const out = [];
  for (const l of block.split("\n")) { const m = l.match(/^(\d{1,2})\s*\t?\s*[A-Z'’ .-]{3,}/); if (m && out.indexOf(+m[1]) < 0) out.push(+m[1]); }
  return out;
}
function between(txt, a, bs) {
  const i = txt.search(a); if (i < 0) return "";
  let j = txt.length;
  for (const b of bs) { const k = txt.slice(i + 1).search(b); if (k >= 0 && i + 1 + k < j) j = i + 1 + k; }
  return txt.slice(i, j);
}
function parseCanal(d) {
  const T = d.txt, m = T.match(/R\S{1,3}union\s*(\d+)\s*[-–]?\s*Course\s*(\d+)/i);
  if (!m) return null;
  const r = { R: +m[1], C: +m[2], cz: {}, pr: {} };
  // tableau des partants : … ; matin ; évolution % ; PMU direct ; ZEturf ; bet365
  for (const l of T.split("\n")) {
    const c = l.split("\t").map(x => x.trim());
    const ip = c.findIndex(x => /^[+-]?\d+\s?%$/.test(x));
    if (ip > 0 && /^\d{1,2}$/.test(c[0]) && c[ip + 2] && /^\d+([.,]\d+)?$/.test(c[ip + 2])) r.cz[+c[0]] = c[ip + 2].replace(",", ".");
  }
  const ct = numsIn(between(T, /La s\S{1,3}lection de /i, [/Synth\S{1,3}se/i, /pronostic ZEturf/i]));
  const zt = numsIn(between(T, /La s\S{1,3}lection ZEturf/i, [/ICI on Parie/i, /Les courses hippiques/i, /D\S{1,3}tail des/i]));
  ct.forEach((n, i) => { r.pr[n] = (r.pr[n] ? r.pr[n] + "|" : "") + "Canalturf:" + (i + 1); });
  zt.forEach((n, i) => { r.pr[n] = (r.pr[n] ? r.pr[n] + "|" : "") + "Zeturf:" + (i + 1); });
  r.nct = ct.length; r.nzt = zt.length; r.ncz = Object.keys(r.cz).length;
  return r;
}
const RE_CAN = /https?:\/\/(www\.)?canalturf\.com\/(pronostics-PMU\/[^\s]+|courses_liste_pronostics\.php[^\s]*)/g;
async function canalPage(u) {
  const rq = new Request(u); rq.timeoutInterval = 20;
  rq.headers = { "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1" };
  return htmlText(await rq.loadString(), u);
}
// liens = page de liste Canalturf (toutes les courses du jour) et/ou liens de course (toute la réunion est suivie).
// jour = AAAA-MM-JJ ; voulues = numéros des réunions à lire (vide = toutes).
async function canalturf(liens, notes, jour, voulues) {
  const CAN = {}, vus = {}, groupes = {}; // groupes : une réunion Canalturf (date/hippodrome) -> liens de ses courses
  const RE_C = /^(.*\/pronostics-PMU\/(\d{4}-\d{2}-\d{2})\/[^/]+\/)\d+_[^/]+\.html$/;
  const ajoute = (l, force) => {
    const m = l.match(RE_C); if (!m) return;
    if (!force && !groupes[m[1]] && m[2] !== jour) return;
    const g = groupes[m[1]] = groupes[m[1]] || [];
    if (g.indexOf(l) < 0) g.push(l);
  };
  for (const u of liens) {
    if (/courses_liste_pronostics/.test(u)) {
      try {
        const d = await canalPage(u), n0 = Object.keys(groupes).length;
        for (const l of d.links) if ((l.match(RE_C) || [])[2] === jour) ajoute(l, true);
        if (Object.keys(groupes).length === n0) notes.push("Canalturf : aucune course du " + jour + " dans la page de liste");
      } catch (e) { notes.push("Canalturf liste : " + e.message); }
    } else ajoute(u.split("#")[0], true);
  }
  let n = 0;
  for (const pre of Object.keys(groupes)) {
    const g = groupes[pre];
    for (let i = 0; i < g.length && n < 90; i++) {
      const u = g[i]; if (vus[u]) continue; vus[u] = 1; n++;
      try {
        const d = await canalPage(u);
        console.log("Canalturf lu : " + u.slice(-50));
        const r = parseCanal(d);
        if (!r) { notes.push("Canalturf : course non reconnue " + u.slice(-40)); if (i === 0 && voulues.length) break; continue; }
        if (voulues.length && voulues.indexOf(r.R) < 0) break; // réunion non demandée (ou étrangère) : on passe à la suivante
        CAN["R" + r.R + "C" + r.C] = r;
        if (!r.nct && !r.nzt) notes.push("Canalturf R" + r.R + "C" + r.C + " : pronos non trouvés");
        for (const l of d.links) if (l.indexOf(pre) === 0) ajoute(l, true); // autres courses de la même réunion
      } catch (e) { notes.push("Canalturf : " + e.message); }
    }
  }
  return CAN;
}

const a = new Alert();
a.title = "Blocs # PMU du matin";
a.message = "Date (JJMMAAAA) et réunions (ex. 1,2,4). Vide = toutes les réunions FR.\nLa fenêtre suivante demande les liens Canalturf (facultatif).";
a.addTextField("date", d8(new Date()));
a.addTextField("réunions", "");
a.addAction("OK"); a.addCancelAction("Annuler");
if (await a.present() < 0) Script.complete();
const D = a.textFieldValue(0).trim();
const keep = a.textFieldValue(1).split(/[\s,;]+/).filter(Boolean).map(s => parseInt(s.replace(/\D/g, ""), 10)).filter(n => n > 0);

const prog = await get(API + D + Q);
const reunions = (prog.programme || prog).reunions || [];
const blocs = [], notes = [];
// lien Canalturf : 2e fenêtre, pré-remplie avec la page de liste (ou avec les liens Canalturf du presse-papiers)
const jourCan = D.slice(4) + "-" + D.slice(2, 4) + "-" + D.slice(0, 2);
const voulues = reunions.filter(r => !(r.pays && r.pays.code) || r.pays.code === "FRA").map(r => r.numOfficiel || r.numReunion).filter(n => !keep.length || keep.indexOf(n) >= 0);
const a2 = new Alert();
a2.title = "Presse Canalturf (facultatif)";
a2.message = "Laisse le lien de la page de liste : toutes les courses des réunions demandées sont lues. Tu peux aussi coller des liens de course. Vide = pas de presse Canalturf.";
a2.addTextField("https://www.canalturf.com/…", ((Pasteboard.paste() || "").match(RE_CAN) || ["https://www.canalturf.com/courses_liste_pronostics.php"]).join(" "));
a2.addAction("OK");
await a2.present();
const liens = (a2.textFieldValue(0) || "").match(RE_CAN) || [];
const CAN = liens.length ? await canalturf(liens, notes, jourCan, voulues) : {};
if (liens.length) notes.push("Canalturf : " + Object.keys(CAN).length + " course(s) lue(s)");
let champs = "";

for (const r of reunions) {
  const pays = (r.pays && r.pays.code) || "";
  if (pays && pays !== "FRA") continue;
  const R = r.numOfficiel || r.numReunion;
  if (keep.length && keep.indexOf(R) < 0) continue;
  const hipPmu = (r.hippodrome && (r.hippodrome.libelleCourt || r.hippodrome.libelleLong)) || "";
  const hp = findHip(hipPmu);
  let M = ["", "", "", ""];
  if (hp) { try { M = await meteo(hp, D); } catch (e) { notes.push("R" + R + " : météo indisponible"); } }
  else notes.push("R" + R + " " + hipPmu + " : hippodrome inconnu de la grille, pas de météo");
  for (const c of r.courses || []) {
    const code = "R" + R + "C" + c.numOrdre + "_" + ymd(D);
    try {
      const pj = await get(API_P + D + "/R" + R + "/C" + c.numOrdre + "/participants" + Q);
      const P = pj.participants || [];
      let PF = {};
      try { PF = perfs(await get(API_P + D + "/R" + R + "/C" + c.numOrdre + "/performances-detaillees/pretty" + Q), hipPmu, c, D); }
      catch (e) { notes.push(code + " : dernières courses indisponibles"); }
      if (!champs && P[0]) champs = Object.keys(P[0]).join(", ");
      const dist = c.distance || "";
      const pen = c.penetrometre && c.penetrometre.valeurMesure != null ? String(c.penetrometre.valeurMesure).replace(",", ".") : "";
      const hd = c.heureDepart ? new Date(c.heureDepart) : null; // 12/11 : heure de départ (heure de Paris du téléphone), 12e champ de l'en-tête
      const dep = hd ? String(hd.getHours()).padStart(2, "0") + ":" + String(hd.getMinutes()).padStart(2, "0") : "";
      const head = "#" + [code, clean(c.libelle), hp ? hp[0] : clean(hipPmu), dist, typeOf(c), M[0], M[1], M[2], M[3], terrain(c), pen, dep, c.montantPrix || ""].join(";");
      const rows = P.map(p => {
        const np = /NON_PARTANT/i.test(String(p.statut || "")) || p.estNonPartant;
        const cote = p.dernierRapportDirect && p.dernierRapportDirect.rapport || (p.dernierRapportReference && p.dernierRapportReference.rapport) || "";
        const poids = p.handicapPoids ? p.handicapPoids / 10 : (p.poidsConditionMonte ? p.poidsConditionMonte / 10 : "");
        const gains = p.gainsParticipant && p.gainsParticipant.gainsCarriere != null ? Math.round(p.gainsParticipant.gainsCarriere / 100) : "";
        const recul = p.handicapDistance && dist ? p.handicapDistance - dist : "";
        const oeil = /SANS/i.test(String(p.oeilleres || "")) ? "" : (p.oeilleres ? "O" : "");
        const q = new Array(26).fill("");
        q[0] = p.numPmu; q[1] = clean(p.nom); q[2] = clean(p.driver || p.jockey); q[3] = cote; q[4] = clean(p.musique);
        q[8] = clean(p.entraineur); q[10] = p.placeCorde || ""; q[15] = p.handicapValeur || ""; q[16] = ferr(p.deferre);
        q[18] = poids; q[20] = oeil; q[21] = p.age || ""; q[22] = String(p.sexe || "").slice(0, 1); q[23] = gains; q[24] = recul;
        const cn = CAN["R" + R + "C" + c.numOrdre];
        if (cn) q[5] = cn.pr[p.numPmu] || ""; // cote Zeturf (cn.cz) désactivée le 26/10 : mauvaise colonne lue, à revoir
        if (PF[p.numPmu]) q[25] = PF[p.numPmu];
        if (np) q[19] = "NP";
        return q.join(";");
      });
      blocs.push(head + "\n" + rows.join("\n"));
    } catch (e) { notes.push(code + " : erreur " + e.message); }
  }
}

if (champs) notes.push("Champs PMU (contrôle) : " + champs);
const txt = blocs.join("\n");
Pasteboard.copy(txt);
const b = new Alert();
b.title = blocs.length + " bloc(s) copié(s)";
b.message = (notes.length ? "⚠️ " + notes.join("\n") + "\n\n" : "") + txt.slice(0, 1200);
b.addAction("OK");
await b.present();
Script.complete();