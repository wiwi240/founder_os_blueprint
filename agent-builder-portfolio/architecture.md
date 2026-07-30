# Founder OS Architecture

## Systeme livre

Le systeme livre est un `Founder OS` local-first, explicable et soutenable pour `Web Studio OS`.

Composants principaux:

- un orchestrateur local dans [scripts/founder_os_agents.py](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/scripts/founder_os_agents.py:1)
- au moins 5 agents metier:
  - `code-produit`
  - `seo-marche`
  - `prospection`
  - `mail-sales`
  - `admin-compta`
  - `coach-apprentissage`
- des skills markdown dans [docs/skills/](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/skills:1)
- un catalogue d'actions dans [docs/tool-catalog.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/tool-catalog.md:1)
- une memoire locale type Obsidian dans [vault/](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/vault:1)
- une policy securite dans [docs/security-policy.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/docs/security-policy.md:1)

## Architecture logique

Flux principal:

1. une demande metier arrive
2. l'orchestrateur applique un pre-check securite
3. la demande est routee vers plusieurs agents selon le besoin
4. chaque agent produit une sortie structuree
5. les actions sensibles restent en `draft_only`, `approval_required` ou `blocked`
6. une synthese finale est produite
7. la trace est ecrite en markdown ou JSON

Flux memoire:

1. le coach lit le `vault/`
2. il cite les notes utilisees
3. il met en quarantaine les notes suspectes
4. il retourne une priorisation exploitable

## Ce que le systeme a reellement

- orchestrateur
- workflow multi-agent
- approvals visibles
- traces versionnables
- evals rejouables
- garde-fous securite

## Ce que le systeme n'a pas encore

- CRM reel
- email reel
- API LLM reelle
- persistance externe des approvals
- injection automatique du vault dans l'orchestration multi-agents

## Verdict d'architecture

L'architecture est defendable pour un MVP. Elle reste simple, lisible et auditable. Le point faible n'est pas l'absence de sophistication. Le vrai point faible est que l'orchestration et la memoire restent encore partiellement separees.
