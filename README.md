# Prototype de pronostic hippique

Toutes disciplines (trot attelé/monté, plat, obstacle), tous paris. Source : API publique du PMU.

## Fichiers
- `collect.py` : télécharge programmes, partants, cotes, musiques, arrivées et rapports définitifs, jour par jour (avec cache).
- `features.py` : transforme l'expertise hippique en variables : musique pondérée (dernières courses plus importantes, fautes D/A/T), carrière, gains, jockey, entraîneur, couple jockey/entraîneur, père par spécialité, cheval sur l'hippodrome, corde, poids, recul, ferrure, œillères, repos, écart de distance, variables relatives à la course, probabilité implicite des cotes. Toutes les stats historiques sont calculées **avant** la date de la course (pas de triche).
- `model.py` : LightGBM (classement, sans les cotes) → logit conditionnel par course pour calibrer → combinaison avec le marché (méthode Benter) → Harville pour couplé/trio/tiercé/quarté/quinté.
- `backtest.py` : découpage chronologique 60/20/20, compare la log-loss du modèle à celle des cotes et simule le ROI (simple gagnant/placé, couplé, trio) et la réussite tiercé/quarté/quinté désordre, par spécialité.
- `pronostics.py` : pronostics d'une journée avec probabilité, cote et indice de valeur (⭐ = cheval jugé sous-coté).

## Utilisation
```bash
pip install pandas pyarrow requests scikit-learn lightgbm scipy
python collect.py --debut 2023-01-01 --fin 2026-10-31   # plusieurs heures la première fois
python backtest.py                                     # → data/backtest.md
python pronostics.py --date 2026-11-02                 # → data/pronostics_2026-11-02.md
```

## État
La chaîne complète a été testée de bout en bout sur des données **synthétiques** (pour vérifier le code seulement, ces résultats ne veulent rien dire). Elle n'a pas encore tourné sur les vraies données PMU : les noms de champs de l'API et l'unité des dividendes (centimes supposés) seront vérifiés au premier téléchargement.

## Comment lire le backtest
Le critère clé : la ligne « Modèle + cotes » doit avoir une log-loss **plus basse** que « Cotes PMU ». Sinon, le modèle n'apporte rien que le marché ne sache déjà. Un ROI positif sur quelques centaines de paris peut être de la chance ; il faut le confirmer sur une période plus longue.
