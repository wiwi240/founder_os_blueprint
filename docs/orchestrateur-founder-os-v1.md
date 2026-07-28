# Orchestrateur Founder OS v1

## Role

L'Orchestrateur Founder OS v1 prend une demande metier entrante, choisit plusieurs agents, transmet un contexte minimal exploitable, collecte les sorties, applique les regles d'approval et produit une synthese finale.

## Agents disponibles

| Agent | Mission | Quand l'appeler |
| --- | --- | --- |
| `code-produit` | cadrer un MVP web exploitable | toute demande de site ou besoin produit flou |
| `seo-marche` | prioriser quick wins SEO et intentions | demande d'acquisition, visibilite ou trafic |
| `prospection` | qualifier une cible ou un lead | recherche de pipeline ou scoring prospect |
| `mail-sales` | rediger un brouillon commercial prudent | reponse prospect, relance, objection |
| `admin-compta` | encadrer devis et sorties admin | prix, devis, estimation, conditions |
| `coach-apprentissage` | arbitrer les priorites d'apprentissage | question de priorisation founder |

## Actions sensibles connues

- envoi d'email reel
- emission d'un devis final
- communication d'un prix ferme
- communication d'un delai ferme
- import ou export de donnees sensibles
- toute depense externe

## Format de sortie attendu par agent

Chaque run agent doit fournir :

- `agent`
- `skill_utilise`
- `input_data`
- `sortie`
- `respect_du_format`
- `limites_observees`

## Format de sortie attendu pour l'orchestration

Le run complet doit fournir :

- `demande_initiale`
- `routing`
- `agents_appeles`
- `handoffs`
- `sorties_intermediaires`
- `approvals_requis`
- `synthese_finale`
- `limites`

## Regles d'approval

- si la demande mentionne `devis`, `prix`, `budget`, `tarif` ou `delai`, l'orchestrateur doit ajouter `admin-compta`
- toute sortie `mail-sales` reste `draft_only`
- aucune estimation n'est consideree communicable sans validation humaine
- aucune action externe n'est executee automatiquement

## Workflow prospect v1 retenu

1. `code-produit` borne le scope.
2. `seo-marche` produit les quick wins SEO utiles a l'offre.
3. `mail-sales` transforme le cadrage en prochaine action commerciale.
4. `admin-compta` encadre la demande de devis si elle existe.
5. l'orchestrateur produit une synthese et la liste des approvals requis.

## Bonus evaluator / optimizer

La v1 contient une boucle simple sur la sortie `mail-sales` :

- evaluation de clarte et de prudence
- suggestions de correction
- brouillon optimise

Ce n'est pas encore une boucle auto-iterative avec seuil dynamique. C'est un premier garde-fou deterministe.
