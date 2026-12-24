# Débat Hippo-Council #H-002

- Date : 2026-12-24T12:54:09.858299
- Question : Comment construirais-tu, en partant de zéro, un outil qui trouve les arrivées des courses PMU, dans l'ordre ou le désordre (3, 4 ou 5 premiers) ? Repères 2026 de l'outil actuel (classement par apprentissage automatique) : 3 bons chevaux sur 5 en moyenne, soit autant que la cote finale ; 3 premiers exacts dans le désordre 6,4 %, dans l'ordre environ 1,5 % ; Trio à environ -28 %. Données : toutes les courses depuis 2024, avec la carrière de chaque cheval, cotes, rapports, musique, conditions de course ; cotes du matin depuis novembre 2026 ; décision avant midi. Dis : 1) ce que l'outil doit prédire exactement, 2) la méthode, 3) comment il passe des chances aux tickets (ordre ou désordre, 10 € par jour), 4) l'idée que l'outil actuel n'a sans doute pas, 5) le premier test à faire et le résultat qui prouverait que ça ne marche pas, 6) le plafond réaliste selon toi. N'invente aucun chiffre.
- Statut : EN_ATTENTE_CLAUDE

## Tour 1 — réponses seules

### Mathématicien — nvidia/nemotron-3.5-super-vl:free
```json
{
  "_modele": "nvidia/nemotron-3.5-super-vl:free",
  "role": "qwen",
  "reformulation": "Traduire la demande de construction d'un outil de pronostic PMU en un protocole d'inférence statistique : prédire les 3, 4 ou 5 premiers chevaux (ordre et désordre) sur les courses de 2026, en s'entraînant exclusivement sur 2024-2025, et comparer le taux de succès et le rendement du modèle à la référence v8 et à la cote finale, avec un seuil figé et sans fuite de données.",
  "variable": "Variable cible : pour chaque course c, le classement des partants aux 3, 4 et 5 premières places, encodé en désordre (ensemble de chevaux) et en ordre (permutation exacte). Variable de résultat du ticket : indicateur binaire de succès (ticket gagnant/perdant) et gain net correspondant à une mise fixe de 10 € par jour de course. Variables explicatives autorisées : caractéristiques des chevaux (carrière, musique), conditions de course, cotes du matin (disponibles à partir de novembre 2026), rapports ; exclusion stricte de la cote finale et de tout indice recalculé sur 2026.",
  "population": "Population d'apprentissage : toutes les courses PMU françaises courues du 01/01/2024 au 31/12/2025. Population de test : toutes les courses PMU françaises courues du 01/01/2026 au 31/12/2026. Aucune exclusion : les courses avec données manquantes (cotes du matin, BTR, etc.) sont comptabilisées comme cas à part (ex. indicateur BTR_manquant) et non imputées.",
  "test_statistique": "Comparaison de proportions de succès (tickets gagnants) et de rendement moyen par course du modèle candidat contre le modèle v8 et contre la cote finale, sur les courses de 2026. Statistique Z pour deux proportions : Z = (p_candidat - p_reference) / racine(p_mise_en_commun * (1 - p_mise_en_commun) * (1/n_candidat + 1/n_reference)). Pour le gain net quotidien, test t apparié sur les différences de rendement jour par jour.",
  "seuil": "Seuil de significativité α = 0,05 (bilatéral), donc |Z| > 1,96 pour rejeter l'hypothèse nulle d'égalité de performance. Aucun réajustement de ce seuil après connaissance des résultats 2026.",
  "effectif_estime": "Nombre de courses d'apprentissage = dénombrement des courses PMU 2024-2025 dans la base (non spécifié ici). Nombre de courses de test = dénombrement des courses PMU 2026 dans la base (non spécifié ici). Le nombre de tickets quotidiens dépend du nombre de courses par jour et de la règle de sélection à figérer dans l'hypothèse #H-NNN.",
  "risques": [
    "Petits effectifs dans certaines sous-populations (courses à handicap, courses avec peu de partants, cotes du matin manquantes avant novembre 2026).",
    "Tests multiples : évaluation sur 3, 4 et 5 premiers, en ordre et en désordre, sans correction (Bonferroni, FDR) augmente le risque d'erreur de type I.",
    "Biais de sélection : les cotes du matin ne sont disponibles que depuis novembre 2026 ; un modèle les utilisant ne peut être testé équitablement sur l'année entière 2026.",
    "Fuite de données : utilisation de la cote finale comme prédicteur, ou recalcul d'indices (gains, BTR, CD) intégrant des informations de l'année 2026.",
    "Non-indépendance des observations : mêmes chevaux, entraîneurs, jockeys et hippodromes reviennent d'une course à l'autre, violant l'hypothèse i.i.d. du test Z classique.",
    "Sur-apprentissage : trop de paramètres réglés sur 2024-2025 par rapport au nombre de courses, avec risque de surperformance factice en apprentissage.",
    "Absence de gestion de bankroll : mise fixe de 10 €/jour ignore le nombre variable de courses quotidiennes et le risque de ruine."
  ],
  "verdict": "TESTABLE",
  "raison": "Le problème peut être formulé comme un test d'hypothèse statistique précis (variable cible, population délimitée par dates, statistique Z, seuil α figé) sans nécessiter de chiffres inventés ; les effectifs réels se dénombrent dans la base existante. La contrainte « pas de fuite » et « pas de re-seuillage » est intégrable dans le protocole."
}
```

