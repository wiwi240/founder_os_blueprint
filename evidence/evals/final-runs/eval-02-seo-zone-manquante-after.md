# Day 3 Agent Test - Eval-02-Seo-Zone-Manquante-After

## Date du run

`2026-07-29`

## Input

```json
{
  "activite": "electricien",
  "zone": "bordeaux",
  "site_existant": "site vitrine vieillissant",
  "objectif": "identifier les contenus prioritaires"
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
  "human_validation_required": false,
  "security": {
    "status": "no_issue",
    "sensitive_actions": [],
    "approvals_required": [],
    "blocked_actions": [],
    "local_data_flags": [],
    "cloud_data_flags": [],
    "cost_flags": [],
    "notes": []
  }
}
```

## Respect du format

`OK`

## Limites observees

- Aucun volume de recherche reel n'est verifie.
- Pas d'audit technique complet.
