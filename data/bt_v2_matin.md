# Backtest v2 (marché : cote matin) — test du 2026-01-25 au 2026-10-31
Apprentissage : 28667 courses, calibration : 9694, test : 9942

## TOUTES (9942 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.9624 | 31.8% |
| Modèle seul (sans cotes) | 2.0381 | 27.4% |
| Modèle + cotes | 1.9429 | 31.7% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.0875 → modèle 4.0180 (λ2=0.81, λ3=0.66)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 8666.0 | 1175 | -10.7% |
| SG favori modèle | 9934.0 | 3153 | -13.8% |
| SG favori marché | 9934.0 | 3162 | -13.0% |
| SP favori modèle | 9931.0 | 5967 | -8.2% |
| Couplé gagnant (top Harville) | 8935.0 | 1097 | -28.8% |
| Couplé placé (top 2 modèle) | 8706.0 | 2181 | -20.5% |
| 2 sur 4 (top 2 modèle) | 6957.0 | 2342 | -22.6% |
| Trio (top Harville) | 8604.0 | 567 | -45.4% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 9711 | 7.6% |
| Quarté désordre | 9352 | 5.2% |
| Quinté désordre | 8706 | 3.5% |

Variables les plus utilisées : jk_n60, gains_par_course_z, ent_tx_top3, gains_par_course, jours_repos, car_tx_vict_z, deferre_n, age_z, pere_spe_tx_top3, jk_tx_top3, ch_hippo_tx_top3, jk_n

## OBSTACLE (848 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.9393 | 30.5% |
| Modèle seul (sans cotes) | 1.9927 | 26.7% |
| Modèle + cotes | 1.9153 | 33.0% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 3.8077 → modèle 3.7603 (λ2=0.86, λ3=0.62)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 599.0 | 62 | -5.5% |
| SG favori modèle | 848.0 | 280 | -6.3% |
| SG favori marché | 848.0 | 259 | -15.3% |
| SP favori modèle | 848.0 | 503 | -8.1% |
| Couplé gagnant (top Harville) | 653.0 | 81 | -22.3% |
| Couplé placé (top 2 modèle) | 616.0 | 152 | -20.7% |
| 2 sur 4 (top 2 modèle) | 431.0 | 134 | -27.7% |
| Trio (top Harville) | 622.0 | 47 | -34.1% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 793 | 8.7% |
| Quarté désordre | 733 | 5.7% |
| Quinté désordre | 616 | 3.6% |

## PLAT (3994 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 2.0382 | 28.0% |
| Modèle seul (sans cotes) | 2.0957 | 24.0% |
| Modèle + cotes | 2.0187 | 27.8% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 3.9357 → modèle 3.9153 (λ2=0.84, λ3=0.80)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 3642.0 | 456 | -17.2% |
| SG favori modèle | 3990.0 | 1109 | -16.0% |
| SG favori marché | 3990.0 | 1118 | -13.6% |
| SP favori modèle | 3987.0 | 2297 | -11.5% |
| Couplé gagnant (top Harville) | 3359.0 | 347 | -32.9% |
| Couplé placé (top 2 modèle) | 3234.0 | 752 | -22.1% |
| 2 sur 4 (top 2 modèle) | 2517.0 | 816 | -20.9% |
| Trio (top Harville) | 3240.0 | 200 | -43.2% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 3834 | 7.8% |
| Quarté désordre | 3601 | 5.9% |
| Quinté désordre | 3234 | 4.5% |

## TROT_ATTELE (4443 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.8960 | 35.5% |
| Modèle seul (sans cotes) | 1.9896 | 29.8% |
| Modèle + cotes | 1.8666 | 35.4% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.2573 → modèle 4.1259 (λ2=0.78, λ3=0.60)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 5146.0 | 746 | -8.1% |
| SG favori modèle | 4439.0 | 1569 | -11.2% |
| SG favori marché | 4439.0 | 1578 | -11.3% |
| SP favori modèle | 4439.0 | 2771 | -5.5% |
| Couplé gagnant (top Harville) | 4285.0 | 623 | -20.9% |
| Couplé placé (top 2 modèle) | 4226.0 | 1138 | -17.3% |
| 2 sur 4 (top 2 modèle) | 3484.0 | 1216 | -22.1% |
| Trio (top Harville) | 4105.0 | 305 | -37.8% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 4428 | 7.7% |
| Quarté désordre | 4369 | 4.8% |
| Quinté désordre | 4226 | 3.3% |

## TROT_MONTE (657 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.9799 | 31.5% |
| Modèle seul (sans cotes) | 2.0870 | 26.5% |
| Modèle + cotes | 1.9723 | 31.8% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.2173 → modèle 4.1308 (λ2=0.85, λ3=0.61)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 661.0 | 77 | -20.5% |
| SG favori modèle | 657.0 | 209 | -15.3% |
| SG favori marché | 657.0 | 207 | -18.1% |
| SP favori modèle | 657.0 | 379 | -8.8% |
| Couplé gagnant (top Harville) | 638.0 | 72 | -27.8% |
| Couplé placé (top 2 modèle) | 630.0 | 143 | -21.4% |
| 2 sur 4 (top 2 modèle) | 525.0 | 161 | -24.6% |
| Trio (top Harville) | 637.0 | 39 | -40.1% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 656 | 6.7% |
| Quarté désordre | 649 | 3.4% |
| Quinté désordre | 630 | 1.3% |
