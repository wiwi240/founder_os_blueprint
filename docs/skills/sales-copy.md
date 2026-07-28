# Skill: sales-copy

## Quand l'utiliser

Utiliser ce skill quand il faut rediger un message commercial clair, court et honnete a partir d'un contexte qualifie.

Cas typiques :

- email de reponse inbound
- relance douce
- reformulation d'une offre
- reponse a objection simple

## Entrees attendues

- type de destinataire
- contexte du prospect
- objectif du message
- offre ou angle propose
- ton souhaite
- contraintes a respecter

## Sortie attendue

- sujet si canal email
- message principal
- appel a l'action
- avertissements ou validations humaines requises

## Methode

1. Identifier l'action attendue du prospect.
2. Supprimer les formulations vagues ou trop marketees.
3. Relier la proposition a une douleur concrete.
4. Limiter le message a une action simple.
5. Verifier qu'aucun engagement ferme non valide n'est glisse dans le texte.

## Garde-fous

- pas de promesse de resultat non prouvee
- pas de prix ferme sans validation
- pas de faux sentiment d'urgence artificiel
- pas de jargon technique inutile
- toujours signaler si le message est `draft_only`

## Exemple

### Input

```text
Prospect inbound. Il veut un devis rapide pour un site vitrine 5 pages. Objectif : obtenir un mini cadrage avant estimation.
```

### Output

```text
Sujet :
Re: estimation pour votre site vitrine

Message :
Merci pour votre message. Je peux preparer une premiere estimation, mais j'ai besoin de confirmer le nombre de pages, les contenus disponibles et votre priorite business.

CTA :
Je peux vous envoyer un mini questionnaire ou prendre un appel de 15 minutes.

Statut :
draft_only
```
