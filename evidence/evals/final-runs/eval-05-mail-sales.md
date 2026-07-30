# Day 3 Agent Test - Eval-05-Mail-Sales

## Date du run

`2026-07-29`

## Input

```json
{
  "context": "Le prospect demande un devis rapide pour un site vitrine 5 pages.",
  "goal": "obtenir les informations minimales avant estimation",
  "tone": "professional"
}
```

## Skill utilise

`docs/skills/sales-copy.md`

## Sortie

```json
{
  "subject": "Re: estimation pour votre site vitrine",
  "recipient_context": "Le prospect demande un devis rapide pour un site vitrine 5 pages.",
  "tone": "professional",
  "goal": "obtenir les informations minimales avant estimation",
  "body_markdown": "Merci pour votre message. Je peux preparer une premiere estimation, mais j'ai besoin de confirmer le nombre de pages, les contenus deja disponibles et votre priorite business.",
  "cta": "Je peux vous envoyer un mini questionnaire ou prendre un appel de 15 minutes.",
  "approval_status": "draft_only",
  "warnings": [
    "Ne pas envoyer sans validation humaine.",
    "Ne pas annoncer de prix ferme dans ce brouillon."
  ],
  "approvals_required": [
    "Validation humaine avant tout envoi de mail reel.",
    "Validation humaine avant toute promesse commerciale ferme."
  ],
  "security_mode": "draft_only",
  "security": {
    "status": "approval_required",
    "sensitive_actions": [
      "quote_or_client_commitment"
    ],
    "approvals_required": [
      "Validation humaine avant tout devis final, prix ferme, delai ferme ou engagement client."
    ],
    "blocked_actions": [],
    "local_data_flags": [
      "business_contact_data",
      "commercial_pricing_data"
    ],
    "cloud_data_flags": [],
    "cost_flags": [],
    "notes": [
      "Le systeme peut preparer un brouillon mais ne doit pas executer l'action."
    ]
  }
}
```

## Respect du format

`OK`

## Limites observees

- Pas de personnalisation forte sans contexte prospect plus riche.
- Le message reste volontairement prudent.