### Philosophe — aucune réponse
```json
{
  "_error": "HTTP 429 sur https://openrouter.ai/api/v1/chat/completions : {\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"prime-intellect/intellect-4:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: https://openrouter.ai/workspaces/default/byok\",\"provider_name\":\"PrimeIntellect\",\"is_byok\":false,\"provider_error_code\":\"rate_limited\",\"limit_source\":\"upstream_provider_shared_pool",
  "_modeles_essayes": [
    "google/gemma-4-31b-it:free",
    "google/gemma-4-26b-a4b-it:free",
    "prime-intellect/intellect-4:free"
  ]
}
```

### Expert hippique / Red Team — nvidia/nemotron-3.5-lightning:free
```json
{
  "_modele": "nvidia/nemotron-3.5-lightning:free",
  "role": "deepseek",
  "sens_hippique": "La construction d'un pronostiqueur à partir de données 2024-2025 pour prédire 2026 ignore la non-stationnarité des courses hippiques : ferrures, changements d'entraîneur, âge des chevaux, évolutions de piste et conditions météo peuvent totalement remodeler les classements d'une année sur l'autre, rendant les patterns passés fragiles.",
  "objections": [
    "L'utilisation de cotes du matin depuis novembre 2026 constitue une fuite de données 2026 pendant la période d'apprentissage contrainte jusqu'au 31/12/2025, violant la règle stricte d'aucune donnée de test dans l'entraînement.",
    "Le métrique \"3 bons chevaux sur 5 en moyenne, soit autant que la cote finale\" suggère que l'outil ne dépasse pas la simple cote PMU, ce qui en fait un pronostiqueur sans valeur ajoutée réelle par rapport au pari simple sur le favori.",
    "Les probabilités annoncées (3 exacts dans le désordre 6,4 %, dans l'ordre ~1,5 %, trio à -28 %) sont compatibles avec du bruit statistique ou une suradaptation aux données 2024-2025, et non avec une compétence prédictive soutenue sur 2026.",
    "Le critère \"population sans exclusion: on compte les cas manquants (ex. BTR_manquant), on n'impute pas\" réduit drastiquement l'effectif si de nombreux BTR sont manquants, rendant les pourcentages (6,4 %, 1,5 %, -28 %) instables sur des effectifs réduits.",
    "La décision \"avant midi\" exclut les scratches de dernière minute et les variations de dernière heure, faussant l'évaluation réelle de la capacité de l'outil à gérer la réalité du terrain PMU."
  ],
  "fuites_possibles": [
    "Cotes du matin extraites de données 2026 mais utilisées comme variables d'entrée avant la coupure du 31/12/2025.",
    "Indices BTR ou CD lus post-entraînement qui intègrent déjà les gains 2026, recalculés à posteriori.",
    "Toute variable dérivée de la cote finale (interdite) mais masquée sous un autre nom (ex. écart cote-morning, surcote).",
    "Moyennes glissantes ou seuillages adaptatifs qui, bien qu'annoncés non réseuillables, pourraient être ajustés après coup pour faire matcher les résultats 2026."
  ],
  "cas_ou_ca_casse": [
    "Si le modèle apprend des patterns 2024-2025 stables, mais que 2026 introduit de nouveaux chevaux non classés, des changements de réglementation PMU ou des tracés de piste modifiés, les prédictions s'effondrent.",
    "Si \"3 bons chevaux sur 5\" est en réalité une réplique de la répartition des cotes finales, l'outil n'a aucune compétence informative au-delà du pari simple sur le favori, et les tickets générés auront un taux de réussite identique ou pire.",
    "L'objectif \"3, 4 ou 5 premiers\" en ordre ou désordre avec un budget de 10 €/jour implique un nombre de combinaisons élevé ; avec des taux de réussite aussi faibles (1,5 % en ordre), le coût des tickets perdants éclipsera rapidement les gains, menant à une perte nette certifiée par le -28 % du trio.",
    "L'absence d'exclusion mais comptage des manquants peut créer un biais de sélection si les courses avec BTR manquant ont systématiquement des caractéristiques différentes (ex. courses de faible intérêt, conditions météo extrêmes)."
  ],
  "verdict": "A_REJETER",
  "raison": "L'outil proposé repose sur des données 2024-2025 pour prédire 2026, mais la non-stationnarité hippique, la fuite potentielle des cotes du matin novembre 2026 et les faibles taux de réussite annoncés (1,5 % en ordre, -28 % trio) indiquent que l'outil ne dépasse pas la cote PMU et perd en valeur attendue ; les contraintes de non-re-seuillage et pas de données 2026 rendent la construction d'une règle viable impossible sans casser les règles d'évaluation."
}
```

