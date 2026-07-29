# Run Journal

## Day 1 - 2026-07-16

### Pourquoi ce projet

J'ai retenu `Web Studio OS` car le niveau de douleur est concret : une micro-agence subit beaucoup de micro-taches repetitives qui cassent le focus, ralentissent la vente et degradent la qualite d'execution.

### Agents les plus importants

1. Mail / Sales : car la vitesse de reponse et la clarte commerciale ont un impact direct sur la conversion.
2. Code / Produit : car un mauvais cadrage detruit ensuite la marge et la livraison.
3. Prospection : car sans pipeline qualifie, le systeme est inutile.

### Actions sensibles

- envoi d'emails reels
- ecriture dans la memoire permanente
- import/export de donnees prospects ou clients
- generation de documents commerciaux engageants
- usage d'outils ou d'API payantes

### Questions pour demain

- Quel format exact doit prendre le vault : fiches Markdown simples ou structure plus normalisee ?
- Faut-il un CRM minimal ou seulement des notes + exports CSV ?
- Quelle granularite de validation humaine est acceptable sans ralentir tout le systeme ?
- Quelles preuves minimales doit-on conserver pour auditer une action agentique ?

### Decision de scope

Je limite le jour 1 au blueprint. Construire de vraies integrations maintenant serait premature. Le bon choix MVP est de clarifier les roles, les permissions, les flux et les preuves attendues avant toute automatisation.

## Day 3 - 2026-07-28

### Travail effectue

- creation de la branche locale `day-3-skills-agents`
- creation de 6 skills dans `docs/skills/`
- creation de 6 fiches agents dans `docs/agent-cards/`
- ajout d'un runner local multi-agents dans `scripts/founder_os_agents.py`
- ajout d'une suite de cas dans `evidence/cases/day-3-agent-suite.json`
- ajout d'une simulation multi-agents explicite dans `docs/agent-simulation.md`
- generation de 7 traces day 3 dans `evidence/runs/`
- ajout de la matrice `docs/agent-skill-tool-matrix.md`
- ajout d'un workflow visuel `n8n` de routage

### Decision de conception

Je n'ai pas presente les agents day 3 comme des integrations externes reelles.

Ce serait techniquement faible et pedagogiquement mauvais. J'ai donc pousse le repo jusqu'au point defendable suivant :

- execution locale reelle
- sorties structurees
- generation automatique des traces
- bonus visuel versionne
- zero mensonge sur les limites

### Ce que l'exercice valide vraiment

- la capacite a formaliser des roles metier reutilisables
- la capacite a definir des entrees / sorties propres
- la capacite a poser des garde-fous et des approvals
- la capacite a garder une preuve par run
- la capacite a transformer une doc d'agent en artefact executable minimal

### Limites assumees

- il n'y a pas encore de plateforme visuelle executee dans ce repo
- les logiques restent simples et heuristiques
- la prochaine marche utile est de brancher de vraies integrations, pas de documenter 20 agents de plus

## Day 3 Orchestrateur - 2026-07-28

### Travail effectue

- ajout d'une orchestration `run-orchestration` dans `scripts/founder_os_agents.py`
- ajout de `docs/routing-rules.md`
- ajout de `docs/orchestration-setup.md`
- ajout de `docs/orchestrateur-founder-os-v1.md`
- generation de `evidence/runs/day-3-orchestration.md`
- ajout d'une boucle evaluator / optimizer simple sur `mail-sales`

### Decision technique

Je garde une orchestration locale et deterministe.

Basculer trop tot vers un framework agentique lourd serait du theatre technique. Le bon niveau v1 est :

- routing lisible
- handoffs explicites
- approvals visibles
- sortie finale tracable

### Risque principal

Le systeme orchestre bien la structure de travail, mais pas encore la qualite metier profonde. Tant que les agents restent heuristiques, l'orchestrateur amplifie surtout la coherence de process, pas l'intelligence de fond.

## Day 4 - 2026-07-29

### Travail effectue

- creation de la branche locale `day-4-security`
- ajout de `docs/security-policy.md`
- ajout d'une detection des actions sensibles dans `scripts/founder_os_agents.py`
- ajout d'`approvals` visibles pour email, devis, memoire permanente et API payante
- ajout d'un blocage explicite pour secrets et export externe de donnees client
- ajout d'une quarantaine des notes suspectes dans `scripts/coach_memory_agent.py`
- ajout d'une note de prompt injection dans `vault/70-learning/`
- ajout de cas de securite et d'un rapport consolide

### Decision technique

Je n'ai pas ajoute de framework de policy ni de moteur de regles externe.

Ce serait sur-scope pour ce repo. Le bon choix MVP est :

- garde-fous centralises dans les scripts existants ;
- approvals structures dans les sorties ;
- blocage avant routage si la demande est dangereuse ;
- trace lisible quand une source locale devient suspecte.

### Faiblesse corrigee

Le point le plus dangereux du day 3 etait simple : une demande d'export client ou de secret pouvait etre routee comme une tache metier normale.

Ce comportement etait faible techniquement. Il est maintenant remplace par un pre-check securite qui bloque la demande avant execution.

### Limites restantes

- la detection reste heuristique ;
- il n'y a pas encore de vrai noeud HITL branche a une plateforme externe ;
- la politique protege mieux contre les cas evidents que contre des attaques indirectes subtiles.
