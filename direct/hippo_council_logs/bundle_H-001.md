=== HIPPO-COUNCIL BUNDLE #H-001 ===
DATE: 2026-12-23T20:13:11.852281
ID: H-001
QUESTION: Que proposez-vous pour briser le plafond de verre de l'application Expert Quinté ?

--- QWEN (Mathématicien) ---
{
  "tour_1": {
    "role": "qwen",
    "reformulation": "La question 'briser le plafond de verre' n'est pas une hypothèse testable. Elle exprime un objectif (améliorer la v8) sans spécifier le levier (variable, feature, architecture) ni la métrique de gain. Pour devenir testable, il faut une hypothèse de la forme : 'L'ajout de [variable X / modèle Y] entraîne une amélioration statistiquement significative de [métrique M] vs v8 sur 2026.'",
    "variable": "NON_DEFINIE (manque le challenger et la métrique : log-loss, accuracy top-k, ROI vs cote finale, etc.)",
    "population": "Courses Quinté+ PMU 2026 (estimation ~365 courses, tous champs confondus, sans exclusion).",
    "test_statistique": "NON_DEFINIE (dépend de la métrique : test apparié Wilcoxon/t-test sur delta log-loss par course ; ou test de signe sur nb victoires ; ou test de permutation sur ROI moyen).",
    "seuil": "z >= 2.58 (bilatéral, alpha=1%) ou p-value < 0.01. Correction de Bonferroni si multiples challengers.",
    "effectif_estime": "~365 courses (année 2026). Effectif effectif dépend du calendrier PMU réel.",
    "risques": [
      "Hypothèse non spécifiée (HARKing possible)",
      "Tests multiples si plusieurs pistes essayées séquentiellement",
      "Fuite temporelle si features 2026 utilisées pour l'apprentissage",
      "Biais de sélection si le challenger est choisi après coup d'œil sur 2026",
      "Petits effectifs si métrique rare (ex: quinté dans l'ordre)"
    ],
    "verdict": "NON_TESTABLE",
... [tronqué]

--- KIMI (Stratège) ---
{
  "tour_1": {
    "_modele_secours": "nvidia/nemotron-3.5-super-vl:free",
    "role": "kimi",
    "hypothese_cachee": "Que le modèle v8 n'a pas encore extrait toute l'information prédictive contenue dans les données publiques disponibles avant la course, et qu'une nouvelle règle ou un nouveau modèle pourrait capter un signal résiduel non encore arbitré par le marché PMU.",
    "pourquoi_le_marche_l_ignorerait": "Parce que la cote finale PMU agrège déjà les informations publiques et les mises des parieurs informés. Si un signal était dans les données publiques et facilement modélisable, la cote finale l'aurait déjà incorporé. Battre la cote finale de façon systématique suppose soit une information privée, soit une inefficacité comportementale durable, soit un surajustement sur 2025 qui ne se reproduira pas en 2026.",
    "critere_de_refutation": "Sur la période de test 2026, l'écart de rendement entre la nouvelle proposition et la cote finale n'est pas significatif (z faible, intervalle de confiance incluant zéro), ou le modèle est battu par la cote finale sur le nombre de courses et le montant des courses, sans compter les fuites ni le re-seuillage.",
    "angle_deja_ferme": "peut-être",
    "avis": "La question est trop ouverte pour lancer un codage. Il faut d'abord définir une règle figée, apprise sur les données jusqu'au 31/12/2025, sans la cote finale comme variable d'entrée, puis la confronter à v8 et à la cote finale sur 2026 avec période, nombre de courses, résultat 
... [tronqué]

--- DEEPSEEK (Red Team) ---
{
  "tour_1": {
    "_modele_secours": "nvidia/nemotron-3.5-lightning:free",
    "_parse_error": true,
    "_raw": ""
  },
  "tour_2": {
    "_modele_secours": "nvidia/nemotron-3.5-lightning:free",
    "_parse_error": true,
    "_raw": ""
  }
}

=== FIN BUNDLE #H-001 ===

Instruction pour Claude (ce chat) :
1. Vérifie que la question ne rouvre pas un angle clos (annexe A).
2. Attrape les bugs de configuration (ex: BF sur signal fermé, odds inversés, mu_global sur l'année de test, fuites).
3. Produis un bloc JSON CADRAGE_CLAUDE prêt à coller en phase 2, avec : statut (OK / ANGLE_CLOS / RE-SEUILLAGE_REFUSE / CORRECTION_REQUISE), reformulation, règle_proposee, corrections, hash_rules.