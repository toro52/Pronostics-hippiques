# active-memory handoff: Pronostics-hippiques — installation d'outils dans la session cloud

**Handoff #1** · 2026-12-04 · Lineage: #1 (2026-12-04): installation et test d'une série d'outils IA (MCP, plugins, gateways, scrapers) dans une session Claude Code cloud ; rien d'intégré au projet Pronostics-hippiques.

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: None active. If the user types /amcodeword, start every reply with the phrase they choose (default "Yes Boss!").
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** installer, configurer et tester dans la session Claude Code cloud les outils que l'utilisateur envoie (commandes d'install, liens GitHub), autour de son projet `toro52/Pronostics-hippiques`.
- **Done looks like:** chaque outil demandé installé et vérifié (ou bloqué avec une raison claire) ; non formulé explicitement par l'utilisateur.
- **Why it matters / context:** non précisé. Le projet Pronostics-hippiques (scripts Python de pronostics hippiques : `collect.py`, `model.py`, `quinte.py`, `backtest.py`…) n'appelle aucune IA et n'a été modifié par aucun de ces outils.

## 2. About the user (as relevant to this work)
- Compte GitHub `toro52`. Dépôts visibles : `toro52/Pronostics-hippiques` (privé), `toro52/Crypto-bot` (privé), `toro52/Omniroute` (rempli pendant ce chat).
- Travaille par commandes collées depuis des README et par liens GitHub, souvent sans consigne explicite ; répond très brièvement ("ok", "1", "Oui pour les deux").
- Utilise Claude Code (session cloud) ; a aussi Codex sur sa machine (commandes `codex plugin …` envoyées).

