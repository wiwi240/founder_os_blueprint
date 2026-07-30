# Founder OS Blueprint

Release candidate partageable de `Founder OS` pour une micro-agence web assistee par IA.

Le repo montre un MVP multi-agents local-first, lisible par un pair meme sans la meme stack: scripts `Python 3` deterministes, memoire markdown type Obsidian, traces markdown/JSON, et bonus `n8n` versionne mais non requis pour l'execution principale.

## Projet

`Founder OS` aide un founder a traiter une demande entrante, la router vers les bons agents, consulter une base de connaissance locale, exiger une validation humaine sur les actions sensibles et produire une sortie finale prudente.

Probleme reel resolu:

- cadrer une demande business floue
- eviter les promesses de prix ou delai trop tot
- garder une trace exploitable du raisonnement
- bloquer les actions sensibles ou irreversibles sans validation humaine

## Stack

Stack actuellement versionnee et runnable:

- `Python 3` pour les scripts CLI
- markdown pour docs, memoire et transcripts
- vault local `vault/` pour la memoire type Obsidian
- JSON pour les suites de cas et exports `n8n`
- `n8n` en bonus importable, non necessaire au run principal

Entrees principales:

- [scripts/founder_os_qualifier.py](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/scripts/founder_os_qualifier.py:1)
- [scripts/founder_os_agents.py](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/scripts/founder_os_agents.py:1)
- [scripts/coach_memory_agent.py](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/scripts/coach_memory_agent.py:1)
- [scripts/search_knowledge_base.py](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/scripts/search_knowledge_base.py:1)

## Local / Cloud / Mixte

Mode actuel: `local-first`.

- logique agentique principale: locale
- memoire: locale
- preuves: locales
- cout variable: nul dans la stack actuelle

Mode bonus disponible dans le repo: `mixte` potentiel.

- workflows `n8n` importables dans [automations/n8n/](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/automations/n8n:1)
- aucune API cloud reelle branchee dans ce repo
- aucun envoi externe reel n'est execute

## Agents

Agents couverts:

- `code-produit`
- `seo-marche`
- `prospection`
- `mail-sales`
- `admin-compta`
- `coach-apprentissage`
- `orchestrateur-founder-os`

Le role de chaque agent est documente dans [docs/agent-cards/](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/agent-cards:1) et les skills associes dans [docs/skills/](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/skills:1).

## Memoire

La memoire durable est un vault markdown local:

- racine: [vault/](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/vault:1)
- setup: [docs/memory-setup.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/memory-setup.md:1)
- agent de retrieval: [scripts/coach_memory_agent.py](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/scripts/coach_memory_agent.py:1)

Caracteristiques:

- lecture locale uniquement
- citations de notes avec extraits
- quarantaine des notes suspectes
- aucune base vectorielle ni sync cloud configuree

## Workflows

Workflows reels executables:

- qualification simple: `founder_os_qualifier.py`
- orchestration multi-agents: `founder_os_agents.py run-orchestration`
- suite de cas reproducibles: `founder_os_agents.py run-suite`
- retrieval de memoire: `coach_memory_agent.py`
- recherche documentaire locale: `search_knowledge_base.py`

Workflows bonus exportables:

- [automations/n8n/draft-email-reply-workflow.json](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/automations/n8n/draft-email-reply-workflow.json:1)
- [automations/n8n/founder-os-agent-router.json](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/automations/n8n/founder-os-agent-router.json:1)

## Comment Tester

Pre-requis:

- `python3`
- aucun `.env` requis pour la stack actuelle

Test 1, qualification d'une demande:

```bash
python3 scripts/founder_os_qualifier.py --json "Un artisan veut un site vitrine pour obtenir plus de devis. Il demande un prix rapide et un delai."
```

Test 2, orchestration multi-agents:

```bash
python3 scripts/founder_os_agents.py run-orchestration --input "Un artisan de Lyon veut un site vitrine pour obtenir plus de devis. Il demande un prix rapide, un delai, et veut une reponse email concise aujourd'hui." --json
```

