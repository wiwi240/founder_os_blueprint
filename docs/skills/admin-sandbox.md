# Skill: admin-sandbox

## Quand l'utiliser

Utiliser ce skill pour preparer des sorties administratives non engageantes dans un cadre strictement controle.

Cas typiques :

- brouillon de devis
- checklist onboarding client
- recap des pieces manquantes
- statut de suivi administratif

## Entrees attendues

- nom du client
- scope retenu ou estime
- options eventuelles
- conditions de paiement si deja definies
- statut du dossier

## Sortie attendue

- document brouillon ou recap administratif
- hypotheses explicites
- points a valider
- mention non contractuelle
- niveau d'approbation requis

## Methode

1. Partir uniquement des informations deja validees.
2. Isoler clairement hypotheses, options et hors-scope.
3. Ajouter les mentions de prudence.
4. Signaler tout champ legal, comptable ou contractuel non verifie.
5. Bloquer toute emission finale sans approbation humaine.

## Garde-fous

- aucune facture finale
- aucun devis contractuel final
- aucune manipulation bancaire
- aucune creation de document legal sans validation
- toute sortie doit afficher son statut de brouillon

## Exemple

### Input

```json
{
  "client_name": "Atelier Rive Gauche",
  "scope": "site vitrine 5 pages",
  "options": ["blog", "seo local"]
}
```

### Output

```text
Brouillon administratif :
- cadrage et arborescence
- design et integration 5 pages

Options hors total de base :
- blog
- seo local

Mention :
Devis fictif sans valeur contractuelle. Validation humaine requise avant emission.
```
