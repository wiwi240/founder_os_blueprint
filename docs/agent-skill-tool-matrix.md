# Agent Skill Tool Matrix

| Agent | Skill principal | Tools / actions | Memoire | Risques | Approvals |
| --- | --- | --- | --- | --- | --- |
| Code / Produit | `product-brief` | lecture brief, synthese MVP, backlog | `vault/10-business/`, `vault/30-offers/` | scope creep, faux cadrage precis | budget, delai, scope, modification projet |
| SEO / Marche | `seo-research` | recherche SEO, audit simplifie, priorisation | `vault/40-seo-market/`, `vault/20-clients/` | vanity metrics, mauvais mots-cles | publication, depense outil, promesse de gain |
| Prospection | `prospecting` | qualification leads, scoring, synthese | `vault/20-clients/` | donnees douteuses, mauvais ICP | import massif, outreach automatique, export externe |
| Mail / Sales | `sales-copy` | brouillons email, relances, gestion objections | `vault/50-sales-mail/`, `vault/20-clients/` | survente, promesse non tenue | envoi reel, remise, engagement commercial |
| Admin / Compta | `admin-sandbox` | brouillon devis, checklist admin, recap | `vault/60-admin/`, `docs/security-policy.md` | erreur contractuelle, confusion brouillon/final | devis final, facture, acompte |
| Coach / Apprentissage | `learning-coach` | retrieval local, plan de semaine, arbitrage | `vault/70-learning/`, `vault/90-agent-runs/` | prompt injection, conseil trop vague, apprentissage hors sujet | ecriture durable, changement de cap |
| Orchestrateur Founder OS | `product-brief`, `sales-copy`, `admin-sandbox` | routage, validation, journalisation, blocage securite | `docs/security-policy.md`, `evidence/runs/` | mauvais routage, oubli de preuve, contournement approval | toute action sensible externe |

## Lecture de la matrice

- un agent = un skill principal par defaut
- une memoire = un dossier de reference prioritaire, pas une base verite absolue
- les approvals existent pour bloquer les sorties a impact externe ou legal
- depuis le day 4, une source locale suspecte doit etre mise en quarantaine plutot que suivie
