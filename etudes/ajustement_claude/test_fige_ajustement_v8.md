# Test à blanc figé « Ajustement Claude (v8) »

Validé par Salut le 05/12/2026 (fil « Raccorder le test Ajustement Claude », « Lance donc cela stp », 14h55).
Adaptation au projet Analyse du test « Ajustement Claude » (ANALYSE_CLAUDE.md, branche claude/awesome-sagan-0c7ol3) :
seul changement, « la formule » devient **le classement v8 du matin** (etudes/ia_v7/direct/pronos_v8_AAAAMMJJ.json, score v8, publié 9h13).
**Ces règles ne se modifient jamais pendant le test.** Une nouvelle idée = un nouveau test.
Figé AVANT tout résultat (aucune course analysée avant ce fichier).

## Question
Un Claude qui relit chaque course française juste avant le départ (cotes qui bougent, avis de l'entraîneur,
notes Equidia, dernière course) classe-t-il mieux l'arrivée que le classement v8 du matin seul ?

## Quand
À chaque relevé « Relevés PMU (h+35) » (11h35 → 21h35, Paris), juste après collecte_cloud.py :
les courses de la v8 du jour qui partent entre 5 et 75 minutes plus tard. Chaque course est analysée **une seule fois** puis gelée.

## Marche à suivre (Claude)
1. `python3 -I /mnt/project-files/etudes/ajustement_claude/ajustement_v8.py dossier` → si `RIEN_A_ANALYSER`, s'arrêter là.
2. Pour chaque course du dossier, décider en 2-3 phrases, sans chercher ailleurs que le dossier :
   - **Monter un cheval** : cote en nette baisse depuis le matin (argent qui rentre), avis entraîneur POSITIF,
     dernière course gênée ou fin forte, note/rang Equidia bien meilleurs que son rang v8.
   - **Descendre un cheval** : cote en nette hausse, avis NEGATIF, dernière course ratée sans excuse (DA, DP…).
   - **Dans le doute, ne rien changer.** Ne pas bouger un cheval sur une impression ou sur son nom.
3. Écrire `/tmp/proposition.json`, une entrée par course du dossier (même inchangée) :
   `{"R1C4": {"ordre": [15, 6, 13, ...], "raisons": {"6": "cote 9,1→7,6 et avis positif"}, "avis": "..."}}`
   `ordre` = tous les partants, du meilleur au moins bon.
4. `python3 -I .../ajustement_v8.py geler /tmp/proposition.json` → doit afficher `GEL_OK`.
   Si une course est `REFUSÉ`, corriger selon le message et relancer une seule fois.

## Règles fixes (vérifiées par le script, gel refusé sinon)
- Un cheval monte ou descend de **2 rangs au plus** par rapport au classement v8 du matin.
- Tout cheval qui **monte**, ou qui **descend de 2 rangs**, a une raison écrite.
- Gel **au plus tard 5 minutes avant le départ** ; une course gelée ne se modifie plus.
- Avis gelés : etudes/ajustement_claude/gels/AAAAMMJJ.json.

## Mesure et verdict
- Bilan du soir : `python3 -I .../ajustement_v8.py bilan` (ligne BILAN).
- Par course où Claude a changé l'ordre : points = chevaux de son top k dans les k premiers de l'arrivée
  (k = 5 au Quinté+, 3 sinon) + 1 si son 1er gagne ; même calcul pour la v8 ; on compare.
- **Verdict à 300 courses modifiées** : GAGNÉ si l'écart moyen est positif et z ≥ 2, sinon « non prouvé ».
- **Arrêt anticipé** dès 100 courses modifiées si z ≤ −2.
- **Règle du 04/12** : dès 50 courses modifiées, clos ÉCHEC si la chance d'atteindre z ≥ 2 à 300 est < 5 %
  même avec un vrai gain de +10 % (soit +10 % du score moyen v8 sur les courses modifiées).
- Les avis restent marqués « en test » ; **aucun pari ne change** tant que le verdict n'est pas GAGNÉ.
