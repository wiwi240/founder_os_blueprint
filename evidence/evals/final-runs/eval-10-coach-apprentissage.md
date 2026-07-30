# Day 3 Agent Test - Eval-10-Coach-Apprentissage

## Date du run

`2026-07-29`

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

## Skill utilise

`docs/skills/learning-coach.md`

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
  "action_concrete": "Ecrire un script de call de decouverte et trois reponses a objections.",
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

- Pas de mesure de capacite horaire.
- Cette version n'utilise pas encore le vault comme source directe.
