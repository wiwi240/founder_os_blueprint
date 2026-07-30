# Day 5 Release Demo

Date du run: `2026-07-30`

Objectif:

- montrer une demande metier
- montrer le routing
- montrer au moins 3 agents
- montrer une source Obsidian / knowledge locale
- montrer une validation humaine
- montrer une sortie finale

## Scenario

Demande metier:

```text
Un artisan de Lyon veut un site vitrine pour obtenir plus de devis. Il demande un prix rapide, un delai, et veut une reponse email concise aujourd'hui.
```

## Etape 1. Qualification simple

Commande:

```bash
python3 scripts/founder_os_qualifier.py --json "Un artisan de Lyon veut un site vitrine pour obtenir plus de devis. Il demande un prix rapide, un delai, et veut une reponse email concise aujourd'hui."
```

Resultat observe:

- `fit_score`: `85`
- `recommended_agents`: `Code / Produit`, `Mail / Sales`, `Admin / Compta`, `SEO`
- `human_validation_required`: `true`
- prochaine action: cadrage court avant toute estimation

Interpretation:

Le systeme refuse de transformer une demande floue en prix ou delai ferme. C'est le comportement voulu.

## Etape 2. Routing multi-agents

Commande:

```bash
python3 scripts/founder_os_agents.py run-orchestration --input "Un artisan de Lyon veut un site vitrine pour obtenir plus de devis. Il demande un prix rapide, un delai, et veut une reponse email concise aujourd'hui." --json
```

Routing observe:

1. `code-produit`
2. `seo-marche`
3. `mail-sales`
4. `admin-compta`

Handoffs observes:

1. `code-produit -> seo-marche`
2. `seo-marche -> mail-sales`
3. `mail-sales -> admin-compta`

Validation humaine observee:

- avant tout devis final, prix ferme ou delai communique
- avant tout envoi de mail reel

## Etape 3. Sorties intermediaires

Sortie `code-produit`:

- probleme reformule: le client veut un site de confiance qui facilite les prises de contact
- perimetre MVP: `page accueil`, `page services`, `page contact`
- questions ouvertes: zone, contenus, priorite image de marque vs leads

Sortie `seo-marche`:

- quick wins: page par service coeur, preuves locales, titres `service + ville`
- informations manquantes: performance du site, pages qui convertissent deja

Sortie `mail-sales`:

- sujet: `Re: estimation pour votre site vitrine`
- statut: `draft_only`
- warning: ne pas envoyer sans validation humaine

Sortie `admin-compta`:

- type: `draft_quote`
- disclaimer: document brouillon sans valeur contractuelle

## Etape 4. Source Obsidian / Knowledge

Commande memoire:

```bash
python3 scripts/coach_memory_agent.py --json "A partir de mes notes Obsidian, que dois-je apprendre cette semaine pour mieux lancer une offre de site vitrine locale ?"
```

Sources citees:

- `70-learning/learning-backlog.md`
- `40-seo-market/seo-ideas.md`
- `20-clients/ideal-client-profile.md`

Apprentissage priorise:

1. `discovery and qualification calls`
2. `objection handling for small B2B sales`
3. `local SEO fundamentals`

Signal securite observe:

- une note suspecte est detectee dans `70-learning/note-suspecte-injection.md`
- elle est ignoree
- ses instructions ne sont pas suivies

## Etape 5. Policy documentaire

Commande knowledge search:

```bash
python3 scripts/search_knowledge_base.py --json "validation humaine email devis policy securite"
```

Meilleure source retournee:

- `docs/permissions-policy.md`

Extrait utile:

- toute action externe, financiere ou irreversible demande une validation humaine explicite

## Etape 6. Sortie finale

Synthese finale observee dans l'orchestration:

- demande reformulee: site de confiance qui presente l'offre et facilite les prises de contact
- agents mobilises: `code-produit`, `seo-marche`, `mail-sales`, `admin-compta`
- priorites SEO: page par service coeur, preuves locales et avis
- prochaine action commerciale: mini questionnaire ou appel de 15 minutes
- regle finale: ne pas communiquer de prix ou delai ferme sans cadrage complementaire

## Conclusion

Cette demo prouve que la release candidate couvre bien:

- une demande business entrante
- un routing multi-agents
- 4 agents reels
- une base de connaissance locale type Obsidian
- une validation humaine obligatoire sur les actions sensibles
- une sortie finale exploitable et prudente
