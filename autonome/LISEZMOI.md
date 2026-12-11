# Outil sans Claude (GitHub Actions)

But : quand Claude est à sa limite d'usage, les tâches qui ne sont que des scripts continuent sur GitHub.

| Tâche GitHub | Copie de la tâche Claude | Heure (Paris) |
|---|---|---|
| « Sans Claude : IA v8 du matin » | IA v8 9h13 (publier.sh : v8, tickets, courses sensibles, v8.0) | 9h13 |
| « Sans Claude : relevés PMU » | Relevés PMU (collecte_cloud.py) | toutes les 10 min, 11h-21h |
| « Sans Claude : historique et temps (nuit) » | Historique PMU 6h23 + Temps de course 23h17 | 6h23 |

- Les tâches tournent dans le dépôt public **toro52/Pronostic-auto** (fichiers `.github/workflows/autonome-*.yml`, minutes gratuites) : ici les tâches GitHub sont refusées (facturation). Elles lisent ce dépôt avec le secret PRIVE.
- Les scripts sont les mêmes (copie dans `autonome/code`, recréés sous `/mnt/project-files` sur la machine GitHub). Après un changement d'un script ou d'un modèle : `bash autonome/maj_code.sh` puis commit.
- Données (historique, Equidia, temps, relevés, sorties) compressées dans la branche **donnees** (≈ 110 Mo), mises à jour par les tâches. Branche compactée chaque nuit.
- Appli : la v8 de GitHub n'est publiée dans `quinte-expert/ia-v7/` que si Claude ne l'a pas publiée (secours).
- GitHub démarre les tâches programmées avec parfois des heures de retard : chaque tâche est lancée toutes les heures et attend elle-même son heure (9h13, 6h23) ; les relevés tournent en boucle de 10h à 22h.
- Retour de Claude : `bash autonome/rapatrier.sh` recopie dans `/mnt/project-files` les relevés et v8 faits par GitHub (sans rien écraser), rattrape l'historique, puis compte ces jours dans les tests à blanc qui n'ont besoin que de la v8 et des relevés : Argent tôt, Faute des favoris, Outsider caché 💎, Trio sans sur-cotés (leurs scripts de suivi officiels, règles inchangées).
- Pas faits sans Claude : Ajustement Claude (c'est Claude qui juge, impossible sans lui), gels du matin Ordre / SG Benter / SG réseau+v8, relevé Couplé valeur, presse, bilans postés et messages.
- Coût : 0 € (dépôt public = minutes gratuites). Relevés toutes les 10 min comme Claude.
