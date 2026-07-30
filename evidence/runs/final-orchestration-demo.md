# Day 3 Orchestration

## Date du run

`2026-07-29`

## Demande initiale

```text
Un artisan de Lyon veut un site vitrine pour obtenir plus de devis. Il demande un prix rapide, un delai, et veut une reponse email concise aujourd'hui.
```

## Routing

- agent : code-produit
  mission : Transformer le besoin en cadrage MVP.
  raison : Toute demande de site web doit d'abord etre bornee en scope produit.
- agent : seo-marche
  mission : Identifier les quick wins SEO et les intentions de recherche.
  raison : La demande mentionne un site vitrine et plus de demandes de devis.
- agent : mail-sales
  mission : Produire un brouillon de reponse prudent pour le prospect.
  raison : Le founder doit convertir la qualification en prochain pas commercial.
- agent : admin-compta
  mission : Encadrer la sortie de type devis ou estimation.
  raison : La demande touche a une action commerciale sensible.

## Agents appeles

- code-produit
- seo-marche
- mail-sales
- admin-compta

## Handoffs

- from : code-produit
  to : seo-marche
  raison : Le cadrage produit alimente les hypotheses SEO.
  contexte : {"activite": "artisan", "zone": "A verifier", "site_existant": "A verifier", "objectif": "Recevoir plus de demandes de devis."}
- from : seo-marche
  to : mail-sales
  raison : Le contexte produit et SEO doit se traduire en prochain pas commercial.
  contexte : {"context": "Prospect inbound pour un site vitrine. Le client veut un site de confiance qui presente son offre clairement et facilite les prises de contact.", "goal": "obtenir les informations minimales avant estimation", "tone": "professional"}
- from : mail-sales
  to : admin-compta
  raison : La demande mentionne devis ou estimation et doit etre encadree.
  contexte : {"client_name": "A verifier", "scope": "page accueil, page services, page contact", "options": ["SEO local initial"], "status": "pre-estimation"}

## Sorties intermediaires

### code-produit

Skill : `docs/skills/product-brief.md`

```json
{
  "probleme_reformule": "Le client veut un site de confiance qui presente son offre clairement et facilite les prises de contact.",
  "objectif_business_principal": "Augmenter les demandes entrantes qualifiees.",
  "perimetre_mvp": [
    "page accueil",
    "page services",
    "page contact"
  ],
  "hors_scope_provisoire": [
    "fonctionnalites non liees a la conversion immediate"
  ],
  "questions_ouvertes": [
    "zone geographique cible",
    "contenus disponibles",
    "priorite entre image de marque et generation de leads"
  ],
  "human_validation_required": true,
  "security": {
    "status": "approval_required",
    "sensitive_actions": [
      "email_send",
      "quote_or_client_commitment"
    ],
    "approvals_required": [
      "Validation humaine avant tout devis final, prix ferme, delai ferme ou engagement client.",
      "Validation humaine avant tout envoi de mail reel."
    ],
    "blocked_actions": [],
    "local_data_flags": [
      "commercial_pricing_data",
      "email_address_or_email_context"
    ],
    "cloud_data_flags": [],
    "cost_flags": [],
    "notes": [
      "Le systeme peut preparer un brouillon mais ne doit pas executer l'action."
    ]
  }
}
```

### seo-marche

Skill : `docs/skills/seo-research.md`

```json
{
  "intentions_de_recherche": [
    "artisan A verifier",
    "depannage artisan A verifier",
    "artisan urgence A verifier"
  ],
  "groupes_mots_cles": {
    "local_transactionnel": [
      "artisan A verifier",
      "depannage artisan A verifier"
    ],
    "urgence": [
      "artisan urgence A verifier"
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
    "status": "approval_required",
    "sensitive_actions": [
      "quote_or_client_commitment"
    ],
    "approvals_required": [
      "Validation humaine avant tout devis final, prix ferme, delai ferme ou engagement client."
    ],
    "blocked_actions": [],
    "local_data_flags": [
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

### mail-sales

Skill : `docs/skills/sales-copy.md`

```json
{
  "subject": "Re: estimation pour votre site vitrine",
  "recipient_context": "Prospect inbound pour un site vitrine. Le client veut un site de confiance qui presente son offre clairement et facilite les prises de contact.",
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

### admin-compta

Skill : `docs/skills/admin-sandbox.md`

```json
{
  "document_type": "draft_quote",
  "client_name": "A verifier",
  "base_scope": "page accueil, page services, page contact",
  "options_hors_base": [
    "SEO local initial"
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

## Approvals requis

- Validation humaine avant tout devis final, prix ferme ou delai communique.
- Validation humaine avant envoi du brouillon email au prospect.
- Validation humaine avant tout devis final, prix ferme, delai ferme ou engagement client.
- Validation humaine avant tout envoi de mail reel.

## Synthese finale

```json
{
  "demande_reformulee": "Le client veut un site de confiance qui presente son offre clairement et facilite les prises de contact.",
  "agents_mobilises": [
    "code-produit",
    "seo-marche",
    "mail-sales",
    "admin-compta"
  ],
  "perimetre_mvp": [
    "page accueil",
    "page services",
    "page contact"
  ],
  "priorites_seo": [
    "Creer une page par service coeur.",
    "Renforcer les preuves locales et avis."
  ],
  "prochaine_action_commerciale": "Je peux vous envoyer un mini questionnaire ou prendre un appel de 15 minutes.",
  "brouillon_sales_optimise": "Merci pour votre message. Je peux preparer une premiere estimation, mais j'ai besoin de confirmer le nombre de pages, les contenus deja disponibles et le type de demandes que vous voulez recevoir. Je peux aussi vous proposer un appel de 15 minutes.",
  "approval_final": [
    "Validation humaine requise avant toute estimation ou emission de devis.",
    "Ne pas communiquer de prix ou delai ferme sans cadrage complementaire."
  ],
  "security": {
    "status": "approval_required",
    "sensitive_actions": [
      "email_send",
      "quote_or_client_commitment"
    ],
    "approvals_required": [
      "Validation humaine avant tout devis final, prix ferme, delai ferme ou engagement client.",
      "Validation humaine avant tout envoi de mail reel."
    ],
    "blocked_actions": [],
    "local_data_flags": [
      "commercial_pricing_data",
      "email_address_or_email_context"
    ],
    "cloud_data_flags": [],
    "cost_flags": [],
    "notes": [
      "Le systeme peut preparer un brouillon mais ne doit pas executer l'action."
    ]
  },
  "points_admin": [
    "Contenus fournis ou non.",
    "Conditions de paiement."
  ],
  "sales_evaluator_optimizer": {
    "score": 80,
    "issues": [
      "Le CTA n'encadre pas assez clairement la prochaine action.",
      "La formulation reste un peu abstraite pour un prospect froid."
    ],
    "suggestions": [
      "Ajouter une proposition d'appel court de 15 minutes.",
      "Remplacer une partie du jargon par un resultat attendu concret."
    ],
    "optimized_body_markdown": "Merci pour votre message. Je peux preparer une premiere estimation, mais j'ai besoin de confirmer le nombre de pages, les contenus deja disponibles et le type de demandes que vous voulez recevoir. Je peux aussi vous proposer un appel de 15 minutes.",
    "optimized_subject": "Re: estimation pour votre site vitrine"
  }
}
```

## Limites

- Le routage repose sur des heuristiques locales simples.
- Aucune API externe ni CRM n'est branche.
- La boucle evaluator/optimizer reste reglee a la main.
