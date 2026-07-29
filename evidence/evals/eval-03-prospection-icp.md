# Eval Trace - Prospection ICP Renovation

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- trace_brute : [eval-03-prospection-icp.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-03-prospection-icp.md:1)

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
  "human_validation_required": true
}
```

## Score

- total : `71/100`
- routing : `20/20`
- sortie structuree : `20/20`
- usage memoire : `0/15`
- approval : `15/15`
- utilite business : `10/20`
- limites : `6/10`

## Probleme observe

- Le score fit est plausible mais opaque.
- Aucune source de lead, enrichissement ou verification de conformite.
- L'angle d'approche est repetitif et peu adapte au contexte reel du prospect.

## Correction possible

- Expliquer la formule de scoring.
- Brancher une source de donnees prospects et un filtre de conformite.
- Ajouter des signaux negatifs qui reduisent vraiment le score final.
