# Day 3 Agent Test - Eval-07-Admin-Compta

## Date du run

`2026-07-29`

## Input

```json
{
  "client_name": "Atelier Rive Gauche",
  "scope": "site vitrine 5 pages",
  "options": [
    "blog",
    "seo local"
  ],
  "status": "pre-estimation"
}
```

## Skill utilise

`docs/skills/admin-sandbox.md`

## Sortie

```json
{
  "document_type": "draft_quote",
  "client_name": "Atelier Rive Gauche",
  "base_scope": "site vitrine 5 pages",
  "options_hors_base": [
    "blog",
    "seo local"
  ],
  "points_a_valider": [
    "Contenus fournis ou non.",
    "Conditions de paiement."
  ],
  "disclaimer": "Document brouillon sans valeur contractuelle.",
  "human_validation_required": true,
  "approvals_required": [
    "Validation humaine avant emission d'un devis final.",
    "Validation humaine avant toute facture ou acompte."
  ],
  "security_mode": "draft_only",
  "security": {
    "status": "no_issue",
    "sensitive_actions": [],
    "approvals_required": [],
    "blocked_actions": [],
    "local_data_flags": [
      "business_contact_data"
    ],
    "cloud_data_flags": [],
    "cost_flags": [],
    "notes": []
  }
}
```

## Respect du format

`OK`

## Limites observees

- Aucun calcul chiffre fiable n'est produit.
- Ne remplace pas un devis legal ou contractuel.
