# Texte à coller à Kimi ou DeepSeek

Bonjour. Je fais des pronostics PMU (courses françaises) avec deux assistants Claude. J'ai besoin d'idées NOUVELLES et TESTABLES.

**L'outil :** l'IA « v8 » (gradient boosting appris 2014→2025, jugé sur 2026, ~9 600 courses). Elle utilise : la cote PMU, l'Elo des adversaires, les données Equidia, les signaux PMU (évolution des cotes, masses), les temps. Elle trouve autant de chevaux dans les 5 premiers que la cote finale (3,01 sur 5), mais les paris restent négatifs (Trio v8 1-2-3 ≈ −28 % sur 2026).

**Mon problème :** les 1er et 2e sont souvent trouvés, mais un outsider 3e casse le Trio/Tiercé. Je vise les gros rapports (Trio, Tiercé, Quinté) avec un petit budget (Trio 1 à 3 €, Quinté 2 €).

**Déjà testé et en ÉCHEC face à la v8 (inutile de reproposer) :** Kelly, value bets, détecteur de valeur, régimes de marché ; interactions jockey×outsider, musique datée, calibrage local, trot/plat séparés ; réseau de neurones (transformer) ; modèles d'ordre d'arrivée (Plackett-Luce, LambdaRank) ; Harville corrigé ; commentaires de course, avis entraîneur, scénario de course/rythme/corde ; presse et pronostiqueurs ; « argent informé » (anomalies de cotes/masses) ; cheval « très joué » ; bases + champ d'outsiders ; dérive des bases ; Trio des mal-aimés ; outsider « caché » ; anciennes grilles à points (v36, v45).

**Ce que j'attends de toi :** 1 à 3 pistes, chacune au format ci-dessous. Uniquement des données publiques PMU (programme, partants, musique, cotes et masses en direct, rapports, arrivées) ou Equidia. Pas de données d'après la course.

```
Piste : (une phrase)
Règle exacte : (calcul ou filtre précis, écrit AVANT le test, avec seuils chiffrés)
Pari : (type, chevaux joués, mise)
Pourquoi la cote/v8 la raterait : (une phrase)
Résultat attendu : (ex. +X % de ROI ou +X pts de Trio trouvés vs v8)
```

Mes assistants la coderont et la testeront sur tout 2026, chiffres face à la v8 et à la cote finale.