## 3. Style & communication
- **Language:** français (dernières questions de l'utilisateur en français : « Donc tous ces connecteurs te sont accessibles ? »). Le chat précédent répondait surtout en anglais ; passer au français.
- **Tone:** direct, concret, sans remplissage.
- **Reply length:** court ; dire ce qui a été fait, ce qui bloque, puis une question précise.
- **Formatting:** titres/gras courts, puces, blocs de commande ; emojis seulement dans les points d'étape.
- **Working style:** inspecter un outil (script d'install, hooks, compose, `.env`) avant de l'exécuter ; quand un lien arrive sans consigne, demander quoi en faire avec 2-3 options numérotées ; finir par ce qui n'a pas été vérifié (mode ponytail actif).
- **Avoid:** exécuter des commandes avec des valeurs factices (`<unified-key>`, `YOUR_KEY`) ; reconfigurer le trafic de Claude Code lui-même.

## 4. Hard rules (word for word)
1. Clés API : uniquement via le formulaire sécurisé (`request_credential`), « jamais dans le chat ». (règle appliquée tout le chat)
2. Ne rien pousser hors de la branche de travail `claude/awesome-sagan-0c7ol3` sur Pronostics-hippiques sans permission explicite ; pas de PR sans demande.
3. Ne pas lancer de commande qui redirige le trafic de cette session Claude Code vers un proxy tiers (`freellmapi setup-claude`, `headroom deploy`, `headroom wrap claude`) — refusé par le contrôle de permissions (« Undermining Oversight ») et risque de couper la session.

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Demandé la clé OpenRouter via le formulaire pour Strix | L'utilisateur a refusé (« User declined to provide the secret ») : ne pas redemander sans qu'il le propose |
| 2 | Tenté `npm i -g @perplexity-ai/mcp-server` + `claude mcp add` avec clé factice | Bloqué par le contrôle de permissions ; l'utilisateur a ensuite fourni sa propre commande HTTP (`127.0.0.1:8000/mcp`) |

## 6. Decisions
| Decision | Why |
|---|---|
| ponytail installé dans Claude Code, pas Codex | choix de l'utilisateur (« Install ponytail in Claude Code ») |
| Strix : fournisseur OpenRouter, cible tout le dépôt (`./`) | choix de l'utilisateur |
| OmniRoute : option 1, paquet npm `omniroute` 3.8.54 lancé localement | choix de l'utilisateur (« 1 ») |
| Code officiel OmniRoute copié dans `toro52/Omniroute`, branche `main` | l'utilisateur a répondu « ok » |
| freellmapi et Firecrawl (auto-hébergé Docker) lancés ici, Claude Code NON branché dessus | « Oui pour les deux » |
| Tout installé hors du dépôt (scratchpad, `~/.local`, global npm) | ne pas polluer Pronostics-hippiques |

## 7. Changed / rejected
- ❌ `npx freellmapi setup-claude --url http://localhost:3001 --api-key <unified-key>` (clé factice, reconfigure Claude Code)
- ❌ `uv sync --extra driver` / `uv run patchright install chromium` (pas de `pyproject.toml` dans Pronostics-hippiques ; Chromium déjà présent)
- Perplexity via paquet npm → serveur MCP HTTP `perplexity` à `http://127.0.0.1:8000/mcp` (ajouté, mais aucun serveur n'écoute : ECONNREFUSED)
- `codex plugin add ponytail@ponytail` → `claude plugin install ponytail@ponytail` (Codex non installé ici)
- Installeur officiel Strix (`curl … strix.ai/install | bash`, GitHub bloqué) → `uv tool install strix-agent` (PyPI)
- ❌ `headroom deploy` / `headroom wrap claude` (redirigeraient le trafic de la session)
- Fork complet d'OmniRoute → copie en un seul commit sans historique (clone complet trop lourd)

## 8. Data & facts (exact)
| Élément | Valeur |
|---|---|
| Branche de travail Pronostics-hippiques | `claude/awesome-sagan-0c7ol3` |
| Graphify workspace | `toro-s-workspace-b2eca3`, état `needs_github` |
| ponytail | v5.3.3, portée user |
| prompt-master | v1.8.2, `~/.claude/skills/prompt-master` |
| humanizer (Codex) | `~/.agents/skills/humanizer` |
| Strix | 1.8.0 (`/root/.local/bin/strix`), image `ghcr.io/usestrix/strix-sandbox:1.4.2`, `STRIX_LLM="openrouter/z-ai/glm-5.3"` |
| openGym | `localhost:8080`, code dans le scratchpad `…/scratchpad/openGym`, `.env` par défaut |
| OmniRoute | npm `omniroute` 3.8.54, `localhost:20128`, Playwright 1.63.0 ajouté, lancé avec `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers OMNIROUTE_SERVER_HOST=127.0.0.1 omniroute serve` |
| OmniRoute modèle qui marche | `auto` → `zai-org/glm-5.2` (fournisseur gratuit Cloudflare Playground) ; `uncloseai` rejette (inscription fermée) |
| `toro52/Omniroute` | branche `main`, commit `5f778da0` = copie de `cheaper-inference/OmniRoute@28434c89` (2026-12-04) ; clone local `/home/user/omniroute` |
| headroom | `headroom-ai` 0.45.0 (le paquet PyPI `headroom` 0.2.7 est un autre paquet, vide) ; proxy `127.0.0.1:8787` avec `OPENAI_TARGET_API_URL=http://127.0.0.1:20128` |
| headroom test inline | 14 753 → 7 574 tokens (−49 %), `smart_crusher`, 300 lignes conservées |
| headroom test proxy | 9 164 → 9 164 tokens, `transforms=none` ; `doctor` : 0 échec, 5 avertissements |
| freellmapi | `127.0.0.1:3001`, image `ghcr.io/tashfeenahmed/freellmapi:latest`, code setup premier compte : [secret removed: re-enter it] (lisible via `docker compose logs freellmapi`) |
| Firecrawl | `127.0.0.1:3002`, images prébuiltes, `ulimits` retiré, `docker-compose.override.yaml` ajoute le CA `/root/.ccr/ca-bundle.crt` ; scrape de `https://example.com` OK |
| État au 15:20 UTC | session redémarrée : Docker arrêté, ports 3001/3002/8080/8787/20128 tous muets |

## 9. People, terms & names
- **People:** utilisateur seul (GitHub `toro52`).
- **Terms & nicknames:** « connecteurs » = serveurs MCP ; scratchpad = `/tmp/claude-0/-home-user-Pronostics-hippiques/30d106b9-7e87-501a-a964-f98844cf0693/scratchpad`.
- **Names in use:** dossiers scratchpad `openGym`, `freellmapi`, `firecrawl`, `omniroute-src`, `strix`, `hrenv`, scripts `hr_test.py`, `hr_proxy.py`, logs `omniroute.log`, `headroom-proxy.log`, `dockerd.log`.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| Graphify MCP | connecté, pas prêt | workspace `toro-s-workspace-b2eca3` | l'utilisateur doit installer l'app GitHub `graphify-labs` (lien unique via `setup_status`, expire en quelques minutes) |
| ponytail, prompt-master, humanizer | installés | voir §8 | temporaires (conteneur) |
| Strix | installé, scan non lancé | voir §8 | manque clé OpenRouter |
| OmniRoute | installé, arrêté | npm global | relancer avec la commande §8 |
| headroom | installé, proxy arrêté | `uv tool` | relancer après OmniRoute |
| freellmapi | conteneur arrêté | scratchpad `freellmapi` | `docker compose up -d freellmapi` après `dockerd` ; aucun fournisseur configuré |
| Firecrawl | conteneurs arrêtés | scratchpad `firecrawl` | `docker compose up -d` après `dockerd` |
| openGym | conteneurs arrêtés | scratchpad `openGym` | `docker compose up -d` |
| MCP `perplexity` | configuré, en échec | `http://127.0.0.1:8000/mcp` | aucun serveur ; `claude mcp remove perplexity` pour le retirer |
| Pronostics-hippiques | inchangé | branche `claude/awesome-sagan-0c7ol3` | ce fichier `handoff-pronostics-hippiques.md` non commité |

Relance Docker : `(nohup dockerd > <scratchpad>/dockerd.log 2>&1 &)` puis attendre `docker info`.

## 11. Next steps
1. **Next action:** demander à l'utilisateur quoi faire des 4 liens en attente (claude-mem, claude-code-memory-setup, anthropics/skills, helallao/perplexity-ai) ou s'il veut revenir au projet Pronostics-hippiques.
2. Relancer Docker et les services seulement si l'utilisateur en a besoin.
3. Graphify : fournir un nouveau lien d'installation GitHub quand l'utilisateur est prêt.

## 12. Open questions ⚠️
- Liens envoyés sans consigne : `thedotmack/claude-mem` (doublon probable du plugin `cowork-mem`), `lucasrosati/claude-code-memory-setup`, `anthropics/skills` (plusieurs déjà actifs), `helallao/perplexity-ai` (client non officiel, CGU probablement enfreintes) — installer, lire, ou ignorer ?
- Strix : l'utilisateur veut-il fournir la clé OpenRouter plus tard ou lancer Strix sur sa machine ?
- Le MCP `perplexity` (port 8000) : quel serveur doit tourner derrière, ou faut-il le retirer ?

## 13. Re-attach checklist
- Nothing to attach. (Ce fichier suffit ; si nouvelle session cloud, tout l'installé ci-dessus a disparu.)

---
<sub>Audit: 13/13 sections · 3 rules · 2 corrections · 24 data points · secrets removed: yes · generated by active-memory</sub>
