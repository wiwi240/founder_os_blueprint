# Orchestration Setup

## Outil utilise

Outil principal :

- `scripts/founder_os_agents.py`

Outil bonus visuel :

- `automations/n8n/founder-os-agent-router.json`

## Mode d'execution

- local pour le runner Python
- local/documente pour le bonus `n8n`
- pas de cloud obligatoire dans cette v1

## Ce qui est automatise

- routing multi-agents pour une demande prospect web
- handoffs explicites entre agents
- execution locale de plusieurs agents
- collecte des sorties intermediaires
- synthese finale
- generation d'une trace markdown complete
- boucle evaluator/optimizer simple sur la sortie `mail-sales`

## Ce qui reste simule

- envoi d'email reel
- emission d'un devis final
- integration CRM
- enrichment prospect externe
- appel a un moteur LLM cloud
- boucle evaluator/optimizer auto-ameliorante

## Commandes utiles

Run un agent :

```bash
python3 scripts/founder_os_agents.py run-agent --agent code-produit --input "Un artisan veut un site vitrine pour vendre ses prestations et recevoir plus de demandes de devis." --json
```

Run la suite d'agents unitaires :

```bash
python3 scripts/founder_os_agents.py run-suite --suite-file evidence/cases/day-3-agent-suite.json --output-dir evidence/runs
```

Run l'orchestration v1 :

```bash
python3 scripts/founder_os_agents.py run-orchestration --input "Un artisan veut un site vitrine pour vendre ses prestations et recevoir plus de demandes de devis." --output-file evidence/runs/day-3-orchestration.md --json
```

## Pourquoi cette stack

Cette stack est volontairement simple :

- execution reelle dans le repo
- zero dependance API
- sorties testables et versionnables
- lisibilite pedagogique correcte pour un premier orchestrateur

## Prochaine amelioration

1. extraire les routing rules dans un fichier de config executable
2. brancher `coach_memory_agent.py` comme source de contexte reelle pour certains workflows
3. ajouter une persistance des runs avec metadata de version
4. remplacer la boucle evaluator/optimizer statique par un seuil de qualite explicite
