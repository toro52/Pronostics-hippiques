# Backtest base (marché : cote final) — test du 2026-01-25 au 2026-10-31
Apprentissage : 33621 courses, calibration : 11464, test : 11408

## TOUTES (11408 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.8794 | 34.1% |
| Modèle seul (sans cotes) | 2.0599 | 27.3% |
| Modèle + cotes | 1.8764 | 34.1% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.1088 → modèle 4.1088 (λ2=1.00, λ3=1.00)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 25.0 | 7 | +4.0% |
| SG favori modèle | 11399.0 | 3887 | -10.6% |
| SG favori marché | 11399.0 | 3892 | -10.5% |
| SP favori modèle | 11171.0 | 6933 | -5.0% |
| Couplé gagnant (top Harville) | 10313.0 | 1455 | -18.3% |
| Couplé placé (top 2 modèle) | 10067.0 | 2750 | -13.0% |
| 2 sur 4 (top 2 modèle) | 7150.0 | 2637 | -15.5% |
| Trio (top Harville) | 9974.0 | 743 | -38.7% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 11159 | 8.6% |
| Quarté désordre | 10770 | 5.4% |
| Quinté désordre | 10067 | 3.6% |

Variables les plus utilisées : jk_n, ent_tx_top3, gains_par_course_z, car_tx_vict_z, gains_par_course, jours_repos, place_moy5_hist, log_gains_annee_rang, deferre_n, pere_spe_tx_top3, jk_tx_top3, ch_hippo_tx_top3

## OBSTACLE (929 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.8509 | 33.8% |
| Modèle seul (sans cotes) | 1.9720 | 25.8% |
| Modèle + cotes | 1.8459 | 34.0% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 3.7359 → modèle 3.7359 (λ2=1.00, λ3=1.00)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 5.0 | 1 | +162.0% |
| SG favori modèle | 929.0 | 316 | -10.4% |
| SG favori marché | 929.0 | 314 | -12.2% |
| SP favori modèle | 929.0 | 584 | -5.3% |
| Couplé gagnant (top Harville) | 698.0 | 101 | -17.0% |
| Couplé placé (top 2 modèle) | 654.0 | 184 | -13.0% |
| 2 sur 4 (top 2 modèle) | 431.0 | 158 | -14.5% |
| Trio (top Harville) | 667.0 | 57 | -36.3% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 862 | 10.0% |
| Quarté désordre | 791 | 7.0% |
| Quinté désordre | 654 | 4.4% |

## PLAT (4290 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.9287 | 31.6% |
| Modèle seul (sans cotes) | 2.0945 | 24.7% |
| Modèle + cotes | 1.9266 | 31.5% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 3.8914 → modèle 3.8914 (λ2=1.00, λ3=1.00)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 5.0 | 1 | -38.0% |
| SG favori modèle | 4285.0 | 1351 | -10.5% |
| SG favori marché | 4285.0 | 1353 | -10.5% |
| SP favori modèle | 4058.0 | 2509 | -7.5% |
| Couplé gagnant (top Harville) | 3620.0 | 452 | -22.8% |
| Couplé placé (top 2 modèle) | 3488.0 | 938 | -12.2% |
| 2 sur 4 (top 2 modèle) | 2709.0 | 1010 | -11.8% |
| Trio (top Harville) | 3500.0 | 284 | -25.7% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 4126 | 10.1% |
| Quarté désordre | 3878 | 6.9% |
| Quinté désordre | 3488 | 5.0% |

## TROT_ATTELE (5445 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.8414 | 36.4% |
| Modèle seul (sans cotes) | 2.0249 | 29.2% |
| Modèle + cotes | 1.8320 | 36.1% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.3131 → modèle 4.3131 (λ2=1.00, λ3=1.00)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 715.0 | 125 | -0.1% |
| SG favori modèle | 5441.0 | 1961 | -9.6% |
| SG favori marché | 5441.0 | 1979 | -9.4% |
| SP favori modèle | 5440.0 | 3401 | -2.3% |
| Couplé gagnant (top Harville) | 5271.0 | 804 | -15.3% |
| Couplé placé (top 2 modèle) | 5210.0 | 1463 | -11.2% |
| 2 sur 4 (top 2 modèle) | 3485.0 | 1297 | -17.1% |
| Trio (top Harville) | 5084.0 | 374 | -39.0% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 5428 | 7.7% |
| Quarté désordre | 5365 | 4.5% |
| Quinté désordre | 5210 | 3.1% |

## TROT_MONTE (744 courses test)
| Probabilités | log-loss (plus bas = mieux) | 1er choix gagnant |
|---|---|---|
| Cotes PMU | 1.9086 | 33.1% |
| Modèle seul (sans cotes) | 2.1061 | 24.1% |
| Modèle + cotes | 1.9104 | 32.4% |

Places (2e et 3e sachant le 1er), -log-vraisemblance : Harville 4.3193 → modèle 4.3193 (λ2=1.00, λ3=1.00)

| Pari (1 € par mise) | Mises | Gagnants | ROI |
|---|---|---|---|
| SG valeur | 13.0 | 0 | -100.0% |
| SG favori modèle | 744.0 | 241 | -18.0% |
| SG favori marché | 744.0 | 246 | -16.2% |
| SP favori modèle | 744.0 | 412 | -12.2% |
| Couplé gagnant (top Harville) | 724.0 | 94 | -19.9% |
| Couplé placé (top 2 modèle) | 715.0 | 162 | -26.8% |
| 2 sur 4 (top 2 modèle) | 525.0 | 162 | -26.3% |
| Trio (top Harville) | 723.0 | 42 | -47.5% |

| Combinaison (top modèle) | Courses | Réussite |
|---|---|---|
| Tiercé désordre | 743 | 6.3% |
| Quarté désordre | 736 | 2.6% |
| Quinté désordre | 715 | 1.5% |
