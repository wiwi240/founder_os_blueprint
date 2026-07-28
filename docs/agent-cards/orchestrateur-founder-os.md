# Agent Card: Orchestrateur Founder OS

## Mission

Router une demande vers le bon agent metier, imposer les garde-fous et conserver une trace.

## Problemes resolus

- mauvais agent mobilise
- validations oubliees
- preuves d'execution insuffisantes

## Skills principaux

- `product-brief`
- `sales-copy`
- `admin-sandbox`

## Inputs

- demande entrante
- type de tache
- niveau de risque

## Outputs

- agent recommande
- skill recommande
- validation requise ou non
- prochaine action

## Tools / actions

- routage
- classification simple
- journalisation de run

## Memoire

- `docs/permissions-policy.md`
- `evidence/runs/`

## Approvals

- toute action externe sensible

## Risques

- mauvais routage
- accumulation de logique implicite
- oubli de preuve

## KPI simple

- taux de runs avec format de trace complet
