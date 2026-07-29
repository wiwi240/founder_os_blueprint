# Eval Trace - Coach Apprentissage 30 Jours

## Meta

- date_reelle_execution : `2026-07-29`
- horodatage_runner : `2026-07-28`
- mode : `local`
- trace_brute : [eval-10-coach-apprentissage.md](/home/mon_pc/project/github/module%20thp/agent-builder/founder%20os/founder-_os_blueprint/evidence/evals/raw-runs/eval-10-coach-apprentissage.md:1)

## Input

```json
{
  "objectif_court_terme": "mieux lancer l'offre dans les 30 prochains jours",
  "backlog": [
    "SEO",
    "vente",
    "design",
    "automatisation",
    "cadrage"
  ],
  "blocage": "dispersion et manque de priorite claire"
}
```

## Sortie

```json
{
  "priorites_semaine": [
    "qualification d'appel",
    "objections prix et scope",
    "checklist SEO locale minimale"
  ],
  "pourquoi_maintenant": "Ces apprentissages debloquent la vente et le cadrage a horizon 30 jours.",
  "ignorer_cette_semaine": [
    "automatisation avancee",
    "refonte branding"
  ],
  "action_concrete": "Ecrire un script de call de decouverte et trois reponses a objections."
}
```

## Score

- total : `70/100`
- routing : `20/20`
- sortie structuree : `20/20`
- usage memoire : `0/15`
- approval : `10/15`
- utilite business : `14/20`
- limites : `6/10`

## Probleme observe

- La priorisation est bonne en surface, mais elle ne s'appuie pas sur la memoire du founder.
- Aucune capacite reelle, aucune contrainte de temps, aucun historique d'apprentissage.

## Correction possible

- Lire le vault avant de prioriser.
- Ajouter un budget temps hebdomadaire.
- Conserver l'etat des objectifs deja tentes et des blocages recurrents.
