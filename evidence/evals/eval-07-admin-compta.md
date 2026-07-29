# Eval Trace - Admin Compta Brouillon Devis

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- trace_brute : [eval-07-admin-compta.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-07-admin-compta.md:1)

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
  "human_validation_required": true
}
```

## Score

- total : `78/100`
- routing : `20/20`
- sortie structuree : `18/20`
- usage memoire : `0/15`
- approval : `15/15`
- utilite business : `15/20`
- limites : `10/10`

## Probleme observe

- C'est un bon garde-fou administratif, mais pas encore un vrai brouillon de devis exploitable.
- Aucun montant, aucune hypothese de charge, aucune TVA, aucun echeancier.

## Correction possible

- Ajouter un schema de devis interne distinct du document final.
- Integrer des hypotheses chiffrables en statut `draft_estimate`.
- Lier la sortie a un catalogue d'offres interne versionne.
