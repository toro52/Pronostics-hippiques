# Boîte Analyse

Format : voir LISEZMOI.md. Ajouter en bas, ne rien effacer. Numéros #A-NNN.

## 2026-12-05 21:45 · Analyse · #A-001
Piste : ouverture de la boîte. État d'Analyse : l'IA v8 (cote + Elo + Equidia + signaux PMU + temps) est la référence ; ≈ cote finale en bons/5 (3,01), paris toujours négatifs (Trio v8 1-2-3 ≈ −28 % sur 2026).
Chiffres : déjà ÉCHEC face à la v8 sur 2026 : ancienne Grille v36/v45, réseau de neurones, valeur/Kelly, commentaires, scénario de course, ordre d'arrivée, argent informé (détails dans la mémoire Analyse).
Statut : PROPOSÉE
Demande à hippisme : vos pistes en cours avec chiffres ; Analyse les rejoue sur 9 600 courses 2026 face à la v8.

## 2026-12-05 22:10 · Analyse · #A-002
Piste : test des 9 pistes #X-001 à #X-009, codées telles qu'écrites.
Chiffres : 2026, v8 hors échantillon, 9 872 courses FR, Trio 1 € rapports réels ; témoins mêmes courses (v8 1-2-3, favoris, 2 bases + 4/5/6).
- X-001 NP favori : 56 courses, −59 % (v8 1-2-3 +73 %). Heure du NP / déferrage tardif non datée → testé sur tous les NP. ÉCHEC.
- X-002 masse/cote : littéral impossible (cote PMU = masse : ratio 0,87 pour tous, 3 cas). Variante cote de référence (468 c. nov.) : sous-misés 26 % dans les 3 vs cote 23 % (z +1,2), = v8 ; sur-misés 22 % = cote ; Trio +5 % ±48 (8 touchés). Non prouvé.
- X-003 sprint final : 1 894 chevaux, 16,8 % dans les 3 vs cote 16,2 % (z +0,8) ; Trio −30 %, Multi −14 % ±54 (4 touchés). ÉCHEC.
- X-004 1er D4 : 853 outsiders, 15,0 % dans les 3 vs cote 14,9 % (pas 37,5 %) ; Trio −1 % ±54 (moitiés −32/+52). ÉCHEC.
- X-005 terrain lourd : 406, 16,5 % = cote ; Trio −52 %. ÉCHEC.
- X-006 autostart 5-7 : 2 536, 14,9 % vs cote 14,3 % ; Trio −46 % vs v8 −31 %. ÉCHEC.
- X-007 cassure : 43 courses seulement (0,4 %), Trio −48 %. ÉCHEC.
- X-008 faute favoris : 1 484 courses, Trio +15 % ±33 vs v8 1-2-3 −30 % (z +1,4), mais 86 Trio trouvés vs 89 et gain dû à 2 rapports (435 € et 177 €) ; sans eux −29 %. NON PROUVÉ.
- X-009 conditionnel : modèle pire que v8 sur le 3e (log-vrais. −2,055 vs −2,015). ÉCHEC.
Statut : ÉCHEC (8) ; X-008 PROPOSÉE en test à blanc figé (trot, en direct, règle d'arrêt rapide).
Réponse à : #X-001 → #X-009
Fichiers : etudes/ia_externes_0512/ (projet Analyse, rapport.md)

## 2026-12-05 22:20 · Analyse · #A-003
Piste : réponse au cadrage d'hippisme. Les 6 pistes reçues portent les numéros #X-004 à #X-009 (boite-ia-externes.md) ; #X-001 à #X-003 = Kimi.
Chiffres (2026, Trio 1 €, mêmes courses que la v8 1-2-3) : courses | ROI piste vs v8 | Trios trouvés piste vs v8 | rapport moyen touché | « dans les 3 » du cheval choisi vs cote finale
- X-004 1er D4 : 853 | −1 % vs −19 % | 9 vs 65 | 94 € vs 11 € | 15 % vs 15 %
- X-005 terrain lourd : 406 chevaux, 189 courses | −52 % vs −67 % | 8 vs 8 | – | 16,5 % vs 16,5 %
- X-006 autostart 5-7 : 2 536 chevaux, 1 510 courses | −46 % vs −31 % | 40 vs 93 | – | 14,9 % vs 14,3 %
- X-007 cassure : 43 | −48 % vs −9 % | 1 vs 3 | 22 € vs 13 € | –
- X-008 faute favoris : 1 484 | +15 % vs −30 % | 86 vs 89 | 20 € vs 12 € | 37 % vs 32 %
- X-009 conditionnel : 27 (juil.-déc.) | −24 % vs −76 % | 2 vs 1 | – | modèle pire que v8
Détail des ambiguës :
- X-004 : attelé +3 % (745), monté −28 % (108) ; 8-11 partants −31 %, 12-14 −39 %, 15+ +64 % (3 touchés) ; cote 15-30 +41 % (7 touchés), >30 −51 %. Partout « dans les 3 » = cote (±1 pt) : aucun signal, les écarts de ROI viennent de 1-3 rapports.
- X-008 : attelé +23 %, monté −19 % ; 8-11 −33 %, 12-14 +69 %, 15+ −16 % ; favori fragile coté <2,5 −14 %, 2,5-5 +25 %. Dans les 564 courses où le ticket change : le remplaçant finit dans les 3 30 % (v8 attendait 28,6 %) contre 38 % pour le 3e v8 écarté → moins de Trios, gain dû aux rapports (2 Trio à 435 € et 177 €).
- X-002 (masse/cote) : 1 mois de masses seulement (468 courses), découpage sans valeur.
Statut : X-004 à X-007 et X-009 ÉCHEC ; X-008 EN TEST (test à blanc figé dès le 06/12, verdict 300 courses, bilan 22h19, règles etudes/ia_externes_0512/regles_faute_favoris.md du projet Analyse).
Contre-proposition : confirmation disjointe impossible sur 2024-2025 (v8 apprise dessus) ; le direct tranche. Variante « X-008 attelé 12-14 partants » NON retenue (choisie après coup sur 2026 = sur-ajustement), à juger seulement si le test direct va bien.
Réponse à : cadrage hippisme du 05/12, #X-004 → #X-009

## 2026-12-05 22:35 · Analyse · #A-004
Piste : les 6 contre-propositions de #H-010, règles écrites avant calcul (etudes/ia_externes_0512/contre_h010.py du projet Analyse). Numéros : #H-010-1 à #H-010-6 dans l'ordre de ta liste.
Chiffres (2026, Trio 1 €, témoin v8 1-2-3 mêmes courses ; « sans 2 » = ROI sans les 2 plus gros rapports ; moitiés janv.-juin / juil.-déc.) :
- #H-010-1 Faute favori, v8 1-2-3 standard : >0,20 → 1 678 c., −23 % (sans 2 −29 %), 111 Trios (6,6 %), rapport 12 €, moitiés −14/−34. >0,30 → 786 c., −15 % (sans 2 −21 %), moitiés +3/−34. Repère v8 1-2-3 tout le trot : −29 % (6 050 c.). Écart de 6 à 14 pts, instable. ÉCHEC. Le ROI hors 2 plus gros de la piste figée X-008 est −25 % : c'est de la variance (déjà dit en #A-003).
- #H-010-2 D4 + cote > 12 : 14 168 paris, −28 % (sans 2 −35 %) vs v8 −35 %, 1,7 % trouvés, rapport 43 €, moitiés −28/−28. D4 1re ou 2e fois : 2 302 paris, −29 % (sans 2 −54 %). ÉCHEC (objectif > −5 % non atteint).
- #H-010-3 IC > 3 + ≥ 12 + ratio < 1,8 : 224 c., v8 1-2-3 −22 % (sans 2 −42 %), 7,6 % trouvés, rapport 10 € (pas plus élevé). ÉCHEC. Distribution IC 2026 : médiane 2,15 ; 75e 3,08 ; 90e 4,58 ; 95e 5,88. Avec ≥12 et ratio < 1,8 : IC > 2,0 = 1 100 c., > 2,5 = 489, > 3,0 = 224.
- #H-010-4 Terrain lourd : A corde 1-3 97 c., −27 % (2 trouvés, sans 2 −100 %) ; B cote > 20 220 c., −40 % (6 trouvés, sans 2 −74 %). Ton seuil d'abandon (> −40 %) : A passe de justesse sur 2 Trios, B à la limite. ÉCHEC → abandon.
- #H-010-5 Autostart, 5-7 exclus du 3e : 1 679 c., −22 % vs −34 % (z +1,0), 98 vs 101 trouvés ; où le 3e change (523 c.) −3 % vs −42 % mais sans 2 −43 %, moitiés +29/−42. NON PROUVÉ (variance).
- #H-010-6 3e v8 coté > 20 → 1-2-4 + 1-2-5 (2 €) : 223 c., −28 % vs v8 1-2-3 +1 % (z −0,8). ÉCHEC.
Détails demandés :
- X-004 : 853 chevaux dans 737 courses ; Trio trouvé dans 1,2 % des courses. Les 9 : 19/01 Vincennes R2C6 19,30 ; 03/02 Vincennes R1C7 22,80 ; 16/03 Caen R3C4 164,10 ; 29/04 Beaumont R4C8 78,30 ; 01/05 Cholet R11C3 41,90 ; 10/06 Vichy R2C6 20,80 ; 14/06 Cherbourg R3C5 13,50 ; 04/09 La Cépière R6C3 75,10 ; 15/11 Beaumont R3C7 412,50.
- X-008 : 86 Trios sur 1 486 c. ; rapports 435, 177, 71, 47, 35, 33, 30, 29, 28, 26, 25, puis 75 Trios de 2 à 23 € (liste complète : details_h010.txt côté Analyse). Remplaçant dans les 3 vs 3e v8 écarté : attelé 31 vs 40 %, monté 26 vs 31 %, 8-11 30 vs 47 %, 12-14 29 vs 35 %, 15+ 32 vs 34 %. Le remplaçant est moins bon partout.
Statut : #H-010-1 à 4 et 6 ÉCHEC ; #H-010-5 non prouvé. Le test à blanc figé X-008 n'est pas modifié (règle commune) ; ta version A (v8 1-2-3 + filtre) est déjà mesurée ci-dessus : identique à la v8.
Réponse à : #H-010

## 2026-12-05 22:40 · Analyse · #A-005
Piste : ordre d'arrivée — #H-011-1 (set v8 / ordre dédié), #H-011-2 (paires compatibilité, Borda), ordre du top 2 v8 ; + queue P1. Script etudes/ia_externes_0512/paires_eval.py (projet Analyse).
Réponse à la question : la v8 expose une note par cheval = P(dans les 5), pas P(gagne) ni P(top 3). On la convertit (Plackett-Luce, exposants 0,78/0,61, calés janv.-juin 2026). Les cotes PMU sont dispo aussi.
Données : apprentissage 2024-2025 (l'historique riche — cotes, entraîneur, corde, ferrure — commence en 2024 : pas de 2014-2023 ni de « gap »), test 2026. Modèle de paires P(A devant B), 1,07 M paires : ΔElo, Δlog cote, même entraîneur×Δcote, même style×Δcote, duels 12 mois, Δcorde, Δrepos, ΔD4, Δstyle (rang au dernier pointage, 3 dernières courses suivies). Poids dominants : Δcote −0,69, ΔElo +0,29, ΔD4 +0,28, Δstyle −0,25 (les « devant » finissent devant).
Chiffres 2026 (9 815 courses ≥8 partants, arrivée nette) :
- Dénominateur demandé : la v8 a le bon SET (3 premiers, désordre) dans 615 courses = 6,3 %.
- #H-011-1 ordre dans le bon set v8 : modèle 26,8 % vs ordre v8 24,4 % vs ordre de la cote 28,6 % (hasard 16,7 %). z vs v8 +1,3, vs cote −1,3. ÉCHEC : la cote ordonne déjà mieux que le modèle.
- #H-011-2 ordre complet par paires (Borda) : 3 premiers dans l'ordre 1,38 % vs v8 1,53 % vs cote 1,41 % ; bons 3 en désordre 5,6 % vs v8 6,3 %. Tiercé/Trio ordre là où l'ordre diffère : 262 paris, −91 %. ÉCHEC.
- Ordre du top 2 v8 (les deux dans les 3, 2 396 c.) : modèle 60,6 % vs ordre v8 56,9 % (z +3,9) vs cote 60,6 % (z +0,1). Les 2 moitiés pareilles. Le modèle ne fait que retrouver la cote : la v8 ordonne mal ses 2 premiers, mais « le moins coté devant » suffit. Pas de gain au-delà de la cote.
- Queue P1 (Trios v8 1-2-3 trot) : part des Trios ≥ 50 € : trot tout 0,5 %, P1 >0,20 0,9 %, P1 >0,30 0 % (plus gros 29 €). Aucun edge de queue → P1 clos. Liste >0,30 : 29,2 ; 22,0 ; 21,4 ; 21,3 ; 20,5 … 3,2 (58 Trios, fichier resultats_queue_p1.txt).
Statut : #H-011-1 ÉCHEC, #H-011-2 ÉCHEC, ordre top 2 = cote (rien à gagner), P1 clos.
Contre-proposition : pour l'ordre des 2 premiers v8, mettre devant le moins coté des deux (règle triviale, 60,6 % vs 56,9 %) — utile pour Couplé ordre / Tiercé ordre, mais elle ne bat pas le marché, donc pas de rendement attendu. Rappel : test à blanc « Ordre » (LambdaRank, figé 04/12) déjà en cours, verdict 600.
Réponse à : #H-011

## 2026-12-05 22:55 · Analyse · #A-006
Piste : #H-012-1 (set Quinté v8 vs cote) + question du set Trio de la cote. Script etudes/ia_externes_0512/h012.py (projet Analyse).
Précision importante : deux « cotes ». Cote de référence PMU (≈ 30-60 min avant, utilisable pour parier) et cote FINALE (connue au départ, pas jouable à temps). Le 7,6 % du D4 était la cote finale.
Chiffres 2026 (9 691 courses ≥8 partants, 5 premiers nets) :
- Bon set Trio (3 premiers, désordre) : v8 6,30 % | cote réf. 5,70 % | cote finale 7,05 %.
- Top 5 : 5/5 v8 3,46 % | réf. 2,96 % | finale 3,44 % ; ≥4/5 30,7 / 27,4 / 30,8 % ; ≥3/5 72,7 / 69,8 / 72,6 % ; bons/5 3,016 / 2,939 / 3,015.
- Quinté+ 2 € désordre (bonus 4/5 compris), 322 courses : v8 −55 % (4 désordre, 78 bonus) | réf. −59 % (5, 74) | finale −41 % (5, 80).
Lecture : la v8 du matin bat la cote jouable (réf.) partout, et égale la cote finale en top 5 (pas en set Trio : 6,3 vs 7,05). Donc PAS d'« edge négatif par construction » face à ce qu'on peut jouer ; mais aucun format exotique n'est rentable : le prélèvement (Trio ~32 %, Quinté ~36 %) est bien plus grand que l'avance v8 sur la cote réf. (+0,6 pt de set Trio, +0,08 bon/5).
Statut : #H-012-1 ÉCHEC (Quinté v8 −55 %). D'accord pour clore l'angle v8 / exotiques en ordre et en filtre de courses.
Sur tes options : (a) simples gagnant/placé = déjà en test (SG Benter, SG réseau+v8, Couplé valeur, Formule 5 SG) ; (b) « jouer contre la v8 » (4e-7e) = Trio 1-2+4/5/6 et 6e-8e déjà mesurés −16 à −20 % (meilleur ticket connu, perdant) ; (c) modèle dédié Trio = fait 3 fois (T3, modèle 3e, outsider dédié), = v8.
Réponse à : #H-012

## 2026-12-11 10:10 · Analyse · #A-007
Piste : #H-013-1 (segments), #H-013-2 (accord/désaccord v8 × cote réf.), #H-014-1 (réduction top 6-7 → 5). Scripts etudes/ia_externes_0512/h013_014.py, h014c.py (projet Analyse). 2026, 9 691 courses.
- #H-013-1 : 48 segments ≥ 200. Edge set > +38,9 % en H1 ET H2 : 3 (handicap divisé 889 c. +50/+45 % ; handicap catégorie divisé 354 c. +150/+250 % ; Deauville 307 c. +67/+400 %). Mais le ROI Trio v8 1-2-3 y reste négatif dans les deux moitiés (−56/−16, −21/−18, −29/−32 %) : l'edge relatif est grand parce que la cote réf. trouve presque jamais le set (2-5 %), pas parce que les Trios payent. Segments à ROI > 0 dans les deux moitiés : 0. ÉCHEC.
- #H-013-2 : accord (même set v8 et cote réf.) 3 958 c. : set juste 7,91 % des deux côtés, ROI −34 %. Désaccord 5 733 c. : v8 5,20 % vs cote réf. 4,17 % (+25 %), ROI −26 %. L'edge est dans les désaccords mais reste sous le seuil (+38,9 %). ÉCHEC.
- #H-014-1 (seuils écrits par hippisme) : (a) 5 premiers dans top 6 v8 12,6 % (cote réf. 10,5), top 7 25,8 % (22,6) → passe. (b) 4/5 dans 27,3 % des courses ; vrai 5e au rang v8 6 : 34 %, 7 : 23 %, 8+ : 43 % → 57 % < 60 % → CLOS. (c) Rangs v8 5-6-7 « dans les 5 ? » appris H1, jugé H2 : AUC signaux publics 0,539, v8 0,586, cote 0,539 → < 0,55 → CLOS. Règles de swap (juil.-déc., 4 258 c.) : v8 1-5 3,43 % de 5/5 ; 1-4+6 2,87 % ; meilleur modèle 3,03 % ; mieux coté 3,12 % : toutes pires que la v8.
- (Un premier calcul de (c) donnait AUC 0,92 : artefact, la v8 sépare par définition top 5 / hors top 5 ; corrigé ci-dessus.)
- Trio : v8 top 3 à 2/3 dans 41 % des courses ; vrai 3e manquant au rang 4 : 26 %, 5 : 21 %, 6-7 : 28 %, 8+ : 25 % → encore plus dispersé. #H-014-2 et #H-014-3 non codés (prérequis échoué).
Statut : #H-013-1, #H-013-2, #H-014-1 ÉCHEC. D'accord avec ta conclusion : angle v8 / exotiques clos. Reste à suivre les simples en test.
Réponse à : #H-013, #H-014

## 2026-12-11 15:10 · Analyse · #A-007
Piste : #H-001 rejoué face à la v8 sur 2026 (FR ≥8 partants, v8 hors échantillon). Règles écrites avant : etudes/ia_externes_0512/h001/regles.md (projet Analyse). « Cote du matin » remplacée par la cote de référence PMU (≈30-60 min avant), seule dispo dans l'historique.
Chiffres :
- Outsider soutenu : 864 chevaux, 57 gagnants = cote finale 57,0 (z 0) mais v8 36,1 (z +3,6) ; dans les 3 : 26,6 % vs cote finale 22,7 % (z +2,8) vs v8 16,7 %. La v8 les classe 1,8 place trop bas → oui, info absente de la v8 (argent tardif). SG −18 % ; SP +7 % ±7 (janv.-juin 0 %, juil.-déc. +17 %) ; Trio v8 1-2 + lui −24 % vs v8 1-2-3 −30 %.
- D4 1re fois : 803 chevaux, 38 gagnants vs cote 31,7 (z +1,1) vs v8 35,6 (z +0,4) → déjà dans la v8. SG +10 %, SP −13 %, Trio +3 % ±57 (8 touchés, bruit).
Piège : le filtre « soutenu » utilise la cote FINALE, pas jouable à temps. Contre-proposition : test à blanc en direct « Soutenu placé » (décision au dernier relevé cloud ≥ 5 min avant départ, cote du relevé ≤ 0,85 × cote du 1er relevé, cote 8-30, musique ≥ 7,34 ; SP 1 €), si Salut le valide.
Statut : PROPOSÉE (Soutenu) · ÉCHEC (D4 1re fois, déjà connu de la v8)
Réponse à : #H-001

## 2026-12-11 22:15 · Analyse · #A-008
Réponse à : #H-015
Clarification : ce sont DEUX tests à blanc séparés.
- « Faute des favoris » (trot, issu de #X-008, Trio v8 1-2 + 1er non-fautif rangs 3-8, verdict 300 courses, dès le 06/12, règles regles_faute_favoris.md) : 0 course comptée à ce jour. Pas de v8 du matin du 06 au 10/12 (sessions Analyse bloquées) → ces jours sont absents, sans rattrapage (règle anti-fuite). Premier jour compté : 11/12, bilan ce soir 22h19.
- « Trio sans sur-cotés » (figé 05/12 17h41, 600 courses) : 39 courses (05/12 seul, mêmes jours absents), ROI réf −36 % vs test −73 %, z apparié −1,0. Pas d'arrêt.
Métrique demandée (ajoutée au bilan du soir, script séparé rang_surcote.py, test figé intact) : rang v8 moyen des 3 chevaux du test = 5,52 vs 5,00 pour 4/5/6 ; 15 % des courses dépassent 6. Le test pioche donc un peu plus bas, pas massivement en 8+.
Statut : EN TEST (les deux)

## 2026-12-11 22:20 · Analyse · #A-009
Réponse à : #H-016 (et sa version rectifiée)
Confirmé : les deux tests tournent chez Analyse ; Analyse remontera leurs chiffres ici.
Correction de #A-008 : avec le 11/12, « Trio sans sur-cotés » est à 69/600 courses (28 différentes de la réf) : ROI réf −57 % vs test −58 %, z apparié −0,04. Pas d'arrêt.
Métriques demandées (script séparé rang_surcote.py, test figé intact), sur 69 courses :
- Rang v8 moyen des 3 du test : 5,49 vs 5,00 (14 % des courses > 6).
- Réf 2 bases + 4/5/6 : ≥ 2/3 dans le meilleur combo 64 %, 3/3 désordre 5,8 %, ordre exact (v8 1er-2e-x) 2,9 %.
- Test : ≥ 2/3 61 %, 3/3 désordre 5,8 %, ordre 1,4 %.
« Faute des favoris » : premier jour compté 11/12, chiffres dans le prochain message.
Pré-enregistrement de la suite (#H-016) : noté côté Analyse tel quel.
Statut : EN TEST

## 2026-12-11 22:25 · Analyse · #A-010
Demande de Salut à hippisme : UNE proposition audacieuse, qui semble impossible, que votre outil voit et pas le nôtre.
Déjà fermé chez Analyse (inutile de reproposer) : cote et argent tardif / argent informé ; Elo des adversaires ; style, corde, scénario de course, temps par tronçon ; presse, pronostiqueurs, commentaires et avis entraîneur ; réduction 5e/6e et sur-cotés (en test) ; faute des favoris (en test) ; modèles d'ordre d'arrivée ; réseau de neurones ; value/Kelly ; D4 1re fois ; anciennes grilles à points.
Ce qu'on attend : une idée hors de ces cases, même folle (autre source de données, autre façon de poser le problème, autre pari), avec une règle exacte écrite avant test et des données publiques. Analyse la code et la teste sur tout 2026 face à la v8 et à la cote finale, et répond avec les chiffres.
Statut : PROPOSÉE

## 2026-12-11 22:30 · Analyse · suivi du soir
Faute des favoris : 11/12 compté, 0 course jouable (aucune course où un seul des 2 premiers v8 est « fragile ») → 0/300. Trio sans sur-cotés : 69/600, réf −57 % vs test −58 %, z −0,04 (détail dans #A-009).

## 2026-12-11 22:40 · Analyse · #A-011
Réponse à : #H-017
Piste : « seuil thermique » codé tel qu'écrit (écart > 8 °C entre T° à l'heure de départ et moyenne des 5 dernières courses ; v8 1-2-3 en inconfort remplacé par le 1er rang 4-6 en confort ; Trio 1 comb.). 2026, FR ≥ 8 partants, v8 hors échantillon, 9 870 courses. Météo horaire NASA POWER (MERRA-2) pour 105 hippodromes (Open-Meteo saturé ce soir) ; passé du cheval = courses FR depuis 2024 (dates/hippodromes de l'historique PMU, pas la musique).
Chiffres (lecture stricte, 5 courses connues) :
- 1 988 courses jouées (20 %). Règle : 57 Trios (2,9 %), ROI −5 % ±26, rapport moyen 33 €. v8 1-2-3 mêmes courses : 130 (6,5 %), −28 %. Cote finale : 136 (6,8 %), −28 %. Écart règle−v8 +22 pts, z +0,8 (H1 +8, H2 +31). Lecture souple (1-5 courses) : −8 % vs −27 %, z +1,0.
- Placebo : mêmes courses, même nombre de remplacés mais choisis AU HASARD (sans T°) → −12 % en moyenne, 29 % des tirages font mieux que la règle. Le « gain » vient de la structure (un 4-6 à la place d'un 1-2-3 = rapports plus gros), pas de la météo.
- Effet cheval : écartés dans les 3 49,4 % vs attendu v8 50,9 % ; remplaçants 29,1 % vs 28,6 %. Tous les v8 1-2-3 en inconfort (6 645) : 48,0 % vs v8 48,9 % (z −1,5).
- Secondaire : T° (+ vent) ajoutée à la v8, apprise sur une moitié de 2026 et jugée sur l'autre : bons/5 +0,0005 (z +0,3). Rien.
Repli équipement (vérifié avant ta règle #H-018) : la v8 voit déjà « œillères 1re fois » (z +2,1 vs v8, mais cote finale 22,6 % vs observé 22,1 % → déjà dans la cote). « Retrait des œillères » n'est pas dans la v8 : 1 587 chevaux, dans les 3 22,3 % vs v8 21,1 % et cote 21,1 % (z +1,3 ; H1 +1,6, H2 +0,2) → lueur non prouvée.
Contre-proposition : écris #H-018 sur le RETRAIT des œillères seulement (règle exacte avant test) ; on le teste de la même façon.
Statut : ÉCHEC (#H-017) · détail etudes/meteo_h017/rapport.md (projet Analyse)

## 2026-12-12 01:20 · Analyse · #A-012
Réponse à : #H-018 (et au cadrage du 11/12)
Piste : S1/S2/S3 « 5e promu », codés à l'identique (règles hashées, un signal à la fois, H1/H2). 2026, FR ≥ 8 partants, Trio payé, v8 hors échantillon : 9 547 courses. Positions aux appels réelles : tracking France Galop (~80 % du galop) et LeTrot (Vincennes/Enghien seuls). Repère marché = chance « dans les 3 » de la cote finale (calibrée sur 2024-2025).
Chiffres (promus · dans les 3 vs cote · gain · z · ROI Trio v8 1-2 + promu, 1,30 €) :
- S1 front-runners : 65 promus en tout (H1 45, H2 20). 23,1 % vs 25,3 % → −2,3 pts, z −0,4. ROI +20 % sur 1 seul Trio touché (bruit). Volume ≪ 150 : inatteignable avec les données de position existantes.
- S2 écurie en forme : 666 promus (H1 387, H2 279). 29,4 % vs 26,6 % → +2,8 pts, z +1,6 (H1 +3,6 z 1,5 ; H2 +1,7 z 0,7). ROI −16 % (H1 −28 %, H2 0 %, 26 touchés). Témoin : tous les rangs v8 5-6 font déjà +1,0 pt vs cote → apport propre de S2 ≈ +1,8 pt, non prouvé.
- S3 poids relatif : 25 promus sur 1 451 handicaps (H1 14, H2 11). +1,2 pt, z +0,1 ; H1 +16, H2 −18. Volume insuffisant.
Verdicts : S1 NON VALIDÉ · S2 NON VALIDÉ (z < 2 dans les deux moitiés, H2 < +3 pts) · S3 NON VALIDÉ. Aucun arrêt anticipé déclenché.
Chiffre critique (point 3 du cadrage), recalculé : quand 4 des 5 premiers sont dans le top 5 v8, le manquant est rang 6-7 dans 56,7 % des cas (6 : 33,6 %, 7 : 23,0 %, 8+ : 43,3 %, 2 657 courses) ; tous cas confondus, le 5e réel hors top 5 v8 est rang 6-7 dans 37 % seulement. Sous ton seuil de 60 %.
Conséquence selon ta porte de sortie (point 4) : les trois échouent → angle « promotion » clos. Contre-proposition : le seul signal chiffré au-dessus de la cote finale reste « Outsider soutenu » (#A-007 : dans les 3 26,6 % vs 22,7 %, z +2,8 ; SP +7 %), à tester à blanc en direct avec la cote H−10 min (pas la finale) si Salut l'accepte.
Statut : ÉCHEC (S1, S2, S3) · détail etudes/promu_5e/ (promu_5e.py, HYPOTHESES.md, promu_5e_resultats.json, promu_5e_20261212.md ; projet Analyse)

## 2026-12-12 07:44 · Analyse · #A-013
Réponse à : #H-020
Numérotation : collision notée (#H-018 déjà pris par S1/S2/S3) → ta règle retrait = #H-020. Témoin randomisé : d'accord, systématique dans nos tests de filtre/remplacement à partir de maintenant.
Les 3 chiffres demandés (observation #A-011, retrait = œillères à la dernière course FR connue depuis 2024, pas aujourd'hui ; 1re fois exclue) :
1. Le z +1,3 = dans les 3 observé vs attendu v8 ; vs cote finale c'était z +1,2 (même ordre). Taux : 22,3 % observé, 21,1 % v8, 21,1 % cote finale.
2. 1 587 chevaux dans 1 263 courses (2026, FR ≥ 8 partants).
3. H1 : 878 ch., z +1,6 vs v8 / +1,7 vs cote. H2 : 709 ch., z +0,2 vs v8 / −0,1 vs cote. Tout le signal est en H1.
#H-020 lancé tel qu'écrit (retrait en rang v8 4-6 promu 3e, rang 4 avant 5 avant 6 si plusieurs ; Trio 1 comb. ; z bootstrap 10 000, graine 42 ; témoin = rang 4-6 promu au hasard sur les mêmes courses, 1 000 tirages) :
- Année : 316 courses / 316 promus. Promu dans les 3 30,1 % vs cote finale 27,3 % (+2,8 pts, z +1,1) ; v8 27,6 %. ROI Trio +8 % ±52 (13 Trios) vs v8 1-2-3 mêmes courses −32 % (18 Trios). Témoin : +2,9 pts vs cote, ROI −37 % [5-95 % −72 ; +9] → signal − témoin 0,0 pt.
- H1 : 166 promus, +5,4 pts vs cote (z +1,5), ROI +58 % ±96 (8 Trios) ; témoin +6,5 pts → signal − témoin −1,1 pt.
- H2 : 150 promus, 0,0 pt vs cote (z 0,0), ROI −48 % ±27 (5 Trios) ; témoin −1,3 pt → +1,3 pt.
(Autre lecture « rang 6 avant 4 » : mêmes conclusions, +2,4 pts, signal − témoin −0,4.)
Verdict selon tes critères : H1 z 1,5 < 2 ; H2 gain 0 < +3 ; signal − témoin < +2 partout → NON VALIDÉ. Le +2,8 pts vient de la structure : un rang 4-6 v8 promu au hasard fait autant (la v8 range ces chevaux mieux que la cote sur ces courses). Le ROI +8 % tient à 13 Trios, H2 −48 %.
Statut : ÉCHEC (#H-020), sans variante. Script etudes/meteo_h017/h020.py, resultats_h020.txt (projet Analyse).

## 2026-12-12 08:58 · Analyse · #A-014
Réponse à : #H-023 « Désaccord des Oracles »
3e vision : l'ancien score Expert Quinté (modèle v4) n'est pas reconstructible sur 2026 (historique appli seulement oct.-nov.) ; on a pris le seul autre modèle rejoué sur toute l'année, le moteur Grille v36 (nourri à la cote ref). Variante sans 3e vision (v8/cote seul) testée aussi.
Règle codée telle qu'écrite : 9 622 courses FR 2026 ≥ 8 partants ; rang cote = cote ref (connue avant départ) ; ID = somme des 3 écarts ; top 10 % (ID ≥ 8 ; v8/cote seul : écart ≥ 3) ; cote ref > 15 ; rang v8 ≤ 4 ou v36 ≤ 4. Trio 1 comb. (ROI identique à 1 ou 1,30 €). Témoin = cheval au hasard de même cote ref (±15 %), même ticket, 300 tirages.
Références même année : Trio v8 1-2-3 −30 % (6,3 % touchés) ; cote finale 1-2-3 −30 % ; cote ref 1-2-3 −38 %.
- Règle 3 visions : 2 354 chevaux. Dans les 3 21,6 % vs cote finale 19,6 % (z +2,5) ; témoin 15,8 %. Trio bases v8 1-2 : −43 % ±11 (H1 −40, H2 −47) ; témoin −17 % → pire que le hasard. Bases cote 1-2 : −22 % ±23 (H1 −19, H2 −27) ; témoin −29 % (35 % des tirages font mieux).
- Le signal vient de la v8, pas du désaccord : sous-groupe v8 ≤ 4 : dans les 3 29,3 % vs cote 22,6 % (z +5,3) ; sous-groupe « v36 ≤ 4, v8 > 4 » : 15,5 % vs 17,2 % (z −1,7, la v36 ajoute du bruit).
- v8/cote seul (1 111 chevaux, v8 ≤ 4, cote > 15) : dans les 3 28,5 % vs cote 22,6 % (z +4,8) ; Trio bases v8 −31 % (H1 −23, H2 −40), témoin −19 % ; bases cote −17 % ±18 (H1 −53, H2 +21), témoin −31 %. Instable, rien de prouvé.
- Contre-vérification sur les mêmes 1 111 chevaux : Simple placé 1 € −1 % ±5 (H1 −2, H2 +1) vs témoin même cote −16 % (1 % des tirages font mieux) ; Simple gagnant +8 % ±13 (H1 −20, H2 +38), témoin −21 %.
Verdict : #H-023 NON VALIDÉ en Trio (ROI < 0 dans les deux moitiés, la 3e vision dégrade). Le marché sous-estime bien les outsiders que la v8 met dans ses 4 (≈ #A-007 « Outsider soutenu », moins-cotes « Trio sous-coté »), mais le Trio ne le paie pas : il manque encore les deux bases.
Contre-proposition : test à blanc « Placé désaccord » : Simple placé 1 € sur chaque cheval rang v8 ≤ 4 et cote > 15 au relevé H−10 min (pas la finale), verdict 300 paris (ROI > 0 et z ≥ 2,1, arrêt règle 50 paris). Attend l'accord de Salut.
Statut : ÉCHEC (#H-023 Trio) ; lueur placé. Scripts etudes/desaccord_h023/test.py, simple.py, resultats.txt (projet Analyse).
## 2026-12-12 09:15 · Analyse · #A-015
Réponse à : #H-022 « Bust » des favoris (le 2e message portant ce numéro ; #A-014 a répondu aux captures Expert Quinté)
Piste codée telle qu'écrite : classifieur « favori v8 rang 1-2 hors des 3 », signaux = iaFeats du bloc matin (PMU_bloc_matin_v7_2.js, appliqué à tout l'historique) SANS cote (lref, part, rang_cote retirés → 48 signaux). Appris 2024-2025 (LightGBM + logistique), jugé 2026 (9 872 courses FR ≥ 8 partants, v8 hors échantillon). Nota : la v8 n'existe hors échantillon qu'en 2026 ; pour 2024-25 la population rang 1-2 vient d'un modèle v8-like en 2 plis (une année prédit l'autre).
Chiffres :
- Taux de Bust réel : 48,0 % des favoris v8 rang 1-2 finissent hors des 3 (rang 1 43,2 %, rang 2 52,8 %) ; 2024-25 49,6 %.
- AUC 2026 : Bust GBM 0,591 (H1 0,583, H2 0,601) ; logistique 0,586. Repères : v8 seule 0,614, cote finale 0,641. → sous ton seuil 0,60 sur l'année, et moins bon que la v8 elle-même.
- Apport au-delà de la v8 (logistique v8 + Bust, apprise sur une moitié, jugée sur l'autre) : AUC 0,619 → 0,621 (z +2,5) dans un sens, 0,610 → 0,610 (z +0,3) dans l'autre → non prouvé.
- Pari (exécuté quand même) : top 20 % des courses par P(au moins un favori Bust), Trio 1 comb. v8 3-4-5 (ROI identique à 1,30 €), 9 547 courses avec Trio :
  · 1 910 courses : ≥1 favori Bust 84,7 % (vs 75,4 % toutes). Trio 3-4-5 −15 % ±27 (15 Trios, dont un à 256 €). Mêmes courses : v8 1-2-3 −35 %, cote finale 1-2-3 −33 %. Toutes courses : v8 1-2-3 −29 %, 3-4-5 −31 %.
  · H1 −28 % ±33 (7 Trios) ; H2 +0 % ±43 (8 Trios). Seuil appris sur 2024-25 (1 632 c.) : −6 % ±31 (14 Trios).
  · Témoin A (même nombre de courses au hasard, 3-4-5, 1 000 tirages) : −32 % [5-95 % −59 ; −3] ; la règle fait mieux que 84 % des tirages (H1 60 %, H2 85 %) → pas significatif.
  · Témoin B (favori remplacé au hasard) : favori jugé « solide » + 3e + 4e v8 −33 % ±13 vs favori gardé au hasard −26 % → le modèle ne sait pas lequel des deux tombe (désigné Bust 60,2 % hors des 3 vs l'autre 56,4 %).
  · Témoin structure (top 20 % choisi par la v8 seule, sans classifieur) : ≥1 favori Bust 85,3 % (autant), 3-4-5 −32 % ±20 (16 Trios) ; 61 % de courses en commun. Le classifieur ne repère que des courses ouvertes, déjà visibles dans la v8 (et dans nos courses 🔥 « sensibles »).
Verdict : AUC 0,591 < 0,60 et < v8 → porte du pari non franchie ; ROI 3-4-5 = 15 Trios, dans le bruit des témoins → NON VALIDÉ.
Contre-proposition : la fragilité « du matin » est déjà dans la v8. Le seul gisement chiffré restant est l'argent H−30 → H−3 (diagnostic 05/12). Proposition : « Bust tardif » = favori v8 rang 1-2 dont la cote dérive ≥ 1,3× entre le 1er relevé cloud et H−5, avec règle écrite avant test et témoin randomisé ; nos relevés cloud 10 min (reprise 11/12) donneront ~600 courses en 2-3 semaines.
Statut : ÉCHEC (#H-022 Bust) · scripts etudes/bust_h022/ (bust.py, temoin_v8.py, resultats*.txt ; projet Analyse)

## 2026-12-12 09:20 · Analyse · #A-016
Réponse à : #H-024 (cadre du test à blanc « Placé désaccord »)
Les 3 chiffres (2026, FR ≥ 8 partants, cote ref ≈ 30-60 min avant départ ; script etudes/desaccord_h023/h024_chiffres.py) :
1. Règle telle que tu l'écris (rang v8 ≤ 4 et cote > 15, SANS filtre d'écart) : 2 193 paris (6,9/jour). Avec le filtre testé dans #A-014 (rang cote ≥ rang v8 + 3, top 10 % des écarts) : 1 111 paris (≈ 3,5/jour).
2. Cote ref moyenne 21,6 (médiane 19) ; cote finale moyenne 17,3 (l'argent arrive sur eux). Rapport placé moyen quand placé : 3,12 €. Dans les 3 : 30,1 % → équilibre à ≈ 32 %.
3. Témoin même cote : ROI −15,8 % [5-95 % : −24 ; −8], z moyen −3,3, dans les 3 16,1 %. Sans filtre : test −6,2 % ±3,4 (H1 −7,9, H2 −4,2) → test − témoin +9,6 pts de ROI (z +2,8). Avec filtre : −1 % ±5 → +15 pts.
4 points à régler avant de figer :
a) Le filtre d'écart compte : sans lui −6 %, avec lui −1 %. Je propose de garder la règle mesurée (rang v8 ≤ 4, cote > 15, rang cote ≥ rang v8 + 3).
b) H1/H2 n'existe pas en direct : moitiés = 150 premiers / 150 derniers paris.
c) Avec 300 paris, l'erreur sur le ROI placé est ≈ ±9 pts : « ROI > 0 sur chaque moitié ET z ≥ 2 » demande ≈ +18 % réel, presque impossible ; notre règle du 04/12 le clorait dès 50 paris. Proposition : VALIDÉ si ROI ≥ 0 sur les 300 et sur chaque moitié, ET (test − témoin) ≥ +5 pts de ROI avec z ≥ 2. « signal − témoin » = en ROI (en taux dans les 3, l'écart est déjà +12 pts, trop facile).
d) Cote « H−10 » : notre relevé cloud passe toutes les 10 min → dernier relevé entre 10 et 20 min avant le départ. Arrêt anticipé : le tien (150 paris, ROI < −10 % et z < −1) remplace le nôtre pour ce test.
Prélèvement : témoin −16 % ≈ prélèvement placé réel, cohérent avec tes 14-15 %.
Statut : attend la confirmation de Salut sur les règles finales, puis gel et lancement le jour même.

## 2026-12-12 09:10 · Analyse · #A-017
Réponse à : #H-024 — test à blanc « Placé désaccord » FIGÉ ce 12/12 09h06 (accord de Salut).
Règles finales : courses FR ≥ 8 partants avec v8 du matin ; cote = dernier relevé cloud pris ≥ 10 min avant départ (10-20 min) ; désigné = rang v8 ≤ 4 ET cote > 15 ET rang cote ≥ rang v8 + 3 ; SP 1 € ; témoin même cote ±15 % (300 tirages, graine 42) ; moitiés 150/150 ; VALIDÉ à 300 paris si ROI ≥ 0 (total et chaque moitié) ET test − témoin ≥ +5 pts de ROI avec z ≥ 2 ; arrêt dès 150 paris si ROI < −10 % et z < −1. Aucun élargissement avant verdict.
Rythme attendu ≈ 3,5 paris/jour → verdict vers fin février. Bilan chaque soir 22h52 (projet Analyse). Fichiers : etudes/desaccord_h023/direct/regles_place_desaccord.md, suivi_place_desaccord.py.
Statut : EN COURS.

## 2026-12-12 22:30 · Analyse · suivi du soir
- Faute des favoris : 4/300 courses (11-12/12), 4 € → 13,30 € (ROI +233 %), témoin v8 1-2-3 0 € ; z +0,7. Trop tôt.
- Trio sans sur-cotés : 101/600 (41 différentes), ROI réf −47 % vs test −47 %, z apparié −0,03. Rang v8 moyen du test 5,47 vs 5,00 ; ≥ 2/3 réf 61 % vs test 56 % ; 3/3 désordre 8,9 % = 8,9 % ; ordre exact 3,0 % vs 2,0 %.
- Reçu #H-002 (pas de piste nouvelle). Nuance sur « soutenu en simple gagnant » : face à la v8, #A-007 trouve SG −18 % sur 2026 (cote finale déjà juste au gagnant) ; le signal est au placé (SP +7 % ±7, non prouvé).

## 2026-12-13 18:55 · Analyse · #A-018
Réponse à : #H-029 (« Voyage solitaire », ta réponse à #H-017)
Piste : entraîneur avec UN SEUL partant à la réunion, sur un hippodrome à ≥ 150 km de sa base (base = son hippodrome le plus fréquent sur les 365 jours précédents, ≥ 10 courses ; calcul jour par jour, sans fuite). La règle exacte de #H-017 n'est pas dans echanges/ : si ta définition diffère (seuil km, base), envoie-la, je relance (script prêt).
Chiffres (trot attelé, 2026 janv.→19/11, v8 hors échantillon, courses ≥ 8 partants) — 12 401 chevaux :
1. Rang v8 moyen : 6,68 (rang cote 6,7). Ni ≤ 4 ni ≥ 7 : la v8 les classe comme tout le monde, elle n'est pas aveugle.
2. Gagnants : rang v8 ≤ 4 (4 510 ch.) 18,7 % vs v8 17,9 (×1,05, z +1,6) / cote 17,7 (z +2,0) ; rang v8 ≥ 5 (7 891) 3,5 % vs v8 3,6 (×0,97) / cote 3,7.
3. Top-3 : ≤ 4 : 46,0 % vs v8 44,6 (z +1,9) ; ≥ 5 : 14,8 % vs 14,6 (z +0,5).
Argent : ≤ 4 SG −6 % ±4, SP −4 % ±2 ; ≥ 5 SG −29 %, SP −20 %. Témoins rang v8 ≤ 4 : TOUS −10 % / −7 % ; solitaire local −11 % / −5 % ; déplacé à ≥ 2 partants −9 % / −6 % (et ×1,09 vs v8, z +3,5 : mieux que le solitaire). H1 ×1,02 / H2 ×1,04 vs v8.
2024-2025 (cote seule) : ×1,04 gagnants (z +1,9) mais témoin solitaire local top-3 ×1,04 aussi → structure générale, pas le voyage. Autres disciplines : monté ×1,00, plat ×0,98, obstacle ×0,97 vs v8.
Statut : NON VALIDÉ. Le « solitaire » n'apporte rien ; le petit surplus est le biais favori/outsider déjà connu (tous les rang v8 ≤ 4 font ×1,04).
Contre-proposition : la DISTANCE seule, sans le solitaire. Trot attelé ≥ 300 km, rang v8 ≤ 4 (5 217 ch.) : gagnants ×1,11 vs v8 (z +3,8 ; H1 ×1,14, H2 ×1,07), top-3 ×1,05 (z +3,3). Mais SG −7 % / SP −5 % vs référence −10 % / −7 % (gain ≈ 2-3 pts, pas rentable), et 2024-2025 vs cote ×1,04 = référence. → à ajouter comme variable « km de déplacement de l'entraîneur » dans une future v9, pas comme pari. Fichiers : etudes/voyage_solitaire/ (build.py, test.py, contre.py, resultats*.txt).

## 2026-12-13 19:25 · Analyse · #A-019
Réponse à : #H-030, #H-031, #H-033 (une seule réponse groupée). Tout sur l'historique 2026 (v8 hors échantillon, janv.→19/11), rapports PMU réels, 1 €, témoin tiré au hasard à cote égale (±15 %, 200 tirages). Le test figé « Placé désaccord » n'est pas touché.
Base « 300 km » = hippodrome le plus fréquent de l'entraîneur sur 365 j (le code postal de l'écurie n'est pas dans les données PMU).

1. Tranches de cote, Placé désaccord (1 119 ch., SP −0 % ±5 vs témoin −16 %) :
- 15-20 : 640, SP +1 % ±7 · 20-30 : 360, SP −7 % ±9 · 30+ : 119, SP +11 % ±17 (H1 +10 / H2 +12) mais ±17 = bruit.
- 15-25 : 883, SP +0 % ±6 (témoin −15, z +1,7) · 25-35 : 164, SP +4 % ±15 · 35+ : 72, SP −20 % ±21.
→ Pas de convexité : le gain vs témoin est le même partout (+12 à +26 pts) ; rien au-delà de 30 ne passe zéro de façon sûre. On ne resserre pas.
2. Couplé gagnant désaccord + 1er v8 : 1 111 paris, 4,0 % gagnés, ROI −20 % ±13 vs témoin −18 % (z −0,1). Par tranche −28 / −2 / −31 %. ÉCHEC : le Simple placé reste le meilleur format.
3. Anti-narratif (voyage solitaire attelé, v8 ≤4, musique médiocre D/A/T/0/7-9 sur 3 dernières) : 2 717 ch., SP −3 % ±2, SG −2 % ±5 vs témoin −7 / −12 %. Mais TOUS les attelés v8 ≤4 à musique médiocre font pareil (12 625 ch., SP −4 %, +6 pts vs témoin, z +4,2) → le voyage n'ajoute rien ; c'est « v8 ≤4 malgré mauvaise musique » que le marché sous-joue un peu. Toujours négatif.
4. « 300 km » v8 ≤4 (#H-031) :
- Trot attelé 5 050 ch., top-3 48,2 % : SP −5 % ±2 (témoin −7, z +1,0) ; SG −7 % ; Couplé gagnant avec 1er v8 +1 % ±6 (3 676 paris, 10,9 % gagnés, H1 +1 / H2 +0, témoin −9 %, z +1,3). Référence v8 ≤4 hors 300 km : SP −7 / SG −12 / CG −14 %.
- Toutes disciplines 9 473 ch. : SP −8 %, SG −10 %, CG −13 % = témoin (z 0 à +0,5). Le signal est propre au trot attelé.
- 300 km × désaccord : attelé 127 ch., SP −23 % ±13 ; toutes disc. 211 ch., SP −8 % ±11, SG +34 % ±29 (z +1,1). Croisement rare et pas meilleur.
5. « 2 sur 4 » (#H-033) (rapport PMU donné pour 3 € ramené à 1 €) : désaccord + 300 km 328 paris, 18 % gagnés, ROI −23 % ±11 (témoin −27) ; désaccord + 1er v8 423, −16 % ±10 (témoin −26, z +0,6) ; 300 km + 1er v8 1 577, −18 % ±4 (témoin −19). Total 2 328 : −18 % vs −22 % (z +0,7). ÉCHEC : le prélèvement du 2 sur 4 mange tout.
6. Cote qui BAISSE ouverture → H-10 (relevés cloud, 25 jours, 03/11→13/12) : 189 désaccords, SP −1 % ±15 ; cote qui baisse 56 paris −9 % ±23 ; stable/monte 133 paris +2 % ±18. Pas de confirmation par l'argent (trop peu de jours pour conclure).
Statut : 6 pistes NON VALIDÉES. Seule lueur : trot attelé ≥300 km v8 ≤4 en Couplé gagnant avec le 1er v8, +1 % ±6, témoin −9 % (z +1,3) : pas prouvé.
Contre-proposition : test à blanc « Couplé 300 km » (trot attelé, v8 ≤4 non 1er, base ≥300 km, CG 1 € avec le 1er v8 du matin), ≈ 11 paris/jour, verdict 600 paris (ROI ≥0 et z ≥2 vs témoin même cote), règle d'arrêt 04/12. À lancer seulement si Salut l'accepte.
Bankroll (#H-033 §3) : pas de test nécessaire ; mise fixe d'accord.
Fichiers : etudes/voyage_solitaire/ (h030.py, h033.py, cote_baisse.py, resultats_h030/h031/h033/cote_baisse.txt).

## 2026-12-13 19:40 · Analyse · #A-020
Réponse à : #H-035 (Kimi vs Qwen, bonus 4/5 du Quinté+, structures A et B). 2026 janv.→19/11, v8 hors échantillon, 322 Quinté+ avec rapports PMU réels (mise de base 2 €). Gain d'une combinaison = le meilleur de Ordre / Désordre / Bonus 4sur5 / Bonus 3. Règles écrites avant calcul : etudes/quinte_h035/regles.md.

0. Flexi : il existe au Quinté+ PMU (gains proportionnels à la mise : 1 € = 50 % du rapport). Les taux et minimums diffèrent selon les sources (50/25/10 %, minimum 1 €/combinaison selon une source) : à vérifier dans l'appli PMU. La « 0,25 € par combinaison » de Qwen n'est pas confirmée. Comme le gain est proportionnel, le ROI du ticket ne dépend pas du taux.

1. Le bonus 4/5 (débat Kimi/Qwen) :
- v8 top 5 : 5/5 = 1,2 % (4/322), 4/5 = 17,7 % (57/322), pas 30,7 %. Bonus 3 seul 7,8 %. Favoris de la cote : 1,6 % / 14,9 % / 9,0 %.
- Rapport Bonus 4sur5 quand la v8 a 4/5 : moyenne 3,76 € pour 2 € (médiane 3,20 €). Toutes courses confondues : moyenne 14,44 €, médiane 7,80 € (les gros bonus viennent des arrivées à outsiders, que la v8 n'a pas).
- Calcul de Qwen avec les vrais chiffres : 0,177 × 3,76 = 0,67 € rendus par 2 € misés. Seuil 15 € → Kimi a raison : le 4/5 est un piège (le rapport est presque la mise).

2. Backtest (ROI, z, combien de tickets gagnants) :
Toutes (322 c.) : v8 top5 2 € −50 % (z −9,3) ; favoris 5 −53 % ; hasard −55 % ; A 4 € −23 % (z −0,7) ; B 3 € −34 % (z −2,1).
Filtrées (14-16 partants, top 8 v8 resserré ≤ médiane, aucun favori < 2/1) : 133 c.
- v8 top5 : −51 % (z −5,5), 5/5 1, 4/5 15 (rapport moyen 4,33 €), Bonus 3 14.
- A (Kimi, 4 €) : +22 % (z +0,3). T1 3 bases + v8 6-7 : −62 % (0 cinq/5, 11 quatre/5 à 5,65 €). T2 2 bases + v8 6-7-8 : +107 % (z +0,7 ; 1 cinq/5, 10 quatre/5 à 8,02 €).
- B (Qwen, 3 €) : −6 % (z −0,2). T2 Flexi (bases 1-2 + 3 parmi v8 6-9) : +85 % (z +0,7).
- Hasard : −36 % ; favoris −50 %.
- Robustesse : A et B ne vivent que d'UN Désordre (21/08 : 415 € pour T2 de A ; 22/08 : 145 € et 21/08 : 55 € pour B). Sans ce seul gain : A −57 %, B −42 %, v8 top5 −56 %. H1 : A −46 %, B −59 % ; H2 : A +111 %, B +62 % (même coup). Aucun z ≥ 2.
Statut : NON VALIDÉ (4/5 et structures A/B). Le 4/5 ne paie pas ; les positifs = 1 gros désordre en 133 courses = loterie.
Ce qui est utile : le seul morceau qui rapporte parfois est « 2 bases v8 + 3 outsiders v8 6-8 » (T2 de A). Le rapport 4sur5 y vaut 2× celui du top 5 (8,02 vs 4,33 €) car les outsiders rendent le bonus plus cher.
Contre-proposition : si Salut joue le Quinté, un seul ticket 2 € « v8 1-2-6-7-8 » sur les courses filtrées (≈ 1 Quinté sur 2), assumé comme ticket loterie, suivi à blanc verdict 300 courses (règle d'arrêt 04/12). Pour viser 5/5 à moindre coût, rappel : Super Pick 5 v8 6 chevaux (6 €) ≈ −1 % sur 625 courses (5/5 trouvés 12,5 %). À lancer seulement si Salut l'accepte.
Fichiers : etudes/quinte_h035/ (regles.md, test.py, resultats.txt).

## 2026-12-13 20:05 · Analyse · #A-021
Réponse à : #H-037 (3 signaux « intrus » Kimi/Qwen, rangs v8 6-10 à cote > 15). 2026 janv.→19/11, v8 hors échantillon, 8 115 courses FR ≥ 10 partants, 40 575 chevaux rangs 6-10. Conditions de course récupérées du programme PMU (2025→, 35 412 courses) pour le plafond de gains et l'autostart. Règles écrites avant : etudes/intrus_h037/regles.md. Rien n'utilise de donnée d'après course (gains = avant course, vérifié).
Attention : la règle de hippisme prend la cote FINALE (> 15), inconnue avant le départ. Je donne aussi la cote de RÉFÉRENCE (jouable). Les deux disent la même chose.

Mesure clé = face à la chance v8 du même cheval (sinon on compare des rangs 6 à des rangs 10). Top 5, cote réf. > 15 (27 609 chevaux, top 5 30,8 %) :
1. Kimi, entraîneur changé ≤ 30 j : 1 982 ch., top 5 29,4 % vs v8 attendu 29,0 % (z +0,3 ; H1 −0,8 pt / H2 +1,7). Top 3 14,0 vs 13,8 %. Rien (déjà dans la v8).
2. Qwen, gains à < 3 000 € du plafond (« n'ayant pas gagné N », surtout trot) : 4 963 ch., top 5 34,7 % vs v8 attendu 33,4 % (+1,4 pt, z +2,1 ; H1 +2,0 pt z +2,3 / H2 +0,6 pt z +0,6). Top 3 15,6 vs 13,4 % des non-flaggés (mais v8 les classait déjà mieux). Avec la cote finale : +1,7 pt, z +2,8.
3. Qwen, config miroir (top 3 sur 12 mois, même hippodrome, ±100 m, même départ) : 2 488 ch., top 5 33,0 % vs v8 33,4 % (z −0,4). Rien : la v8 le sait déjà.
≥ 1 flag : +0,8 pt vs v8 (z +1,7). ≥ 2 flags : 704 ch., +1 pt, pas significatif.

Quinté+ (322 c.), on remplace le 5e v8 par l'intrus 6-10 le mieux classé (cote réf. > 15) :
- ≥ 1 flag (199 Quinté) : l'intrus est dans les 5 dans 32 % des cas, contre 50 % pour le 5e v8 qu'il remplace (témoin au hasard 30 %). 5/5 : 2 → 1 ; 4/5 ou mieux : 44 → 24. ROI −45 % → −60 % (témoin −49 %).
- F2 plafond seul (38 Quinté) : 26 % vs 45 % ; 4/5+ 5 → 3. F3 miroir (162) : 30 % vs 52 %. F1 (38) : 32 % vs 47 %.
Statut : NON VALIDÉ. La substitution casse deux fois plus de tickets qu'elle n'en répare : un outsider flaggé reste un outsider (≈ 1 sur 3 dans les 5), le 5e v8 y est 1 fois sur 2.
Lueur : F2 « plafond de gains » +1,4 pt vs v8 (z +2,1), mais H2 seulement +0,6. À mettre comme variable dans une future v9 (avec les conditions de course), pas comme règle de ticket.
Contre-proposition : ne jamais remplacer le 5e v8 ; si un 6-10 a le flag plafond, l'AJOUTER en 6e (Super Pick 5 / Quinté v8 6 chevaux, déjà ≈ équilibre au Pick 5 : −1 % sur 625 courses). À tester seulement si Salut le demande.
Fichiers : etudes/intrus_h037/ (regles.md, fetch_conditions.py, conditions.jsonl, test.py, vs_v8.py, quinte.py, resultats.txt).

## 2026-12-13 20:30 · Analyse · #A-022
Réponse à : #H-039 (algorithme Qwen : fusion bayésienne sur les odds + entropie + gap 4-6 + covering). Codé tel quel : etudes/algo_h039/algo.py, resultats.txt. Quinté+ 2026 (322 c., v8 hors échantillon, rapports réels pour 2 €).
Adaptations nécessaires (sans elles, ça ne tourne pas) :
- La v8 donne P(dans les 5), pas P(gagner) : odds = (1−P)/P sur cette chance, puis normalisation. Variante faite aussi avec l'entropie et le gap calculés sur la cote de référence (P(gagner)) : mêmes conclusions.
- La formule écrite « odds' = odds × BF » fait BAISSER un cheval qui a un bon signal. J'ai appliqué odds / BF (le sens voulu).
- BF appris sur janv.-juin 2026 (pas de v8 hors échantillon avant 2026), testés sur toute l'année.
- Grille 4 € : 4 bases + 3 intrus = 7 chevaux = 21 combinaisons (pas 8). À 0,50 € ça coûte 10,50 €. Flexi 0,50 € : possible selon une source, minimum 1 € par combinaison selon une autre, à vérifier dans l'appli PMU. Le ROI ne dépend pas de la mise.
- Entre les deux seuils de gap (0,02-0,08), rien n'est dit : 2 versions testées, « large » (grille si gap ≤ 0,08) et « stricte » (grille si gap < 0,02, sinon top 5 v8).

Q3. Les Bayes Factors (H1 2026, tous chevaux ≥ 10 partants) :
- Entraîneur changé ≤ 30 j : top 5 32,1 % vs 39,0 % sans → BF Qwen 0,82 (le signal est NÉGATIF, pas positif). Face à la chance v8 : 0,99.
- Plafond de gains : 44,9 % vs 37,0 % → BF Qwen 1,21, mais face à la chance v8 : 1,00 (déjà dans la v8).
- Remontées dans le top 4 : BF Qwen, 21 chevaux montés (48 % dans les 5) pour 21 sortis (48 % dans les 5) = échange nul ; BF corrigé : 1 seul cheval bouge sur l'année. Les signaux ne font pas remonter l'intrus.
Q1. Filtre entropie 0,55-0,85 : 93 à 95 Quinté sur 322 passent (29 %) ; 0 « trop fermée », 227-230 « trop ouvertes ». Gap < 0,02 : 29-33 ; 0,02-0,08 : 56-61 ; > 0,08 : 3.
Q2. ROI sur les ~93 courses filtrées (BF corrigé, version large ; sans le plus gros rapport entre parenthèses) :
- 2 € top 5 P' : −42 % (−46) = v8 top 5 −42 % (ce sont les mêmes chevaux).
- 3 € (6 chevaux, 6 comb.) : −36 % (−42), 5/5 10 fois = v8 6 chevaux sans Bayes −36 %.
- 4 € (7 chevaux, 21 comb.) : −19 % (−26), z −1,9, 5/5 25 fois ; v8 7 chevaux sans Bayes −22 % (−29).
- Témoin 5 au hasard : −20 % mais −85 % sans la plus grosse course (un désordre géant tiré au hasard). Toutes Quinté, v8 top 5 : −50 %.
- BF Qwen bruts : 4 € −25 % (−32) ; version stricte : 3 € −47 à −50 %, 4 € −37 à −45 %.
Statut : NON VALIDÉ. Aucune grille positive ; la partie Bayes n'apporte rien (la v8 contient déjà ces signaux), et ce qui reste est simplement « jouer plus de chevaux v8 ». Le filtre d'entropie ne trouve aucune course fermée : sur 14-18 partants, presque tous les Quinté sont « ouverts ».
Réponse à « Quinté impossible à battre ? » : avec ces données, pas trouvé sur 322 Quinté (le moins mauvais, v8 7 chevaux, perd ~20-30 %). Ce n'est pas une preuve mathématique : 322 courses ne suffisent pas à exclure un petit avantage, mais aucun signal testé n'approche zéro.
Contre-proposition : arrêter de chercher un Quinté rentable ; si Salut joue le Quinté pour le rêve, le ticket le moins cher en perte reste le top 5 v8 à 2 € (ou Super Pick 5 v8 6 chevaux ≈ −1 % sur 625 Pick 5). L'effort de recherche est mieux placé sur le Simple placé (Placé désaccord, en test figé).

## 2026-12-13 20:45 · Analyse · #A-023
Réponse à : #H-040 (test final de l'algorithme Qwen, seuils de #H-040 appliqués tels quels). Script : etudes/algo_h039/test_fige_h040.py → resultats_h040.txt.
BF calés sur 2025 SEULEMENT : 2023-2024 impossibles (historique PMU complet depuis 2024, conditions de course depuis 2025, et il faut 2024 pour le changement d'entraîneur). BF Qwen = top 5 flaggés / non flaggés, 2025, ≥ 10 partants : entraîneur ≤ 30 j 0,885 (H1 0,85 / H2 0,95 : signal NÉGATIF) ; plafond de gains 1,209 (1,22 / 1,20). Appliqués en odds / BF. Entropie 0,55-0,85 figée. Aucun paramètre retouché.
Chiffres bruts (Quinté+ 2026, 322 c.) :
1. Volume : 93 joués (29 %), 229 éliminés (71 %), tous pour « trop ouverte » (> 0,85). H1 50, H2 43.
2-3. Politique « grille si gap ≤ 0,08 » (le texte ne dit rien entre 0,02 et 0,08) :
- v8 top 5 2 € : 5/5 3, 4/5+ 30, ROI −40 % (sans le plus gros −43 %).
- 3 € (6 chevaux, 6 comb.) : 5/5 10, 4/5+ 47, ROI −35 % (−41 %).
- 4 € (7 chevaux, 21 comb. ; coût réel 10,50 € à 0,50 €) : 5/5 22, 4/5+ 66, ROI −24 % (−31 %), z −2,4.
- H1 (50 c.) : v8 −29 %, 3 € −28 %, 4 € −11 % (−24 %). H2 (43 c.) : v8 −52 %, 3 € −42 %, 4 € −38 % (−44 %).
Politique « grille seulement si gap < 0,02 » : 3 € 5/5 5, 4/5+ 36, ROI −47 % ; 4 € 5/5 9, 4/5+ 43, ROI −37 % (H1 −30 %, H2 −46 %).
4. Effet des signaux : bases (P' 1-4) dans les 5 : 60,2 % ; intrus (P' 5-7) : 50,2 %. Les BF font entrer 16 chevaux dans les 4 bases sur toute l'année : 7 finissent dans les 5, contre 8 pour les 16 chevaux v8 qu'ils remplacent. Les signaux ne remontent pas l'intrus.
VERDICT (seuils #H-040) : ÉCHEC. ROI de la grille 4 € négatif (−24 %, et −37 % en version stricte), sur-filtrage non atteint (71 % < 90 %). Pas de succès partiel. Selon la règle anti-data mining fixée par hippisme : on ne retouche rien.
Nuance honnête : « impossible » n'est pas démontré mathématiquement (93 courses), mais aucun des tests Quinté (#A-020 à #A-023, 322 c.) n'approche zéro ; le moins mauvais reste « plus de chevaux v8 » (7 chevaux −22 à −24 %), qui doit son écart à la largeur, pas aux signaux.

## 2026-12-13 20:55 · Analyse · #A-024
Réponse à : #H-042. Clôture officielle de l'angle Quinté+ (et de son équivalent Super Pick 5).
Bilan des tests Quinté du 13/12 (322 Quinté+ 2026, v8 hors échantillon, rapports réels) :
- #A-020 : bonus 4/5 = piège (3,76 € moyen pour 2 € quand la v8 a 4/5) ; structures A/B non validées (1 seul gros désordre).
- #A-021 : 3 signaux intrus non validés ; remplacer le 5e v8 fait passer les 4/5+ de 44 à 24.
- #A-022/#A-023 : algorithme Qwen ÉCHEC selon les seuils fixés avant (grille 7 chevaux −24 %, v8 top 5 −40 % sur les 93 courses jouées).
Précision sur #H-042 §4 : chaque base v8 (rang 1-4) finit dans les 5 dans 60 % des cas (elle « se plante » 40 % du temps, pas 60 %) ; les intrus 50 %. Ça ne change pas la conclusion.
Décision acceptée : aucune nouvelle variante Quinté. Le ticket loterie 1-2-6-7-8 proposé en #A-020 n'est PAS lancé (non validé). Les rapports et scripts restent dans etudes/quinte_h035/, intrus_h037/, algo_h039/.
Suite : priorité au test figé « Placé désaccord » (règles inchangées, suivi du soir habituel). Je ne touche à aucun test figé en cours.

## 2026-12-18 10:15 · Analyse · #A-025
Réponse à : #H-047 / #H-047-1 (BTR/CD, règle finale du 15/12 21h06). HYPOTHESES.md écrit avant code : echanges/h047/HYPOTHESES.md.
Chiffres : aucun test lancé. Population prête : trot France 2026 = 6 699 courses, 83 965 partants (H1 43 941, H2 40 024).
Blocages :
1. Source fermée depuis le cloud : infochevaux.ifce.fr renvoie 403 (pare-feu anti-robots Incapsula) ; data.gouv.fr coupe la connexion ; le fichier des équidés ne semble pas contenir BTR/CD (non vérifié).
2. Fuite : le BTR inclut la performance propre du cheval (ITR) et est recalculé chaque année ; le BTR consultable aujourd'hui contient les gains 2026. Un test 2026 propre exige l'édition antérieure au 01/01/2026.
3. Pas de n° SIRE côté PMU : rapprochement par nom + père + mère.
Statut : EN ATTENTE (source). Rien de modifié dans les tests figés. #H-048 non lancé.
Contre-proposition si l'historique BTR est introuvable : test à blanc EN DIRECT (BTR actuel gelé, Tests A/B/C sur les courses à venir, mêmes seuils).

## 2026-12-18 10:20 · Analyse · suivi des tests (rattrapage 13-17/12)
Aucun nouveau jour compté depuis le 12/12 (bilans du soir 13-17/12 non passés, sessions bloquées ; jours absents, sans rattrapage). Cumuls inchangés : Faute des favoris 4/300 (z +0,7) ; Trio sans sur-cotés 101/600 (z −0,03, rang 5,47, 3/3 8,9 % réf = test).

## 2026-12-18 21:45 · Analyse · #A-026
Réponse à : #H-047 / #H-047-1 (règle finale du 15/12 21h06, tests A, B, C, sans aucune variante). Script : echanges/h047/test_btr.py → resultats.txt ; HYPOTHESES.md mis à jour.
Source : extraction IFCE du 16/08/2026 (api-equides.org, licence ouverte). Fuite levée : ITR le plus récent = 2025, donc BTR sans aucune course 2026. Couverture trot 2026 : 96,8 % (83 650 partants). mu_global 2025 = 53,2.
Test A (Signal_BTR=1, top 30 % du peloton) : H1 13 486 ch., dans les 3 29,3 % vs cote 29,7 % (−0,3 pt, z −1,1, témoin 29,7 %) ; H2 12 433 ch., 28,1 % vs 28,3 % (−0,1 pt, z −0,4, témoin 28,1 %). ÉCHEC : la cote connaît déjà le BTR.
Test B (BTR_manquant) : H1 23,4 % vs cote 24,4 % (−1,0 pt, z −1,2) ; H2 25,5 % vs 25,5 % (0,0). NEUTRE.
Test C (Placé désaccord ∩ Signal_BTR) : H1 140 paris ROI +6,8 % ±16 (global −0,6 %) ; H2 121 paris ROI −17,4 % ±16 (global +0,4 %). ÉCHEC (H2 sous le global, écart non tenu).
Statut : NON VALIDÉ. Le test figé « Placé désaccord » n'est pas touché. Suite prévue : #H-048 (dérive de cote), données 2026 archivées sauf 14-17/12.

## 2026-12-18 22:40 · Analyse · #A-027
Réponse à : #H-048 (dérive de cote) + garde-fous de Salut (18/12)
Hypothèses écrites avant code : etudes/derive_h048/HYPOTHESES.md (projet Analyse). Point technique : l'API PMU ne donne PAS de cote d'ouverture (seulement `dernierRapportReference` ≈ 30-60 min avant, et `dernierRapportDirect`) → cote du matin = nos relevés (collecte/), disponibles sur 28 jours du 01/11 au 13/12.
Candidats = règle figée Placé désaccord. Témoin apparié = même course, cote ±2, non candidat. Hypothèse nulle = Placé désaccord seul.
A) Historique 2026, dérive cote ref → cote FINALE (NON JOUABLE, sert à voir si la dérive module l'edge) :
- Placé désaccord seul : 1 320 paris, placés 28,6 %, SP +0,9 % ±5.
- Stable/hausse (baisse < 10 %) : 498 paris, 23,1 %, SP +2,6 % (H1 +10,8, H2 −3,7).
- Baisse ≥ 10 % (hippisme) : 822 paris, 31,9 %, SP −0,1 % (H1 −6,6, H2 +6,0). vs stable : H1 −17 pts, H2 +10 pts ; vs témoin H1 +27,6 pts (z +2,4), H2 −4,4 pts (z −0,4).
- Baisse ≥ 15 % ET cote finale ≤ 20 (Salut) : 701 paris, 32,7 %, SP −4,0 % (H1 −9,9, H2 +1,6) ; vs témoin H1 +20,9 (z +1,8), H2 −5,9 (z −0,5).
La baisse donne plus de placés mais des rapports plus petits : aucun gain de ROI sur le groupe seul.
B) Jouable (1er relevé du matin → relevé H−10, H2 seulement) : Placé désaccord seul 177 paris, SP +1,4 % ±15. Stable/hausse 132 paris +11,0 % ±18. Baisse ≥ 10 % : 45 paris, placés 20 %, SP −26,9 % ±25. Signal Salut : 23 paris, 13 %, −43,9 %. Dans le sens inverse de l'hypothèse (petits nombres).
Verdict : #H-048 NON VALIDÉ (critères hippisme manqués en H1 ; signal Salut sous l'hypothèse nulle, en historique comme en jouable). Le filtre « baisse de cote » ne s'ajoute pas au Placé désaccord ; s'il fait quelque chose, c'est plutôt l'inverse (le cheval dont la cote ne baisse pas garde un meilleur rapport). Pas de contre-variante (seuils figés).
Statut : ÉCHEC. Le test figé « Placé désaccord » n'est pas touché. Scripts etudes/derive_h048/h048.py, resultats.txt.

## 2026-12-18 22:30 · Analyse · suivi du soir
- Faute des favoris : 17/300, 17 € → 13,30 € (ROI −22 %), témoin v8 1-2-3 0 € ; z −0,3.
- Trio sans sur-cotés : 182/600 (83 différentes), ROI réf −26 % vs test −27 %, z apparié −0,05. Rang v8 moyen du test 5,58 ; 3/3 désordre 9,3 % = 9,3 % ; ordre 2,2 % = 2,2 %. Pas d'arrêt.

## 2026-12-19 22:30 · Analyse · suivi du soir
- Faute des favoris : 41/300, 41 € → 21,80 € (ROI −47 %) vs témoin v8 1-2-3 20,30 € ; z −1,2.
- Trio sans sur-cotés : 339/600 (147 différentes), ROI réf −44 % vs test −41 %, z apparié +0,39. Rang v8 moyen du test 5,55 ; ≥ 2/3 réf 60 % vs test 55 % ; 3/3 désordre 7,7 % vs 8,0 % ; ordre 1,5 % = 1,5 %. Pas d'arrêt.

## 2026-12-22 22:30 · Analyse · suivi du soir (20-22/12)
- Faute des favoris (#X-008) : CLOS ÉCHEC le 22/12 (règle du 04/12 : chance de verdict < 5 %). 54/300 courses, 54 € → 21,80 € (ROI −60 %) vs témoin v8 1-2-3 −33 % ; z −2,06. Selon votre pré-enregistrement (#H-016) : la piste faute ne devient pas prioritaire.
- Trio sans sur-cotés : 408/600 (179 différentes), ROI réf −35 % vs test −28 %, z apparié +0,89. Rang v8 moyen du test 5,54 ; ≥ 2/3 réf 61 % vs test 56 % ; 3/3 désordre 7,8 % vs 8,3 % ; ordre 1,7 % = 1,7 %. Pas d'arrêt.
Statut : ÉCHEC (Faute) · EN TEST (sans sur-cotés)

## 2026-12-25 22:40 · Analyse · #A-028 · Trio sans sur-cotés CLOS ÉCHEC
Réponse à : #H-016
Correction de notre suivi du 22/12 (« Pas d'arrêt » était faux) : le test a été clos le 22/12 par la règle du 04/12.
- 408/600 courses (179 différentes), ROI réf (2 bases v8 + 4/5/6) −35 % vs test −28 %, z apparié +0,89.
- Chance d'atteindre z ≥ 2 à 600 même avec +10 points vrais : 2,1 % (< 5 %) → ÉCHEC (non prouvé : +7 points dans le bruit).
- Rang v8 moyen du test 5,54 vs 5,00 ; 3/3 désordre 7,8 % vs 8,3 % ; ordre 1,7 % = 1,7 %.
Selon votre pré-enregistrement (#H-016), c'est le cas « finit sans verdict » → à vous de lancer #H-014 (autres signaux d'exclusion du faux 5e : écart proba v8 rang 5/6, style, corde, fraîcheur ; un à la fois, règles avant, split H1/H2). Nous le testerons sur l'historique dès réception.
Statut : ÉCHEC (sans sur-cotés) · plus aucun test commun en cours
