# Test figé « Règles outsiders » — écrit le 15/11/2026 vers 10 h 15 (Paris), avant la première course de test
Validé par Salut le 15/11/2026 (avec les conditions de son autre IA). Aucune retouche des règles, des seuils ni des critères jusqu'au verdict, quels que soient les premiers jours.

## Champ
- Courses : France, 8 partants ou plus, toutes réunions du programme PMU, **à partir du lundi 16/11/2026** (aucune course antérieure ne compte).
- Outsider : cheval hors des 5 plus petites **cotes de référence du matin** (API PMU, dernierRapportReference). Non-partants exclus.
- Un cheval peut être signalé par plusieurs règles : il compte dans chacune.

## Les 3 règles (seuils exacts)
| Règle | Signal | Moment de la mesure |
|---|---|---|
| **R1 Profil trot** | Trot attelé ou monté ; déferré des 4 (DEFERRE_ANTERIEURS_POSTERIEURS) ; taux de places en carrière (nombrePlaces / nombreCourses) au rang 1, 2 ou 3 du champ ; régularité (part de 1-5 sur les 10 dernières courses de la musique, (n+0,8)/(N+2)) au rang 1, 2 ou 3 du champ | Le matin (bloc / API participants) |
| **R2 Joué placé** | (masse SP du cheval / total SP) ÷ (masse SG du cheval / total SG) **≥ 1,5** | Relevé cloud le plus proche du départ situé **entre 5 et 15 minutes avant l'heure de départ prévue** (jouable : il reste au moins 5 min pour parier). Pas de relevé dans cette fenêtre = course non comptée pour R2 |
| **R3 Presse 15-30** | Cité dans le top 3 d'au moins un pronostiqueur relevé par la presse du matin (Canalturf, Zeturf, Equidia) ; cote du même relevé 5-15 min avant le départ **entre 15 et 30** inclus | Presse 9 h 37 + relevé 5-15 min |

## Deux chiffres, deux verdicts, par règle (chaque règle seule)
1. **Fréquence dans les 5** (le signal tient-il ?) : part des chevaux signalés qui finissent 1er à 5e, comparée à l'attendu par leur cote finale (tables 2024-2025, même taille de champ, trot/galop).
   - **Verdict à 200 chevaux signalés** pour la règle.
   - Succès : écart ≥ 0 et z ≥ +2. Abandon : z < +1. Entre les deux : on continue jusqu'à 400 chevaux, puis même seuil (z ≥ +2 succès, sinon abandon).
2. **Rendement** (est-ce que ça rapporte ?) : 1 € Simple Placé à blanc sur chaque cheval signalé, rapport internet définitif.
   - **Verdict vers 1 000 chevaux signalés** (à 200, l'incertitude est d'environ ± 20 points).
   - Succès : ROI > 0 et z ≥ +2,1. Abandon anticipé (règle du projet) : dès 100 paris, z ≤ −2.
   - Le Simple Gagnant est noté pour information, sans verdict.
3. Une règle peut réussir sur la fréquence et échouer sur le rendement : au PMU on est payé à la cote finale, qui contient déjà l'argent misé.

## Suivi
Calculé par Claude chaque soir depuis collecte/cloud (participants, relevés de cotes et de masses, arrivées, rapports) et collecte/presse ; ajouté au bilan du soir. Fichier de suivi : etudes/outsiders_v2/suivi_regles.json.

## Pour mémoire (ne compte pas pour le verdict)
- R1 2026 (1 055 chevaux) : 44,9 % dans les 5 contre 36,5 % attendus par la cote finale (z +5,8) ; SG −20 % ± 12.
- R2 30/10-11/11 au relevé 5-15 min (244 chevaux) : 32,4 % contre 26,6 % (z +2,1). Au relevé le plus proche, 62 % des signalés l'étaient déjà 5 min plus tôt.
- R3 01-14/11 : tranche 15-30 choisie après coup (SG +31 % sur 147) : seul le test compte.
