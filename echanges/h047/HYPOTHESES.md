# #H-047 BTR/CD — HYPOTHESES.md (écrit AVANT tout code, 18/12/2026)

Règle appliquée : version finale de Salut du 15/12 21h06 (population sans exclusion, BTR_connu / BTR_manquant, tests A, B, C, seuil P ≥ 0,70 figé). Rien n'est codé tant que la source n'est pas lisible.

## 1. Format de la source — NON CONFIRMÉ (bloquant)
- infochevaux.ifce.fr (vrai nom, sans tiret) : pages HTML derrière un pare-feu anti-robots Incapsula. Toute requête automatique depuis le cloud → 403 « Request unsuccessful. Incapsula incident ». Pas d'API JSON publique connue pour le BTR.
- data.gouv.fr (API Équidés / Fichier des équidés) : connexion coupée depuis le cloud (reset TLS). Contenu non vérifié. D'après son intitulé, c'est le fichier d'identification (nom, naissance, race, robe…) ; rien n'indique qu'il contienne BTR/CD. À vérifier.
- Contourner le pare-feu Incapsula avec un navigateur automatisé a été refusé par le garde-fou de la session : il faut l'accord explicite de Salut, ou une autre voie (export fourni par l'IFCE, fichier copié à la main, autre site).

## 2. Plat / obstacle
- Le BTR est l'indice génétique des courses AU TROT seulement (doc IFCE « Génétique trotteurs », 30/01/2024). Le galop n'a pas de BTR → test restreint au trot (conforme à la règle finale).

## 3. FUITE (point le plus grave)
- Le BTR est un BLUP qui intègre l'indice de performance du cheval lui-même (ITR, gains moyens par départ, saison 15/09 → 14/09) et est « mis à jour annuellement ».
- infochevaux n'affiche que le BTR ACTUEL. Lu aujourd'hui (déc. 2026), il contient les gains 2026 du cheval → tester sur 2026 mesurerait en partie le résultat lui-même. Le CD monte aussi avec le nombre de courses (même fuite).
- Seul BTR propre pour 2026 : l'édition publiée AVANT le 01/01/2026 (BTR 2025). À confirmer : infochevaux garde-t-il l'historique des BTR (la doc mentionne un « historique » pour l'ITR) ?
- Si pas d'historique : le test sur 2026 est invalide par construction ; seule voie propre = test à blanc EN DIRECT (BTR actuel figé, courses à partir du jour du gel).

## 4. Couverture trot 2026 (population, sans exclusion)
- historique/2026*.jsonl, France, trot attelé + monté : 6 699 courses, 83 965 partants (H1 3 547 c. / 43 941 ; H2 3 152 c. / 40 024).
- Taux BTR_connu : inconnu tant que la source est fermée. Attendu proche de 100 % pour les trotteurs français (BLUP calculé dès la généalogie) ; probablement manquant pour les étrangers (Suède, Italie…) → c'est exactement ce que mesure le Test B.

## 5. Identifiant / cache
- L'API PMU ne donne PAS le n° SIRE. idCheval = « NOM-MÈRE-PÈRE » ; pedigree.jsonl donne père/mère. Rapprochement par nom + mère + père (+ âge/sexe) ; ambiguïtés comptées dans BTR_manquant (pas d'imputation).
- Cache local prévu : etudes/btr_h047/cache_btr.jsonl (1 ligne par cheval, ≈ 25-30 000 trotteurs distincts 2025-2026), lecture lente (≤ 1 requête/s).

## 6. mu_global 2025
- Moyenne des BTR_raw des trotteurs partants en 2025 (historique/2025*.jsonl), avec la même édition de BTR que celle utilisée pour 2026.

## 7. Chemins
- Partants 2026 : /mnt/project-files/historique/2026MM.jsonl ; rapports placé : historique/rapports_tous.jsonl.
- Placé désaccord (règle figée 12/12) : etudes/desaccord_h023/ (test.py, simple.py, direct/regles_place_desaccord.md).

## 8. #H-048 (non lancé, en attente du verdict BTR)
- historique PMU : `dernierRapportReference` (cote de référence) et `dernierRapportDirect` (cote finale) par partant ; relevés cloud 10 min dans collecte/ (jours manquants : voir releves-cloud). Pas de champ « cote d'ouverture » identifié à ce stade.
