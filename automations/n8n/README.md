# n8n Bonus

## Objectif

Ce dossier contient un bonus day 2 : un workflow `n8n` versionne pour transformer l'action `draft_email_reply` en flux no-code importable.

## Workflow fourni

- `draft-email-reply-workflow.json`
- `founder-os-agent-router.json`

## Ce que fait le workflow email

1. recoit un payload d'entree depuis un formulaire ou un webhook ;
2. normalise les champs minimums du lead ;
3. construit un brouillon d'email commercial prudent ;
4. classe le risque commercial minimal ;
5. produit un brouillon ;
6. passe par un `Human Approval Gateway` visible ;
7. bloque l'envoi tant que `human_approved_send=false`.

## Workflow routeur securise

`founder-os-agent-router.json` ajoute un second bonus :

1. recoit une demande texte ;
2. applique un pre-check securite avant tout routage ;
3. bloque les demandes sur secrets, export externe client ou contournement explicite ;
4. retourne l'agent recommande, le skill cible, les flags de donnees et le besoin de validation humaine ;
5. passe par un `Human Approval Gateway` si la demande est sensible mais non bloquante.

## Limites

- aucun envoi d'email reel ;
- aucune API payante ;
- workflow non execute dans ce repo faute d'instance `n8n` locale ;
- sortie deterministe basee sur templates, pas sur generation LLM.
- routage simple, pas d'orchestration multi-etapes persistante ;
- les approvals `n8n` sont visibles et bloquants, mais pas relies a un vrai annuaire d'approbateurs.

## Import

Dans `n8n` :

1. ouvrir `Workflows`
2. choisir `Import from file`
3. selectionner `automations/n8n/draft-email-reply-workflow.json` ou `automations/n8n/founder-os-agent-router.json`

## Permissions et approvals

- mode brouillon uniquement
- validation humaine obligatoire avant tout envoi externe
- blocage explicite sur secrets et export externe de donnees client
- signalement des appels API payants et des donnees sensibles envoyees au cloud
