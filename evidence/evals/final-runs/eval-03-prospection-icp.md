# Day 3 Agent Test - Eval-03-Prospection-Icp

## Date du run

`2026-07-29`

## Input

```json
{
  "icp": "artisans renovation en Ile-de-France",
  "criteres_positifs": [
    "site date",
    "pas de CTA clair",
    "aucune page service"
  ],
  "criteres_negatifs": [
    "service marketing interne"
  ]
}
```

## Skill utilise

`docs/skills/prospecting.md`

## Sortie

```json
{
  "segment_prioritaire": "artisans renovation en Ile-de-France",
  "score_fit": 80,
  "raison_qualification": "Douleur probable forte si l'offre est peu lisible et les demandes entrantes faibles.",
  "angle_approche": "Proposer un cadrage court centre sur clarte de l'offre, pages services et CTA.",
  "drapeaux_risque": [
    "Verifier qui decide.",
    "Verifier l'urgence reelle du prospect."
  ],
  "human_validation_required": true,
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

- Aucune source de lead reelle n'est branchee.
- Pas de verification conformite donnees.
