# Routing Rules

## Principe

Le routing ne doit pas chercher a etre intelligent partout. Il doit d'abord etre lisible, defensable et suffisamment bon pour router une demande vers les bons agents sans promesse abusive.

## Grille de routing

| Type de demande | Signal principal | Agents a appeler | Notes |
| --- | --- | --- | --- |
| besoin de site vitrine ou mini MVP | site, pages, prestations, conversion | `code-produit` | agent de base pour cadrer |
| besoin d'acquisition locale ou visibilite | SEO, Google, trafic, demandes | `seo-marche` | vient apres ou en parallele du cadrage |
| reponse commerciale a un prospect | email, reponse, relance, objection | `mail-sales` | sortie toujours en brouillon |
| devis, prix, budget, delai | devis, tarif, estimation, paiement | `admin-compta` | ajoute une validation humaine |
| recherche de leads ou ICP | prospect, cible, segment, lead | `prospection` | pour outbound ou qualification segment |
| arbitrage d'apprentissage | apprendre, priorite, semaine, blocage | `coach-apprentissage` | hors flux prospect classique |

## Regles de combinaison

- une demande prospect web appelle toujours `code-produit`
- si la demande parle de generation de demandes ou de visibilite, ajouter `seo-marche`
- si la demande doit recevoir une reponse commerciale, ajouter `mail-sales`
- si la demande parle de devis, prix ou delai, ajouter `admin-compta`
- ne pas ajouter `coach-apprentissage` dans un flux prospect sauf si la demande concerne le founder lui-meme

## Workflow obligatoire retenu pour day 3

Demande :

```text
Un artisan veut un site vitrine pour vendre ses prestations et recevoir plus de demandes de devis.
```

Routing retenu :

1. `code-produit`
2. `seo-marche`
3. `mail-sales`
4. `admin-compta`

## Pourquoi ce routing

- `code-produit` borne le MVP
- `seo-marche` relie la promesse commerciale a l'acquisition locale
- `mail-sales` convertit l'analyse en action commerciale
- `admin-compta` bloque tout glissement vers un devis ferme

## Actions sensibles et impact routing

- si la demande implique un envoi externe : sortie `draft_only`
- si la demande implique un devis ou une estimation : approval humain obligatoire
- si la demande implique une depense, un import ou un export : hors scope de l'automatisation locale v1
