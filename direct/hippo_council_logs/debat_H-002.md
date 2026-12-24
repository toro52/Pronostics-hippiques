# Débat Hippo-Council #H-002

- Date : 2026-12-24
- Question : Donnez une règle jouable avant midi, avec les données qu'on a déjà, pour repérer l'outsider qui finit 3e.
- Statut : INCOMPLET (tour 1 seulement ; expert hippique muet)

## Tour 1 — réponses seules

### QWEN (Mathématicien) — nvidia/nemotron-3.5-super-vl:free
```json
{
  "role": "qwen",
  "reformulation": "Construire une règle de décision figée, utilisable à 10h30 au plus tard, qui sélectionne un outsider (non favori selon la v8 et la cote du matin) susceptible de terminer exactement 3e, en utilisant uniquement les données disponibles avant midi (v8, cotes 9h13 et 10h30, gains, plafond de gains de la course, partants, discipline, distance, allocation, driver, entraîneur, musique, ferrure, conditions), sans aucune donnée de 2026 ni cote finale.",
  "variable": "Indicateur binaire S = 1 si le cheval est un outsider (rang v8 > 3 et cote à 10h30 ≥ 10) ET ses gains sont inférieurs de moins de 3 000 € au plafond de gains de la course (0 ≤ plafond_gains_course − gains_cheval < 3000). Variable cible Y = 1 si le cheval termine exactement 3e.",
  "population": "Toutes les courses de trot PMU (attelé et monté) en France, période d'apprentissage du 01/01/2024 au 31/12/2025, période de test du 01/01/2026 au 31/12/2026. Seules les courses avec plafond de gains connu et cotes 10h30 disponibles. Aucun cheval exclu a priori ; les données manquantes sont comptabilisées comme catégorie 'manquant'.",
  "test_statistique": "Test Z de comparaison de deux proportions : proportion de Y=1 parmi les chevaux sélectionnés (S=1) vs proportion de Y=1 parmi les outsiders non sélectionnés (S=0). Statistique Z = (p1 − p0) / sqrt(p*(1−p)*(1/n1 + 1/n0)) avec p proportion poolée. Alternative unilatérale (p1 > p0). Comparaison secondaire du taux de 3e des sélectionnés vs taux de 3e des favoris v8.",
  "seuil": "Seuil de significativité alpha = 0,05 unilatéral, donc rejeter H0 si Z > 1,645. Seuil métier : gain net attendu positif vs cote finale après commission, mais le test statistique utilise Z > 1,645.",
  "effectif_estime": "Environ 6 000 à 9 000 courses de trot sur 2024-2025 ; estimé 400 à 700 chevaux sélectionnés (S=1) en apprentissage, et 150 à 300 en test 2026. Effectif minimal souhaité n1 ≥ 100 en test pour puissance suffisante.",
  "risques": [
    "Petit effectif d'outsiders remplissant la condition de plafond de gains (risque de surinterprétation d'un effet faible).",
    "Biais de sélection : la cote à 10h30 intègre déjà une partie de l'information du marché ; le plafond de gains peut être corrélé avec la forme récente non capturée par la v8.",
    "Fuite si le plafond de gains est recalculé avec les gains 2026 ou si des données post-10h30 s'infiltrent.",
    "Tests multiples si plusieurs seuils de cote ou de distance sont essayés sans correction (bonferroni).",
    "Données manquantes sur gains ou plafond non imputées, réduisant l'effectif."
  ],
  "verdict": "TESTABLE",
  "raison": "La règle utilise uniquement des variables connues à 10h30, le seuil est figé avant le test 2026, la population est définie, et un test Z unilatéral est applicable sur les données PMU historiques.",
  "regle_exacte": {
    "variables": [
      "rang_v8",
      "cote_10h30",
      "gains_cheval",
      "plafond_gains_course",
      "discipline",
      "distance_course"
    ],
    "seuils": "Sélectionner le cheval si : rang_v8 > 3 (outsider v8) ET cote_10h30 ≥ 10 (outsider marché) ET discipline = 'trot' ET 0 ≤ (plafond_gains_course − gains_cheval) < 3000 €. Si plusieurs chevaux sélectionnés dans une course, retenir celui ayant la cote 10h30 la plus basse (meilleur rapport probabilité/prix).",
    "courses_visees": "Courses PMU de trot attelé/monté en France, départ programmé, avec plafond de gains de la course renseigné, période d'apprentissage 01/01/2024–31/12/2025, test 01/01/2026–31/12/2026.",
    "pari": "Simple placé (mise unité fixe) sur le cheval sélectionné dans chaque course visée. Aucun pari si aucun cheval ne remplit les seuils.",
    "pourquoi_le_marche_le_rate": "Le marché pénalise les chevaux proches du plafond de gains car ils sont perçus comme en limite d'engagement, alors que cette proximité indique souvent un cheval bien engagé dans sa catégorie, capable de accrocher une place (3e) sans être favori, et donc sous-coté à 10h30."
  }
}
```

