# Founder OS Blueprint

Ce repository pose les fondations d'un `Founder OS` pour une micro-agence de developpement web assistee par IA.

Le projet retenu pour ce blueprint est `Web Studio OS` : un systeme multi-agents concu pour aider un founder a gerer la prospection, le cadrage, la production, le suivi commercial et une partie de l'operationnel.

## Objectif

Le but n'est pas de construire toute la plateforme des le premier jour.

Le but est de definir clairement :

- le contexte business
- l'architecture cible
- les roles des agents
- les permissions et actions sensibles
- la strategie local/cloud
- les preuves attendues lors des executions

## Contenu du repo

- `docs/business-brief.md` : brief business du projet
- `docs/architecture.md` : architecture cible et schema Mermaid
- `docs/agent-roles.md` : definition detaillee des agents
- `docs/permissions-policy.md` : politique de permissions et actions sensibles
- `docs/memory-setup.md` : choix de la memoire locale et branchement du Coach
- `docs/coach-agent-config.md` : configuration du Coach local
- `docs/provider-choice.md` : choix provisoire entre local, cloud ou hybride
- `docs/run-journal.md` : journal de travail du jour 1
- `docs/skills/` : skills reutilisables par agent metier
- `docs/agent-cards/` : fiches agents metier
- `docs/agent-simulation.md` : simulation propre day 3
- `docs/agent-skill-tool-matrix.md` : matrice de gouvernance agents / skills / tools
- `docs/orchestrateur-founder-os-v1.md` : contrat de l'orchestrateur v1
- `docs/routing-rules.md` : grille de routing multi-agents
- `docs/orchestration-setup.md` : setup de l'orchestration v1
- `docs/security-policy.md` : policy securite day 4 et garde-fous
- `scripts/founder_os_agents.py` : runner local multi-agents day 3
- `evidence/cases/` : suite de cas reproductibles
- `evidence/screenshots/` : captures et preuves visuelles
- `evidence/runs/` : traces d'execution et journaux de runs
- `exports/` : livrables exportes ou documents intermediaires
- `automations/n8n/` : bonus no-code versionne pour actions importables
- `vault/` : memoire locale type Obsidian

## Agents couverts

Le blueprint couvre au minimum les agents suivants :

- Code / Produit
- SEO
- Prospection
- Mail / Sales
- Admin / Compta
- Coach

## Statut

Etat actuel : `day 4 security`

- structure du repo creee
- documentation principale redigee
- deux agents locaux reels documentes
- un runner local multi-agents ajoute
- une orchestration prospect v1 ajoutee
- six skills metier ajoutes
- six fiches agents ajoutees
- simulation multi-agents day 3 documentee
- sept traces de tests day 3 generees par script
- garde-fous day 4 ajoutes sur actions sensibles et prompt injection locale

Ce repo ne contient pas encore d'automatisation metier complete ni d'integrations externes reelles en production.
Il contient deux actions locales executables en CLI, un runner multi-agents avec garde-fous securite, un bonus `n8n` importable pour `draft_email_reply` et un bonus de routage visuel `n8n`.

## How To Run

Ce repo contient un agent local minimal executable en ligne de commande.

### Pre-requis

- `python3`
- ce repo clone localement

### Commandes

Run texte simple :

```bash
python3 scripts/founder_os_qualifier.py "Un artisan me demande un site vitrine pour vendre ses prestations de renovation. Il veut savoir le prix, le delai et ce qu'il doit fournir."
```

Run JSON :

```bash
python3 scripts/founder_os_qualifier.py --json "Un artisan me demande un site vitrine pour vendre ses prestations de renovation. Il veut savoir le prix, le delai et ce qu'il doit fournir."
```

Run depuis un fichier texte :

```bash
python3 scripts/founder_os_qualifier.py --input-file path/to/request.txt
```

Run via stdin :

```bash
echo "Un artisan me demande un site vitrine pour vendre ses prestations de renovation. Il veut savoir le prix, le delai et ce qu'il doit fournir." | python3 scripts/founder_os_qualifier.py
```

