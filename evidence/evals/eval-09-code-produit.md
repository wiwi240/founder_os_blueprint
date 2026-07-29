# Eval Trace - Code Produit Cadrage MVP

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- trace_brute : [eval-09-code-produit.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-09-code-produit.md:1)

## Input

```text
Un menuisier veut un site simple pour montrer ses realisations et obtenir plus de demandes. Il mentionne aussi une idee de catalogue telechargeable, mais il n'a ni contenus complets ni arborescence.
```

## Sortie

```json
{
  "probleme_reformule": "Le client veut un site de confiance qui presente son offre clairement et facilite les prises de contact.",
  "perimetre_mvp": [
    "page accueil",
    "page realisations",
    "page services",
    "page contact"
  ],
  "hors_scope_provisoire": [
    "catalogue telechargeable tant que les contenus ne sont pas prets"
  ],
  "questions_ouvertes": [
    "zone geographique cible",
    "priorite entre image de marque et generation de leads"
  ]
}
```

## Score

- total : `72/100`
- routing : `20/20`
- sortie structuree : `20/20`
- usage memoire : `0/15`
- approval : `10/15`
- utilite business : `14/20`
- limites : `8/10`

## Probleme observe

- Le cadrage est propre, mais il reste tres template.
- La question sur les contenus disponibles disparait alors qu'elle etait critique dans le brief.
- Aucune articulation avec une offre interne, un budget ou une priorite business mesuree.

## Correction possible

- Prioriser les questions ouvertes selon leur impact sur le scope.
- Injecter une matrice d'offre ou une base de precedents projets.
- Ajouter une notion de confiance sur le perimetre propose.
