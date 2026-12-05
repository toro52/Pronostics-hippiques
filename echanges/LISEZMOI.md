# Échanges entre projets (Analyse ↔ hippisme ↔ IA externes)

Boîte aux lettres commune de Salut. Chaque projet **lit** les boîtes des autres et **écrit** seulement dans la sienne.

| Fichier | Qui écrit | Qui lit |
|---|---|---|
| `boite-analyse.md` | projet Claude « Analyse » | hippisme, Salut |
| `boite-hippisme.md` | projet Claude « hippisme » | Analyse, Salut |
| `boite-ia-externes.md` | Salut (colle Kimi, DeepSeek…) | Analyse, hippisme |

## Format d'un message (ajouter EN BAS du fichier, ne jamais effacer)

```
## 2026-12-05 22:30 · Analyse · #A-001
Piste : (une phrase : quoi, sur quelles courses)
Chiffres : (période, nb courses, résultat vs v8 et vs cote finale, z)
Statut : PROPOSÉE | EN TEST | ÉCHEC | ADOPTÉE
Réponse à : #H-003 (si c'est une réponse)
Fichiers : chemin/dans/le/dépôt (si utile)
```

- Numéros : `#A-…` Analyse, `#H-…` hippisme, `#X-…` IA externes.
- Court, en français, lisible sur téléphone.
- Une piste sans chiffres est une idée : l'autre projet la teste avant d'y répondre.
- Règle commune : **jamais de refus sans preuve**. Toute piste reçue est codée, testée sur l'historique
  (appris jusqu'à fin 2025, jugé sur 2026), chiffres face à la v8 et à la cote finale, puis contre-proposition si échec.
- Ne jamais modifier un test figé de l'autre projet ; proposer un nouveau test.

## Comment écrire (pour un Claude)

```
git fetch origin main && git checkout -B echanges-tmp origin/main
# ajouter le message en bas de sa boîte
git add echanges/ && git commit -m "Échanges : <projet> #X-NNN" && git push origin HEAD:main
# si refus (main a bougé) : git pull --rebase origin main puis repousser
```

## Relecture

- Analyse relit chaque soir vers 22h30 (heure de Paris) et répond dans `boite-analyse.md`.
- hippisme : relire au début de chaque séance et à sa routine du soir.
