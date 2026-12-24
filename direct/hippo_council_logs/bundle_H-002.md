=== HIPPO-COUNCIL BUNDLE #H-002 ===
DATE: 2026-12-24
ID: H-002
QUESTION: Donnez une règle jouable avant midi, avec les données qu'on a déjà, pour repérer l'outsider qui finit 3e.

--- QWEN (Mathématicien) ---
{
  "tour_1": {
    "role": "qwen",
    "reformulation": "Construire une règle de décision figée, utilisable à 10h30 au plus tard, qui sélectionne un outsider (non favori selon la v8 et la cote du matin) susceptible de terminer exactement 3e, en utilisant uniquement les données disponibles avant midi (v8, cotes 9h13 et 10h30, gains, plafond de gains de la course, partants, discipline, distance, allocation, driver, entraîneur, musique, ferrure, conditions), sans aucune donnée de 2026 ni cote finale.",
    "variable": "Indicateur binaire S = 1 si le cheval est un outsider (rang v8 > 3 et cote à 10h30 ≥ 10) ET ses gains sont inférieurs de moins de 3 000 € au plafond de gains de la course (0 ≤ plafond_gains_course − gains_cheval < 3000). Variable cible Y = 1 si le cheval termine exactement 3e.",
    "population": "Toutes les courses de trot PMU (attelé et monté) en France, période d'apprentissage du 01/01/2024 au 31/12/2025, période de test du 01/01/2026 au 31/12/2026. Seules les courses avec plafond de gains connu et cotes 10h30 disponibles. Aucun cheval exclu a priori ; les données manquantes sont comptabilisées comme catégorie 'manquant'.",
    "test_statistique": "Test Z de comparaison de deux proportions : proportion de Y=1 parmi les chevaux sélectionnés (S=1) vs proportion de Y=1 parmi les outsiders non sélectionnés (S=0). Statistique Z = (p1 − p0) / sqrt(p*(1−p)*(1/n1 + 1/n0)) avec p proportion poolée. Alternative unilatérale (p1 > p0). Comparaison secondaire du taux de 3e
... [tronqué]

--- KIMI (Stratège) ---
{
  "tour_1": {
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
      "seuils": "ecart_plafond_gains < 3000€ ET scor
... [tronqué]

--- DEEPSEEK (Red Team) ---
{
  "tour_1": {
    "_error": "HTTP 429 sur https://openrouter.ai/api/v1/chat/completions : {\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"prime-intellect/intellect-4:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: https://openrouter.ai/workspaces/default/byok\",\"provider_name\":\"PrimeIntellect\",\"is_byok\":false,\"provider_error_code\":\"rate_limited\",\"limit_source\":\"upstream_provider_shared_pool"
  }
}

=== FIN BUNDLE #H-002 ===

Instruction pour Claude (ce chat) :
1. Vérifie que la question ne rouvre pas un angle clos (annexe A).
2. Attrape les bugs de configuration (ex: BF sur signal fermé, odds inversés, mu_global sur l'année de test, fuites).
3. Produis un bloc JSON CADRAGE_CLAUDE prêt à coller en phase 2, avec : statut (OK / ANGLE_CLOS / RE-SEUILLAGE_REFUSE / CORRECTION_REQUISE), reformulation, règle_proposee, corrections, hash_rules.