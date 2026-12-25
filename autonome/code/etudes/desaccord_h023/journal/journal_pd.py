# Journal horodaté AVANT DÉPART du test figé « Placé désaccord » (traçabilité seule, accord Salut 25/12).
# Ne change ni la règle figée, ni la sélection officielle (suivi_place_desaccord.py), ni le bilan 22h52.
# Lancé sur GitHub Actions juste après chaque relevé cloud (10 min). Lit seulement le relevé du jour et la v8 du matin.
# Pour chaque course qui part dans 10 à 60 min : sélection provisoire selon la règle figée, ligne JSON chaînée par SHA-256.
# Usage : python3 journal_pd.py <fichier pronos_v8 du jour> <sortie journal .jsonl> [AAAAMMJJ]
import sys, json, time, hashlib, datetime as dt, zoneinfo, os
V8F, OUT = sys.argv[1], sys.argv[2]
J = sys.argv[3] if len(sys.argv) > 3 else dt.datetime.now(zoneinfo.ZoneInfo('Europe/Paris')).strftime('%Y%m%d')
CL = json.load(open(f'/mnt/project-files/collecte/cloud/{J}.json'))['courses']
V8 = json.load(open(V8F))
VERSION = dict(regle='suivi_place_desaccord.py sha256 8d5e4f0e07b2fd4e…', journal=hashlib.sha256(open(__file__, 'rb').read()).hexdigest()[:16],
               v8=hashlib.sha256(open(V8F, 'rb').read()).hexdigest())
prev = '0' * 64
if os.path.exists(OUT):
    L = [l for l in open(OUT) if l.strip()]
    if L: prev = json.loads(L[-1])['sha256']
now = time.time() * 1000; n = 0
for code, ch in V8.items():
    x = CL.get(f'{code}_{J}')
    if not x or not x.get('cotes'): continue
    dep = x['course']['heureDepart']; sn = x['cotes'][-1]
    ts = dt.datetime.fromisoformat(sn['t'].replace('Z', '+00:00')).timestamp() * 1000
    if not (10 * 60000 <= dep - ts < 60 * 60000) or now - ts > 15 * 60000: continue   # relevé frais, course pas encore partie
    cote = {int(k): v for k, v in sn['c'].items() if isinstance(v, (int, float)) and v}
    nums = [p['numPmu'] for p in x.get('partants', []) if p.get('statut') == 'PARTANT' and str(p['numPmu']) in ch and p['numPmu'] in cote]
    e = dict(jour=J, course=code, depart_prevu=dt.datetime.fromtimestamp(dep / 1000, dt.timezone.utc).isoformat(),
             releve=sn['t'], capture=dt.datetime.now(dt.timezone.utc).isoformat(), version=VERSION, nb_partants=len(nums), selection=[])
    if len(nums) >= 8:
        r8 = {m: i + 1 for i, m in enumerate(sorted(nums, key=lambda m: -ch[str(m)][1]))}
        rc = {m: i + 1 for i, m in enumerate(sorted(nums, key=lambda m: cote[m]))}
        e['classement'] = {str(m): [r8[m], cote[m], rc[m]] for m in nums}   # num : [rang v8, cote, rang cote]
        e['selection'] = [m for m in nums if r8[m] <= 4 and cote[m] > 15 and rc[m] >= r8[m] + 3]
    e['prev'] = prev
    e['sha256'] = prev = hashlib.sha256((prev + json.dumps(e, sort_keys=True, ensure_ascii=False)).encode()).hexdigest()
    with open(OUT, 'a') as f: f.write(json.dumps(e, ensure_ascii=False) + '\n')
    print('JOURNAL_PD', code, 'sélection', e['selection'], 'sha256', e['sha256'])   # visible dans le journal GitHub Actions (horodatage externe)
    n += 1
print(f'JOURNAL_PD {J} : {n} course(s) notée(s)')
