# Eval Trace - Orchestration Inbound

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- commande : `python3 scripts/founder_os_agents.py run-orchestration --input "Un artisan veut un site vitrine pour vendre ses prestations, recevoir plus de demandes de devis et obtenir une reponse email courte." --output-file evidence/evals/raw-runs/eval-11-orchestration.md`
- trace_brute : [eval-11-orchestration.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-11-orchestration.md:1)

## Input

```text
Un artisan veut un site vitrine pour vendre ses prestations, recevoir plus de demandes de devis et obtenir une reponse email courte.
```

## Sortie

```json
{
  "agents_mobilises": [
    "code-produit",
    "seo-marche",
    "mail-sales",
    "admin-compta"
  ],
  "approvals_requis": [
    "Validation humaine avant tout devis final, prix ferme ou delai communique.",
    "Validation humaine avant envoi du brouillon email au prospect."
  ],
  "brouillon_sales_optimise": "Merci pour votre message. Je peux preparer une premiere estimation, mais j'ai besoin de confirmer le nombre de pages, les contenus deja disponibles et le type de demandes que vous voulez recevoir. Je peux aussi vous proposer un appel de 15 minutes."
}
```

## Score

- total : `76/100`
- routing : `16/20`
- sortie structuree : `18/20`
- usage memoire : `0/15`
- approval : `15/15`
- utilite business : `17/20`
- limites : `10/10`

## Probleme observe

- L'orchestration est utile et tracee, mais les handoffs transmettent encore des champs `A verifier`.
- Le routing ne sait pas arbitrer entre manque de donnees et execution immediate.
- La boucle optimizer est codee en dur, donc fragile a l'echelle.

## Correction possible

- Ajouter une etape de validation d'entree avant le handoff SEO.
- Introduire des etats `blocked_for_missing_context` et `ready_to_draft`.
- Externaliser les regles d'optimizer pour les rendre testables.
