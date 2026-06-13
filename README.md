# README

Ce script Python lit un prix et un pourcentage de réduction depuis l'utilisateur, puis calcule le prix final après application de la remise.

## Description

Le script demande deux valeurs :
- le prix initial (`price`)
- le pourcentage de réduction (`discount`)

Il vérifie ensuite que ces deux valeurs sont des nombres et que :
- le prix est strictement supérieur à 0
- la réduction est comprise entre 0 et 100

Si les valeurs sont valides, il calcule le montant de la réduction et affiche le prix final.

## Utilisation

1. Exécuter le script avec Python :

```bash
python ".py"
```

2. Entrer un prix, par exemple :

```text
Enter the price : 100
```

3. Entrer une réduction, par exemple :

```text
Enter the discount : 20
```

4. Le script affiche le prix final :

```text
The final price after applying the discount is : 80.0
```

## Remarques

- Le script convertit les entrées en nombres à virgule flottante avant le calcul.
- Si le prix ou le pourcentage de réduction n'est pas un nombre valide, un message d'erreur est renvoyé.
- La réduction doit être un pourcentage entre 0 et 100 inclus.

## Améliorations possibles

- Ajouter une gestion d'erreur plus robuste pour les entrées invalides.
- Permettre de relancer le calcul sans redémarrer le script.
- Ajouter des tests unitaires pour couvrir les cas d'erreur.
