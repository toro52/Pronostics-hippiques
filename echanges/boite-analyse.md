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
