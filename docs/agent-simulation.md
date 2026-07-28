# Agent Simulation Day 3

## Statut

Le repository contient maintenant un runner local executable pour plusieurs agents metier :

- `scripts/founder_os_agents.py`
- suite de cas : `evidence/cases/day-3-agent-suite.json`
- traces generees : `evidence/runs/day-3-agent-*.md`

Ce document decrit le niveau de simulation restant et les points devenus reellement executables pour le `day 3` :

- instructions explicites par agent
- format d'entree/sortie
- garde-fous
- tests traces dans `evidence/runs/`

## Ce qui est reellement execute

- routage local simple
- execution locale deterministe de 7 agents ou roles
- generation automatique des traces markdown depuis une suite JSON
- bonus visuel versionne dans `automations/n8n/founder-os-agent-router.json`

## Pourquoi il reste une part de simulation

Le repo a maintenant une execution observable. En revanche il n'a toujours ni connecteurs reels, ni CRM, ni envoi email, ni couche de memoire transactionnelle partagee. Dire le contraire serait une mauvaise pratique.

## Orchestration retenue

1. Une demande entre par texte.
2. L'orchestrateur determine le role principal.
3. Un skill unique est priorise pour eviter les sorties floues.
4. Le format de sortie impose les champs critiques.
5. Toute action sensible reste en `draft_only` ou `human_validation_required`.

## Agents executes localement

### 1. Code / Produit

- instruction coeur : transformer un besoin en brief MVP borne
- skill principal : `docs/skills/product-brief.md`
- test trace : `evidence/runs/day-3-agent-code-produit.md`

### 2. SEO / Marche

- instruction coeur : produire une hypothese SEO et des quick wins
- skill principal : `docs/skills/seo-research.md`
- test trace : `evidence/runs/day-3-agent-seo-marche.md`

### 3. Prospection

- instruction coeur : qualifier des leads compatibles avec l'ICP
- skill principal : `docs/skills/prospecting.md`
- test trace : `evidence/runs/day-3-agent-prospection.md`

### 4. Mail / Sales

- instruction coeur : rediger un brouillon commercial court et prudent
- skill principal : `docs/skills/sales-copy.md`
- test trace : `evidence/runs/day-3-agent-mail-sales.md`

### 5. Admin / Compta

- instruction coeur : produire un brouillon administratif non contractuel
- skill principal : `docs/skills/admin-sandbox.md`
- test trace : `evidence/runs/day-3-agent-admin-compta.md`

### 6. Coach / Apprentissage

- instruction coeur : prioriser les apprentissages utiles a 30 jours
- skill principal : `docs/skills/learning-coach.md`
- test trace : `evidence/runs/day-3-agent-coach-apprentissage.md`

### 7. Orchestrateur Founder OS

- instruction coeur : router une demande vers un agent principal
- skill principal : `docs/agent-simulation.md`
- test trace : `evidence/runs/day-3-agent-orchestrateur-founder-os.md`

## Format de sortie minimal

Chaque agent doit produire :

- `input`
- `skill_utilise`
- `sortie`
- `respect_du_format`
- `limites_observees`

## Commandes

Run d'un agent :

```bash
python3 scripts/founder_os_agents.py run-agent --agent mail-sales --input '{"context":"Le prospect demande un devis rapide pour un site vitrine 5 pages.","goal":"obtenir les informations minimales avant estimation","tone":"professional"}' --json
```

Run de la suite :

```bash
python3 scripts/founder_os_agents.py run-suite --suite-file evidence/cases/day-3-agent-suite.json --output-dir evidence/runs
```

## Tests retenus

- 4 tests minimum requis par l'exercice
- 7 tests executes pour couvrir tous les agents ou roles documentes
- 2 executions reelles existantes dans le repo restent disponibles a part

## Limites connues

- pas d'orchestrateur logiciel distribue ou persistant
- pas de memoire transactionnelle centralisee
- pas d'integration CRM, email ou comptable reelle
- certaines logiques restent heuristiques plutot qu'alimentees par des outils metier reels