Recherche documentaire :

```bash
python3 scripts/search_knowledge_base.py --json "quelles actions demandent une validation humaine dans la policy"
```

Run Coach memoire :

```bash
python3 scripts/coach_memory_agent.py --json "A partir de mes notes, que dois-je apprendre cette semaine pour mieux lancer mon offre ?"
```

Run day 3 multi-agents :

```bash
python3 scripts/founder_os_agents.py run-suite --suite-file evidence/cases/day-3-agent-suite.json --output-dir evidence/runs
```

Run orchestration v1 :

```bash
python3 scripts/founder_os_agents.py run-orchestration --input "Un artisan veut un site vitrine pour vendre ses prestations et recevoir plus de demandes de devis." --output-file evidence/runs/day-3-orchestration.md --json
```

### Verification

La sortie doit contenir au minimum :

- besoin reformule
- agents a mobiliser
- risque principal
- validation humaine requise ou non
- prochaine action

### Reference

- configuration : [docs/first-agent-config.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/first-agent-config.md>)
- configuration Coach : [docs/coach-agent-config.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/coach-agent-config.md>)
- simulation day 3 : [docs/agent-simulation.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/agent-simulation.md>)
- matrice : [docs/agent-skill-tool-matrix.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/agent-skill-tool-matrix.md>)
- orchestrateur v1 : [docs/orchestrateur-founder-os-v1.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/orchestrateur-founder-os-v1.md>)
- routing : [docs/routing-rules.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/routing-rules.md>)
- setup orchestration : [docs/orchestration-setup.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/orchestration-setup.md>)
- runner day 3 : [scripts/founder_os_agents.py](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/scripts/founder_os_agents.py:1)
- preuve locale de reference : [evidence/runs/day-1-first-agent-local.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/runs/day-1-first-agent-local.md>)
- preuve locale Coach : [evidence/runs/day-2-coach-memory.md](</home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/runs/day-2-coach-memory.md>)
- cas day 3 : [evidence/cases/day-3-agent-suite.json](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/cases/day-3-agent-suite.json:1)
- preuves day 3 : `evidence/runs/day-3-agent-*.md`
- preuve orchestration v1 : [evidence/runs/day-3-orchestration.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/runs/day-3-orchestration.md:1)
- policy securite : [docs/security-policy.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/security-policy.md:1)
- cas securite : [founder_os/evals/security_cases.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/founder_os/evals/security_cases.md:1)
- rapport securite : [evidence/security-report.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/security-report.md:1)
- captures eventuelles : `evidence/screenshots/`

### Resultat attendu

Le run doit produire une qualification simple et prudente, sans promesse commerciale ferme sur le prix ou le delai sans validation humaine.

### Limites

- l'agent repose sur des regles simples, pas sur un raisonnement LLM
- l'orchestration v1 reste locale, deterministe et sans connecteurs reels
- la couverture des cas depend des heuristiques codees

## Bonus

Un workflow `n8n` importable est disponible pour l'action `draft_email_reply` :

- [automations/n8n/draft-email-reply-workflow.json](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/automations/n8n/draft-email-reply-workflow.json:1)
- [automations/n8n/founder-os-agent-router.json](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/automations/n8n/founder-os-agent-router.json:1)
- [automations/n8n/README.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/automations/n8n/README.md:1)

## Logique MVP

Le choix est volontairement sobre.

Construire des agents sans cadre clair cree vite de la confusion, de la dette et des risques de permissions. Ce repository sert donc d'abord a verrouiller les fondations avant de passer a l'execution.

## Suite logique

Les prochaines etapes pertinentes seraient :

1. relier le runner day 3 a de vraies sources de donnees ou outils
2. choisir un orchestrateur minimal persistant
3. brancher une trace automatique horodatee avec metadata de version
4. tester un premier flux simple de qualification prospect vers brouillon email
