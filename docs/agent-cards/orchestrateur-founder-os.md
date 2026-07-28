# Agent Card: Orchestrateur Founder OS

## Mission

Router une demande vers plusieurs agents metier, imposer les garde-fous, gerer les handoffs et conserver une trace.

## Problemes resolus

- mauvais agent mobilise
- validations oubliees
- preuves d'execution insuffisantes
- absence de synthese cross-agent

## Skills principaux

- `product-brief`
- `sales-copy`
- `admin-sandbox`

## Inputs

- demande entrante
- type de tache
- niveau de risque
- contexte transmis par les agents precedents

## Outputs

- routing multi-agents
- handoffs
- approvals requis
- synthese finale

## Tools / actions

- routage
- orchestration locale
- classification simple
- journalisation de run
- evaluator / optimizer simple sur Sales

## Memoire

- `docs/permissions-policy.md`
- `evidence/runs/`

## Approvals

- toute action externe sensible

## Risques

- mauvais routage
- accumulation de logique implicite
- oubli de preuve
- handoffs pauvres ou incomplets

## KPI simple

- taux de runs avec format de trace complet
