# Day 3 Agent Test - Day-3-Agent-Seo-Marche

## Date du run

`2026-07-28`

## Input

```json
{
  "activite": "electricien",
  "zone": "bordeaux",
  "site_existant": "4 pages sans page service detaillee",
  "objectif": "mieux remonter sur des recherches locales transactionnelles"
}
```

## Skill utilise

`docs/skills/seo-research.md`

## Sortie

```json
{
  "intentions_de_recherche": [
    "electricien bordeaux",
    "depannage electricien bordeaux",
    "electricien urgence bordeaux"
  ],
  "groupes_mots_cles": {
    "local_transactionnel": [
      "electricien bordeaux",
      "depannage electricien bordeaux"
    ],
    "urgence": [
      "electricien urgence bordeaux"
    ]
  },
  "quick_wins": [
    "Creer une page par service coeur.",
    "Renforcer les preuves locales et avis.",
    "Aligner les balises title sur service + ville."
  ],
  "informations_manquantes": [
    "Performance technique du site.",
    "Pages qui convertissent deja."
  ],
  "human_validation_required": false
}
```

## Respect du format

`OK`

## Limites observees

- Aucun volume de recherche reel n'est verifie.
- Pas d'audit technique complet.
