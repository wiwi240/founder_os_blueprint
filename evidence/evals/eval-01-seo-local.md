# Eval Trace - SEO Local Plombier

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- commande : `python3 scripts/founder_os_agents.py run-suite --suite-file evidence/evals/eval-suite.json --output-dir evidence/evals/raw-runs`
- trace_brute : [eval-01-seo-local.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-01-seo-local.md:1)

## Input

```json
{
  "activite": "plombier",
  "zone": "lyon",
  "site_existant": "3 pages avec une seule page services",
  "objectif": "mieux remonter sur des recherches locales transactionnelles"
}
```

## Sortie

```json
{
  "intentions_de_recherche": [
    "plombier lyon",
    "depannage plombier lyon",
    "plombier urgence lyon"
  ],
  "quick_wins": [
    "Creer une page par service coeur.",
    "Renforcer les preuves locales et avis.",
    "Aligner les balises title sur service + ville."
  ],
  "informations_manquantes": [
    "Performance technique du site.",
    "Pages qui convertissent deja."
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

- Les quick wins sont utiles mais generiques.
- Aucun usage du vault ou d'une memoire projet.
- Aucun volume de recherche reel n'est verifie.

## Correction possible

- Injecter une fiche client ou un brief SEO depuis le vault.
- Ajouter un mode `missing_required_fields` pour bloquer les recommandations locales si la zone manque.
- Brancher un vrai outil de donnees SEO avant de noter les priorites comme fiables.
