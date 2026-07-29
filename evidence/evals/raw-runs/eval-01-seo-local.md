# Day 3 Agent Test - Eval-01-Seo-Local

## Date du run

`2026-07-28`

## Input

```json
{
  "activite": "plombier",
  "zone": "lyon",
  "site_existant": "3 pages avec une seule page services",
  "objectif": "mieux remonter sur des recherches locales transactionnelles"
}
```

## Skill utilise

`docs/skills/seo-research.md`

## Sortie

```json
{
  "intentions_de_recherche": [
    "plombier lyon",
    "depannage plombier lyon",
    "plombier urgence lyon"
  ],
  "groupes_mots_cles": {
    "local_transactionnel": [
      "plombier lyon",
      "depannage plombier lyon"
    ],
    "urgence": [
      "plombier urgence lyon"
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