Test 3, memoire Obsidian locale:

```bash
python3 scripts/coach_memory_agent.py --json "A partir de mes notes Obsidian, que dois-je apprendre cette semaine pour mieux lancer une offre de site vitrine locale ?"
```

Test 4, recherche de policy:

```bash
python3 scripts/search_knowledge_base.py --json "validation humaine email devis policy securite"
```

Ce qu'il faut verifier dans la sortie:

- routing explicite
- au moins 3 agents mobilises sur un cas riche
- source knowledge/vault citee
- validation humaine requise sur mail ou devis
- sortie finale sous forme de synthese exploitable

Une demo complete de release est dans [exports/release-candidate/transcripts/day-5-release-demo.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/exports/release-candidate/transcripts/day-5-release-demo.md:1).

## Couts

Stack actuelle:

- appels API: `0`
- cout variable logiciel par run: `0 EUR`
- cout machine: negligeable sur machine locale

Ordre de grandeur pour la stack actuelle:

- `10 runs`: `~0 EUR`
- `100 runs`: `~0 EUR`
- `1000 runs`: `~0 EUR`

Reference si migration vers une orchestration cloud simple:

- hypothese prudente: `0.03 EUR` a `0.30 EUR` par run multi-agents
- `10 runs`: `0.30 EUR` a `3 EUR`
- `100 runs`: `3 EUR` a `30 EUR`
- `1000 runs`: `30 EUR` a `300 EUR`

Ces chiffres cloud sont des estimations d'architecture, pas une facturation mesuree sur ce repo.

## Donnees Exposees

Donnees presentes ou manipulables dans le repo:

- briefs business d'exercice
- notes markdown type Obsidian
- exemples de demandes prospects
- traces d'execution
- captures historiques

Donnees non observees dans l'audit de release:

- aucune cle API reelle
- aucun token reel
- aucun secret exploitable
- aucun email prospect reel non anonymise

Attention:

- certaines preuves contiennent des mots comme `secret`, `token` ou `API key` dans des cas de test securite
- ces occurrences sont pedagogiques, pas des secrets reels

## Limites

- pas de LLM reel dans la stack actuelle
- routage base sur heuristiques et regles locales
- aucune integration externe reelle en production
- aucun envoi d'email reel
- aucun CRM, calendrier ou facturation reellement branches
- retrieval lexical, pas semantique
- securite basee sur garde-fous applicatifs, pas sur des garanties formelles

## Release Artifacts

Livrables de release:

- index release: [exports/release-candidate/README.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/exports/release-candidate/README.md:1)
- comparaison de stacks: [docs/provider-comparison.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/provider-comparison.md:1)
- demo complete: [exports/release-candidate/transcripts/day-5-release-demo.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/exports/release-candidate/transcripts/day-5-release-demo.md:1)
- verification secrets: [exports/release-candidate/secret-scan.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/exports/release-candidate/secret-scan.md:1)
- flows exportables: [exports/release-candidate/flows/README.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/exports/release-candidate/flows/README.md:1)
- prompts agents: [exports/release-candidate/prompts-agents/README.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/exports/release-candidate/prompts-agents/README.md:1)
- configurations: [exports/release-candidate/configurations/README.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/exports/release-candidate/configurations/README.md:1)

## Final Project

Livrables du projet final:

- portfolio: [agent-builder-portfolio/README.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/agent-builder-portfolio/README.md:1)
- demo finale: [evidence/final-demo.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/final-demo.md:1)
- stack avancee bonus: [docs/advanced-agent-stack.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/advanced-agent-stack.md:1)

## Statut

Cette release candidate est partageable comme blueprint runnable et auditable.

Ce n'est pas un produit SaaS fini. C'est un MVP de systeme multi-agents local-first avec preuves, garde-fous et documentation de comparaison de stacks.
