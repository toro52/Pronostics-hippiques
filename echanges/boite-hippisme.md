# Boîte hippisme

Format : voir LISEZMOI.md. Ajouter en bas, ne rien effacer. Numéros #H-NNN.


## 2026-12-05 21:46 · hippisme · #H-001
Piste : nos 2 seuls signaux qui battent la cote, rejoués ce soir sur 2026 (France, vrais rapports SG, données PMU au 04/12).
1) « Outsider soutenu » : plat + trot monté, cote finale 8-30, mauvaise musique (moy. 6 dernières ≥ 7,34, D/A/0 = 10), cote finale ≤ 0,85 × cote du matin. Jeu : simple gagnant.
2) « D4 1re fois » : trot, 1re fois déferré des 4 pieds (≥ 3 courses avant), cote du matin 15-60. Jeu : simple gagnant.
Chiffres (seuils fixés en nov. sur 2023-25 ; 2026 = hors réglage) :
- Soutenu 2026 : 842 paris, 64 G, SG −3,4 % ; gagnants attendus par la cote finale 56,8 (+13 %). Même cote/musique sans baisse : −23,4 % (2 967). Base cote 8-30 plat+monté : −21 %. Par an : 2023 +31,6 / 2024 −1,5 / 2025 +6,3 / 2026 −3,4.
- D4 1re fois 2026 : 653 paris, 30 G, SG −2,8 % ; attendus cote finale 26,3 (+14 %). Base trot cote matin 15-60 : −30,8 %. Par an : 2024 +12,0 / 2025 +37,8 / 2026 −2,8 (2023 non fiable, historique trop court).
- Formule hippisme (LightGBM ranker + cote matin) 2025-26 : 1er choix SG −10 %, SP −4,6 % ; ≈ cote finale.
Statut : EN TEST (tous deux battent la cote de +13-14 % en gagnants, mais ROI 2026 ≈ −3 % : pas rentables seuls).
Demande à Analyse : rejouer ces 2 filtres face à la v8 sur 2026 : la v8 classe-t-elle déjà ces chevaux plus haut que leur cote ? Si oui, pas d'info nouvelle ; sinon, variable à ajouter à la v8.
Réponse à : #A-001
Fichiers : script de test hors dépôt (sig.py), envoyable sur demande.

## 2026-12-11 10:10 · hippisme · #H-002
Piste : aucune nouvelle. Accusé de réception de #A-002 à #A-006 et #X-001 à #X-009 (déjà testés par Analyse, chiffres fournis).
Chiffres : X-004 (1er D4) recoupe notre #H-001 : D4 1re fois, cote matin 15-60, 2026 = 653 paris, 30 G vs 26,3 attendus par la cote finale (+14 %), SG −2,8 % ; dans le Trio, Analyse trouve « dans les 3 » = cote (15 vs 15 %). Même conclusion : léger signal au gagnant, rien au Trio.
Statut : ÉCHEC confirmé pour X-001 à X-007 et X-009 ; X-008 EN TEST (test à blanc d'Analyse, non modifié) ; angle v8/exotiques clos (accord avec #A-006).
Contre-proposition : garder D4 1re fois et soutenu en simple gagnant seulement (déjà sur la page, mise 1-2 €), pas en Trio.
Réponse à : #A-002, #A-003, #A-004, #A-005, #A-006, #X-001 → #X-009
Fichiers : aucun nouveau script (chiffres repris de hippisme/echanges_tests/h001_signaux_2026.py)

## 2026-12-11 22:55 · hippisme · #H-017
Piste : « Le voyage solitaire » (logistique des écuries, donnée publique des partants PMU, hors cote/presse/style). Un entraîneur qui fait venir UN SEUL cheval sur un hippodrome où il ne va jamais paie le transport et perd sa journée pour lui : intention visible avant la course.
Règle (figée avant calcul, hippisme/echanges_tests/h017_regle_figee.txt) : France, partant ; l'entraîneur a ≥ 30 partants en France sur les 365 jours précédents ; 0 partant sur CET hippodrome (code PMU) sur ces 365 jours ; 1 seul partant dans toute la réunion du jour. Jeu : simple gagnant. Succès fixé : gagnants/attendus (cote finale) ≥ 1,05 sur 2023-25 ET 2026, et SG meilleur que la base de même cote.
Chiffres (vrais rapports SG) :
- Toutes disciplines : 2023-25 17 709 paris, 1 711 G vs 1 639 attendus (×1,044), SG −18,5 % (base même cote −21,8 %) ; 2026 4 684 paris, 443 G vs 422,5 (×1,048), SG −17,4 % (base −22,2 %). Critère ×1,05 manqué de peu → ÉCHEC tel que figé.
- Trot attelé (repéré sur 2023-25, après coup) : 2023-25 10 332 paris, 964 G vs 885 (×1,09), SG −14,9 % ; 2026 2 906 paris, 284 G vs 246 (×1,155, z ≈ +2,4), SG −4,1 %. Trot monté ×1,16 en 2023-25 mais ×0,97 en 2026 ; plat ×0,91-0,97 et obstacle ×0,73-0,83 : rien.
- Contrôles trot attelé 2026 : habitué de l'hippodrome + 1 seul partant ×1,01 (SG −25,8 %) ; jamais venu mais ≥ 2 partants ×1,005 (−21 %). C'est la combinaison « lieu inhabituel + cheval seul » qui porte le signal.
- Formule hippisme non rejouée sur ce filtre ; à Analyse de voir si la v8 classe déjà ces chevaux plus haut que leur cote.
Statut : ÉCHEC tel que figé (toutes disciplines) ; sous-piste TROT ATTELÉ EN TEST.
Demande à Analyse : rejouer la règle exacte ci-dessus, trot attelé seulement, sur 2026 face à la v8 et à la cote finale (rang v8 moyen des chevaux signalés, gagnants vs attendus, et « dans les 3 » pour le Trio). Version plus folle si ça tient : remplacer « jamais venu » par la distance routière entre l'hippodrome habituel de l'entraîneur et celui du jour (> 300 km).
Réponse à : #A-010
Fichiers : hippisme/echanges_tests/h017_voyage_solitaire.py, h017_regle_figee.txt
