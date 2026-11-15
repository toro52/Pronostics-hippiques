# Test figé « R4 Courses lisibles » — écrit le 15/11/2026 vers 21 h 50 (Paris), avant la première course de test
Demandé par Salut le 15/11/2026 au soir (relecture v6.1 par son autre IA). Aucune retouche des seuils, des paris ni des critères jusqu'au verdict, quels que soient les premiers jours. Indépendant des 3 règles outsiders (R1-R3), qui ne changent pas.

## Champ
- Courses : France, 8 partants ou plus, toutes réunions du programme PMU, **à partir du lundi 16/11/2026** (aucune course antérieure ne compte).
- Analyse : **celle du matin**, IA arrivée v6 calculée par le code du bloc PMU matin v7.1 (cotes de référence du matin, cheval sans cote = 99), recalculée chaque soir par Claude depuis collecte/cloud (participants + performances du matin), comme bilan_v6.py. Jamais d'analyse de dernière minute.
- Les 5 retenus = les 5 meilleures chances IA « dans les 5 », dans l'ordre de l'IA (comme l'appli v6.1 : 1er choix = 1re chance IA).
- **Course lisible** : somme des chances IA des 5 retenus **≥ 3,3** (seuil de l'appli : « Course lisible »). Les autres courses ne comptent pas.
- Non-partant parmi les chevaux joués : le pari est compté remboursé (mise rendue) et exclu des verdicts.

## Les 3 paris suivis à blanc (1 € chacun, rapports internet définitifs, dividende pour 1 €)
| Pari | Chevaux |
|---|---|
| **2sur4** | 1er et 2e choix (gagné si les deux sont dans les 4 premiers) |
| **Simple placé** | 1er choix |
| **Tiercé désordre** | 1er, 2e et 3e choix, seulement dans les courses où le Tiercé est proposé (sinon rien) |

## Verdicts, pari par pari (chaque pari seul)
- **2sur4 : verdict à 300 paris. Simple placé : verdict à 300 paris. Tiercé désordre : verdict à 150 paris.**
- Succès : ROI > 0 et z ≥ +2,1 (z = gain moyen par euro ÷ son écart-type × √n).
- Abandon anticipé (règle du projet) : dès 100 paris, z ≤ −2.
- Sinon, échec au terme. Pas de prolongation.
- Le Tiercé est rare : si 150 paris ne sont pas atteints au 31/03/2027, verdict « non conclu » sur ce qu'on a.

## Pour information (ne compte pas pour le verdict)
- Chaque soir : nombre de courses lisibles, bons sur 5 réels contre la somme des chances IA annoncées.
- Origine (après coup, peu de paris, sur l'appli 01-14/11, 463 courses) : 2sur4 1-2 +41 % (53), Tiercé désordre +17 % (38), SP +4 % ; ouvertes et très ouvertes nettement perdantes. Seul le test compte.

## Suivi
Calculé par Claude chaque soir, ajouté au bilan du soir. Fichier de suivi : etudes/outsiders_v2/suivi_regle4.json.