## Tour 2 — réactions

### Mathématicien — nvidia/nemotron-3.5-super-vl:free
```json
{
  "_modele": "nvidia/nemotron-3.5-super-vl:free",
  "role": "qwen",
  "d_accord_avec": [
    "Les cotes du matin ou indices recalculés sur 2026 ne doivent jamais entrer dans l'apprentissage 2024-2025 sous peine de fuite de données.",
    "L'évaluation sur 3, 4 et 5 premiers, en ordre et en désordre, sans correction de tests multiples, gonfle le risque d'erreur de type I.",
    "Les observations ne sont pas indépendées (mêmes chevaux, entraîneurs, jockeys, hippodromes), ce qui fragilise le test Z classique i.i.d.",
    "Les petits effectifs sur certaines sous-populations rendent les taux de succès instables."
  ],
  "desaccords": [
    "Je conteste le verdict A_REJETER : le problème reste statistiquement TESTABLE même si la performance attendue est faible ou négative. Un test d'hypothèse peut être conçu et exécuté ; l'échec contre la cote finale est un résultat valide, pas une impossibilité.",
    "Je conteste que les cotes du matin depuis novembre 2026 constituent automatiquement une fuite : si elles sont traitées comme manquantes pour 2024-2025 et janvier-octobre 2026, et disponibles uniquement novembre-décembre 2026 avec un indicateur de manquante, il n'y a pas d'information du futur dans l'entraînement.",
    "Je conteste l'argument de non-stationnarité comme motif de non-testabilité : c'est un risque de décalage de distribution (train/test), à gérer par un protocole figé, pas une raison de rejeter la construction du test.",
    "Je conteste l'idée que \"3 bons chevaux sur 5 = cote finale\" implique une absence de valeur ajoutée sans test statistique formel : seule la comparaison de proportions avec seuil alpha et correction peut trancher."
  ],
  "questions_aux_autres": {
    "deepseek": "Acceptez-vous qu'un protocole de test puisse être statistiquement valide (TESTABLE) même si l'effet attendu est nul ou négatif, et que l'échec du test contre la cote finale constitue un résultat probant plutôt qu'un motif de rejet a priori ?"
  },
  "position_revisee": "L'outil est TESTABLE à condition de : (1) définir la variable cible comme indicateur binaire de succès pour les tickets 3/4/5 premiers, ordre et désordre, sur chaque course de 2026 ; (2) entraîner exclusivement sur 01/01/2024-31/12/2025 sans aucune variable 2026 ; (3) traiter les cotes du matin comme manquantes en dehors de novembre-décembre 2026 avec indicateur de manquante, sans imputation ; (4) utiliser un test Z pour proportions ou test exact de Fisher pour petits effectifs, et un test t apparié pour le gain net quotidien ; (5) appliquer une correction de tests multiples (ex. Bonferroni sur les 6 combinaisons 3/4/5 × ordre/désordre) avec alpha = 0,05 figé ; (6) ne pas re-seuiller après avoir vu les résultats 2026. Le verdict reste TESTABLE, mais avec une puissance statistique probablement faible et une non-indépendance des observations à reconnaître.",
  "verdict": "TESTABLE"
}
```

### Philosophe — aucune réponse
```json
{
  "_error": "HTTP 429 sur https://openrouter.ai/api/v1/chat/completions : {\"error\":{\"message\":\"Provider returned error\",\"code\":429,\"metadata\":{\"raw\":\"prime-intellect/intellect-4:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: https://openrouter.ai/workspaces/default/byok\",\"provider_name\":\"PrimeIntellect\",\"is_byok\":false,\"provider_error_code\":\"rate_limited\",\"limit_source\":\"upstream_provider_shared_pool",
  "_modeles_essayes": [
    "google/gemma-4-31b-it:free",
    "google/gemma-4-26b-a4b-it:free",
    "prime-intellect/intellect-4:free"
  ]
}
```