### KIMI (Philosophe) — google/gemma-4-26b-a4b-it:free
```json
{
  "role": "kimi",
  "hypothese_cachee": "L'outsider qui finit 3e n'est pas un cheval 'en manque de classe', mais un cheval 'en fin de cycle de performance' ou 'en transition de catégorie' dont la valeur intrinsèque est masquée par une musique récente décevante ou un changement de configuration (ferrure/distance) qui ne correspond pas encore à sa forme réelle.",
  "pourquoi_le_marche_l_ignorerait": "Le marché sur-réagit à la 'musique' (les derniers résultats) et à la proximité du plafond de gains. Un cheval proche du plafond est perçu comme un 'vieux serviteur' qui va plafonner, alors qu'il peut s'agir d'un pic de forme avant un changement de catégorie.",
  "critere_de_refutation": "Si l'augmentation de la probabilité de finir 3e ne se produit pas spécifiquement sur les chevaux ayant une musique récente médiocre mais des gains très proches du plafond de la course.",
  "angle_deja_ferme": "oui",
  "avis": "La piste du 'plafond de gains' est intéressante mais elle est trop proche de la notion de 'classe'. Pour trouver l'outsider 3e, il faut chercher l'asymétrie entre la valeur théorique (gains/plafond) et la perception de forme (musique/cote). Je suggère de ne pas regarder seulement la proximité du plafond, mais l'écart entre la proximité du plafond et la qualité de la musique récente.",
  "regle_exacte": {
    "variables": [
      "ecart_plafond_gains",
      "score_musique_recent"
    ],
    "seuils": "ecart_plafond_gains < 3000€ ET score_musique_recent < seuil_mediocre",
    "courses_visees": "Courses à forte allocation (engagement visé)",
    "pari": "Outsider (cote > 15/1) pour la 3e place",
    "pourquoi_le_marche_le_rate": "Le marché délaisse les chevaux 'proches du plafond' dès que leur musique récente décroche, créant une opportunité sur la place de 3e (le cheval qui 'fait sa course' sans gagner)."
  },
  "_note": "réponse de l'essai de 10h00 (gemma-4-26b) ; saturé aux essais suivants"
}
```

### DEEPSEEK (Expert hippique / Red Team) — z-ai/glm-5.3:free
```json
{
  "_error": "HTTP 429 sur https://openrouter.ai/api/v1/chat/completions : {\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"prime-intellect/intellect-4:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: https://openrouter.ai/workspaces/default/byok\",\"provider_name\":\"PrimeIntellect\",\"is_byok\":false,\"provider_error_code\":\"rate_limited\",\"limit_source\":\"upstream_provider_shared_pool"
}
```

## Pour Claude (le cerveau)
Lis tout l'échange, vérifie qu'aucun angle clos n'est rouvert, attrape les fuites et les
erreurs de configuration, puis écris le CADRAGE_CLAUDE (JSON : statut, reformulation,
regle_proposee, corrections, hash_rules) dans cadrage_H-002.json, à côté de ce fichier.
