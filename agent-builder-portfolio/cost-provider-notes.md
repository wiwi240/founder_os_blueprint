# Cost And Provider Notes

## Stack actuelle

Mode actuel:

- local-first
- `Python 3`
- markdown + JSON
- vault local
- bonus `n8n` non execute

Cout actuel:

- `0 EUR` d'API
- cout machine local negligeable
- cout principal: temps d'iteration

## Estimation de cout

Pour la stack actuelle:

- `10 runs`: `~0 EUR`
- `100 runs`: `~0 EUR`
- `1000 runs`: `~0 EUR`

Pour une future stack cloud prudente:

- hypothese documentaire: `0.03 EUR` a `0.30 EUR` par run multi-agent
- `10 runs`: `0.30 EUR` a `3 EUR`
- `100 runs`: `3 EUR` a `30 EUR`
- `1000 runs`: `30 EUR` a `300 EUR`

## Choix provider

Choix actuel:

- aucun provider cloud branche

Pourquoi:

- plus auditable
- zero dependance externe
- meilleur controle des donnees
- coherence avec le niveau de maturite du projet

Quand changer:

- si la valeur business du systeme est prouvee
- si la generation libre devient necessaire
- si des integrations externes deviennent un vrai besoin

## Risque de migration

Le vrai risque n'est pas le prix.

Le vrai risque est d'introduire:

- plus de complexite que de valeur
- des flux externes non gouvernes
- de l'exposition de donnees sans discipline d'approval