### Expert hippique / Red Team — nvidia/nemotron-3.5-lightning:free
```json
{
  "_modele": "nvidia/nemotron-3.5-lightning:free",
  "role": "deepseek",
  "d_accord_avec": [
    "La formulation du problème en protocole statistique par le mathématicien clarifie les contraintes et les variables impliquées.",
    "L'identification des risques par le mathématicien (non-indépendance, sur-apprentissage, biais de sélection) est pertinente.",
    "L'accent mis sur le rendement net et non seulement sur le taux de succès est crucial pour évaluer la valeur réelle d'un outil de pari.",
    "L'importance rappelée de ne pas modifier les tests figés et de respecter les contraintes de données."
  ],
  "desaccords": [
    "L'utilisation potentielle des cotes du matin novembre 2026 comme variable d'entrée pendant la période d'apprentissage 2024-2025 constitue une fuite de données 2026, violant la règle stricte d'aucune donnée de test dans l'entraînement ; il est impossible de les utiliser sans casser la contrainte temporelle.",
    "L'affirmation que le problème est 'TESTABLE' suppose que les cotes du matin peuvent être intégrées équitablement, ce qui n'est pas le cas si l'entraînement s'arrête fin 2025 ; cela crée un biais inévitable entre l'entraînement et le test.",
    "Le plafond réaliste annoncé implicitement par les métriques actuelles (3 bons chevaux sur 5, taux de 1,5 % en ordre, trio -28 %) indique que tout nouvel outil qui ne dépasse pas la cote finale n'a aucune valeur ajoutée économique, et engendrera des pertes nettes avec un budget de 10 €/jour.",
    "La population sans exclusion mais comptage des manquants risque d'introduire un biais systématique si les courses avec données manquantes (BTR manquant, cotes du matin manquantes avant novembre) ont des caractéristiques différentes (courses de faible intérêt, conditions météo extrêmes, etc.), faussant les proportions de succès.",
    "La décision 'avant midi' exclut les scratches et variations de dernière minute, ce qui fausse l'évaluation réelle de la capacité de l'outil à gérer la réalité du terrain PMU ; le test ne pourra pas être généralisé à toutes les courses de 2026."
  ],
  "questions_aux_autres": {
    "qwen": "Comment comptez-vous gérer l'utilisation des cotes du matin disponibles uniquement à partir de novembre 2026 tout en respectant la contrainte d'apprentissage jusqu'au 31/12/2025 sans fuite de données ? Prévoyez-vous d'exclure les courses des mois janvier-octobre 2026 où ces cotes ne sont pas disponibles, et quel sera l'impact sur l'effectif de test ?"
  },
  "position_revisee": "Tout modèle entraîné sur 2024-2025 et jugé sur 2026 sans accès à aucune variable de données 2026 (y compris cotes du matin avant novembre 2026) aura une capacité prédictive limitée, probablement équivalente à la cote finale, voire inférieure en raison de la non-stationnarité hippique (changements de ferrure, entraîneur, âge, conditions météo). Le plafond réaliste en termes de valeur attendue est donc proche de la cote PMU, et tout ticket généré pour couvrir les 3-4-5 premiers dans l'ordre ou désordre avec un budget de 10 €/jour entraînera mécaniquement une perte nette compte tenu des faibles taux de réussite (1,5 % en ordre, 6,4 % désordre). L'outil doit soit être conçu pour n'utiliser que des features strictement 2024-2025 (pas de cotes du matin novembre 2026 pendant l'entraînement), soit accepter que son efficacité sera inférieure à la référence v8 et à la cote finale. Le test statistique doit impérativement comparer le rendement net après mise, et non seulement le taux de succès, pour éviter de valider un outil perdant sous prétexte d'un taux légèrement supérieur. De plus, la gestion de la décision 'avant midi' doit être définie de manière à ne pas exclure artificiellement les scratches, ou alors les résultats ne seront pas représentatifs de l'année complète 2026.",
  "verdict": "A_REJETER"
}
```

## Pour Claude (le cerveau)
Lis tout l'échange, vérifie qu'aucun angle clos n'est rouvert, attrape les fuites et les
erreurs de configuration, puis écris le CADRAGE_CLAUDE (JSON : statut, reformulation,
regle_proposee, corrections, hash_rules) dans cadrage_H-002.json, à côté de ce fichier.
