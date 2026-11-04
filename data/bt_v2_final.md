# Backtest v2 (marché : cote final) — test du 2026-01-25 au 2026-10-31
Apprentissage : 33621 courses, calibration : 11464, test : 11408

## TOUTES (11408 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.8794 | 34.1% |
| Modèle seul (sans cotes) | 2.0430 | 27.5% |
| Modèle + cotes | 1.8753 | 34.2% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.1114 → modèle 3.9880 (λ2=0.76, λ3=0.58)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 170.0 | 24 | -35.2% |
| SG favori modèle | 11399.0 | 3897 | -10.1% |
| SG favori marché | 11399.0 | 3892 | -10.5% |
| SP favori modèle | 11171.0 | 6927 | -4.9% |
| Couplé gagnant (top Harville) | 10313.0 | 1444 | -18.9% |
| Couplé placé (top 2 modèle) | 10067.0 | 2751 | -13.0% |
| 2 sur 4 (top 2 modèle) | 7150.0 | 2635 | -15.1% |
| Trio (top Harville) | 9974.0 | 746 | -36.0% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 11159 | 8.7% |
| Quarté désordre | 10770 | 5.5% |
| Quinté désordre | 10067 | 3.7% |

Variables les plus utilisées : gains_par_course_z, jk_n60, ent_tx_top3, car_tx_vict_z, deferre_n, jours_repos, gains_par_course, age_z, jk_n, pere_spe_tx_top3, jk_tx_top3, ch_hippo_tx_top3

## OBSTACLE (929 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.8509 | 33.8% |
| Modèle seul (sans cotes) | 1.9642 | 25.6% |
| Modèle + cotes | 1.8443 | 33.8% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 3.7380 → modèle 3.6531 (λ2=0.81, λ3=0.57)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 6.0 | 0 | -100.0% |
| SG favori modèle | 929.0 | 314 | -10.3% |
| SG favori marché | 929.0 | 314 | -12.2% |
| SP favori modèle | 929.0 | 574 | -7.1% |
| Couplé gagnant (top Harville) | 698.0 | 99 | -18.6% |
| Couplé placé (top 2 modèle) | 654.0 | 186 | -10.6% |
| 2 sur 4 (top 2 modèle) | 431.0 | 157 | -13.6% |
| Trio (top Harville) | 667.0 | 56 | -40.7% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 862 | 9.9% |
| Quarté désordre | 791 | 7.0% |
| Quinté désordre | 654 | 4.7% |

## PLAT (4290 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.9287 | 31.6% |
| Modèle seul (sans cotes) | 2.0941 | 24.2% |
| Modèle + cotes | 1.9266 | 31.8% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 3.8950 → modèle 3.8387 (λ2=0.80, λ3=0.69)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 104.0 | 27 | +11.8% |
| SG favori modèle | 4285.0 | 1362 | -9.2% |
| SG favori marché | 4285.0 | 1353 | -10.5% |
| SP favori modèle | 4058.0 | 2526 | -6.2% |
| Couplé gagnant (top Harville) | 3620.0 | 451 | -20.8% |
| Couplé placé (top 2 modèle) | 3488.0 | 949 | -8.8% |
| 2 sur 4 (top 2 modèle) | 2709.0 | 1009 | -10.7% |
| Trio (top Harville) | 3500.0 | 286 | -24.6% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 4126 | 10.2% |
| Quarté désordre | 3878 | 7.1% |
| Quinté désordre | 3488 | 5.1% |

## TROT_ATTELE (5445 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.8414 | 36.4% |
| Modèle seul (sans cotes) | 2.0076 | 30.4% |
| Modèle + cotes | 1.8311 | 36.3% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.3099 → modèle 4.1261 (λ2=0.73, λ3=0.54)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 1389.0 | 239 | +6.6% |
| SG favori modèle | 5441.0 | 1976 | -8.3% |
| SG favori marché | 5441.0 | 1979 | -9.4% |
| SP favori modèle | 5440.0 | 3409 | -1.8% |
| Couplé gagnant (top Harville) | 5271.0 | 804 | -14.9% |
| Couplé placé (top 2 modèle) | 5210.0 | 1454 | -12.0% |
| 2 sur 4 (top 2 modèle) | 3485.0 | 1283 | -17.9% |
| Trio (top Harville) | 5084.0 | 361 | -41.0% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 5428 | 7.5% |
| Quarté désordre | 5365 | 4.5% |
| Quinté désordre | 5210 | 3.0% |

## TROT_MONTE (744 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.9086 | 33.1% |
| Modèle seul (sans cotes) | 2.0828 | 24.7% |
| Modèle + cotes | 1.9068 | 33.3% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.3313 → modèle 4.1586 (λ2=0.80, λ3=0.57)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 141.0 | 18 | +37.7% |
| SG favori modèle | 744.0 | 248 | -14.5% |
| SG favori marché | 744.0 | 246 | -16.2% |
| SP favori modèle | 744.0 | 407 | -13.3% |
| Couplé gagnant (top Harville) | 724.0 | 88 | -22.0% |
| Couplé placé (top 2 modèle) | 715.0 | 158 | -26.2% |
| 2 sur 4 (top 2 modèle) | 525.0 | 163 | -24.5% |
| Trio (top Harville) | 723.0 | 44 | -38.1% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 743 | 6.9% |
| Quarté désordre | 736 | 2.6% |
| Quinté désordre | 715 | 1.7% |
