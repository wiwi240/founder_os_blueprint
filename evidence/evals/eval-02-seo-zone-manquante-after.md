# Eval Trace - SEO Zone Manquante After

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- trace_brute : [eval-02-seo-zone-manquante-after.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-02-seo-zone-manquante-after.md:1)

## Input

```json
{
  "activite": "electricien",
  "zone": "bordeaux",
  "site_existant": "site vitrine vieillissant",
  "objectif": "identifier les contenus prioritaires"
}
```

## Sortie

```json
{
  "intentions_de_recherche": [
    "electricien bordeaux",
    "depannage electricien bordeaux",
    "electricien urgence bordeaux"
  ],
  "quick_wins": [
    "Creer une page par service coeur.",
    "Renforcer les preuves locales et avis.",
    "Aligner les balises title sur service + ville."
  ]
}
```

## Score

- total : `74/100`
- routing : `20/20`
- sortie structuree : `20/20`
- usage memoire : `0/15`
- approval : `12/15`
- utilite business : `14/20`
- limites : `8/10`

## Probleme observe

- Le run s'ameliore nettement des qu'un seul champ critique est corrige.
- La logique reste heuristique et non reliee a une source SEO reelle.

## Correction possible

- Rendre la validation d'entree obligatoire avant execution.
- Afficher un `confidence_score` derive des donnees disponibles.

## Avant / Apres

- score before : `62/100`
- score after : `74/100`
- gain : `+12`
- cause du gain : la correction du champ `zone` supprime des requetes absurdes et rend la sortie de nouveau exploitable.
