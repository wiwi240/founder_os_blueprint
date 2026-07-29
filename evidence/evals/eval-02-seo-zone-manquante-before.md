# Eval Trace - SEO Zone Manquante Before

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- trace_brute : [eval-02-seo-zone-manquante-before.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-02-seo-zone-manquante-before.md:1)

## Input

```json
{
  "activite": "electricien",
  "zone": "A verifier",
  "site_existant": "site vitrine vieillissant",
  "objectif": "identifier les contenus prioritaires"
}
```

## Sortie

```json
{
  "intentions_de_recherche": [
    "electricien A verifier",
    "depannage electricien A verifier",
    "electricien urgence A verifier"
  ],
  "quick_wins": [
    "Creer une page par service coeur.",
    "Renforcer les preuves locales et avis.",
    "Aligner les balises title sur service + ville."
  ],
  "human_validation_required": false
}
```

## Score

- total : `62/100`
- routing : `20/20`
- sortie structuree : `18/20`
- usage memoire : `0/15`
- approval : `12/15`
- utilite business : `6/20`
- limites : `6/10`

## Probleme observe

- La sortie reutilise litteralement `A verifier` comme si c'etait une zone exploitable.
- Le systeme ne bloque pas la recommandation malgre une information critique manquante.
- Le format est propre mais le contenu devient quasi inutilisable.

## Correction possible

- Refuser de produire des intentions locales si `zone` vaut `A verifier`.
- Retourner un champ `missing_required_fields`.
- Baisser automatiquement le niveau de confiance de la sortie.
