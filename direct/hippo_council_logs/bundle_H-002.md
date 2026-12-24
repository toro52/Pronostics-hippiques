=== HIPPO-COUNCIL BUNDLE #H-002 ===
DATE: 2026-12-24T12:54:09.858299
ID: H-002
QUESTION: Comment construirais-tu, en partant de zéro, un outil qui trouve les arrivées des courses PMU, dans l'ordre ou le désordre (3, 4 ou 5 premiers) ? Repères 2026 de l'outil actuel (classement par apprentissage automatique) : 3 bons chevaux sur 5 en moyenne, soit autant que la cote finale ; 3 premiers exacts dans le désordre 6,4 %, dans l'ordre environ 1,5 % ; Trio à environ -28 %. Données : toutes les courses depuis 2024, avec la carrière de chaque cheval, cotes, rapports, musique, conditions de course ; cotes du matin depuis novembre 2026 ; décision avant midi. Dis : 1) ce que l'outil doit prédire exactement, 2) la méthode, 3) comment il passe des chances aux tickets (ordre ou désordre, 10 € par jour), 4) l'idée que l'outil actuel n'a sans doute pas, 5) le premier test à faire et le résultat qui prouverait que ça ne marche pas, 6) le plafond réaliste selon toi. N'invente aucun chiffre.

--- QWEN (Mathématicien) ---
{
  "tour_1": {
    "_modele": "nvidia/nemotron-3.5-super-vl:free",
    "role": "qwen",
    "reformulation": "Traduire la demande de construction d'un outil de pronostic PMU en un protocole d'inférence statistique : prédire les 3, 4 ou 5 premiers chevaux (ordre et désordre) sur les courses de 2026, en s'entraînant exclusivement sur 2024-2025, et comparer le taux de succès et le rendement du modèle à la référence v8 et à la cote finale, avec un seuil figé et sans fuite de données.",
    "variable": "Variable cible : pour chaque course c, le classement des partants aux 3, 4 et 5 premières places, encodé en désordre (ensemble de chevaux) et en ordre (permutation exacte). Variable de résultat du ticket : indicateur binaire de succès (ticket gagnant/perdant) et gain net correspondant à une mise fixe de 10 € par jour de course. Variables explicatives autorisées : caractéristiques des chevaux (carrière, musique), conditions de course, cotes du matin (disponibles à partir de novembre 2026), rapports ; exclusion stricte de la cote finale et de tout indice recalculé sur 2026.",
    "population": "Population d'apprentissage : toutes les courses PMU françaises courues du 01/01/2024 au 31/12/2025. Population de test : toutes les courses PMU françaises courues du 01/01/2026 au 31/12/2026. Aucune exclusion : les courses avec données manquantes (cotes du matin, BTR, etc.) sont comptabilisées comme cas à part (ex. indicateur BTR_manquant) et non imputées.",
    "test_statistique": "Comparaiso
... [tronqué]

--- KIMI (Stratège) ---
{
  "tour_1": {
    "_error": "HTTP 429 sur https://openrouter.ai/api/v1/chat/completions : {\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"prime-intellect/intellect-4:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: https://openrouter.ai/workspaces/default/byok\",\"provider_name\":\"PrimeIntellect\",\"is_byok\":false,\"provider_error_code\":\"rate_limited\",\"limit_source\":\"upstream_provider_shared_pool",
    "_modeles_essayes": [
      "google/gemma-4-31b-it:free",
      "google/gemma-4-26b-a4b-it:free",
      "prime-intellect/intellect-4:free"
    ]
  },
  "tour_2": {
    "_error": "HTTP 429 sur https://openrouter.ai/api/v1/chat/completions : {\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"prime-intellect/intellect-4:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: https://openrouter.ai/workspaces/default/byok\",\"provider_name\":\"PrimeIntellect\",\"is_byok\":false,\"provider_error_code\":\"rate_limited\",\"limit_source\":\"upstream_provider_shared_pool",
    "_modeles_essayes": [
      "google/gemma-4-31b-it:free",
      "google/gemma-4-26b-a4b-it:free",
      "prime-intellect/intellect-4:free"
    ]
  }
}

--- DEEPSEEK (Red Team) ---
{
  "tour_1": {
    "_modele": "nvidia/nemotron-3.5-lightning:free",
    "role": "deepseek",
    "sens_hippique": "La construction d'un pronostiqueur à partir de données 2024-2025 pour prédire 2026 ignore la non-stationnarité des courses hippiques : ferrures, changements d'entraîneur, âge des chevaux, évolutions de piste et conditions météo peuvent totalement remodeler les classements d'une année sur l'autre, rendant les patterns passés fragiles.",
    "objections": [
      "L'utilisation de cotes du matin depuis novembre 2026 constitue une fuite de données 2026 pendant la période d'apprentissage contrainte jusqu'au 31/12/2025, violant la règle stricte d'aucune donnée de test dans l'entraînement.",
      "Le métrique \"3 bons chevaux sur 5 en moyenne, soit autant que la cote finale\" suggère que l'outil ne dépasse pas la simple cote PMU, ce qui en fait un pronostiqueur sans valeur ajoutée réelle par rapport au pari simple sur le favori.",
      "Les probabilités annoncées (3 exacts dans le désordre 6,4 %, dans l'ordre ~1,5 %, trio à -28 %) sont compatibles avec du bruit statistique ou une suradaptation aux données 2024-2025, et non avec une compétence prédictive soutenue sur 2026.",
      "Le critère \"population sans exclusion: on compte les cas manquants (ex. BTR_manquant), on n'impute pas\" réduit drastiquement l'effectif si de nombreux BTR sont manquants, rendant les pourcentages (6,4 %, 1,5 %, -28 %) instables sur des effectifs réduits.",
      "La décision \"avant midi\
... [tronqué]

=== FIN BUNDLE #H-002 ===

Instruction pour Claude (ce chat) :
1. Vérifie que la question ne rouvre pas un angle clos (annexe A).
2. Attrape les bugs de configuration (ex: BF sur signal fermé, odds inversés, mu_global sur l'année de test, fuites).
3. Produis un bloc JSON CADRAGE_CLAUDE prêt à coller en phase 2, avec : statut (OK / ANGLE_CLOS / RE-SEUILLAGE_REFUSE / CORRECTION_REQUISE), reformulation, règle_proposee, corrections, hash_rules.