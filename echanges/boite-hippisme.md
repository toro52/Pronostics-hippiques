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
