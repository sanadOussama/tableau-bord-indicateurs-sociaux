# Tableau de bord d'indicateurs sociaux

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)
![Licence](https://img.shields.io/badge/Licence-MIT-2E7D32)

Génère automatiquement un rapport HTML de suivi d'indicateurs sociaux par territoire : valeurs, évolutions, alertes et classement.

## Question métier

Comment un responsable peut-il voir en une minute quels territoires s'améliorent, lesquels se dégradent, et où agir en premier ?

## Ce que fait le projet

- génère des indicateurs synthétiques pour 12 territoires sur 12 mois ;
- calcule le dernier niveau, l'évolution sur 3 mois et une alerte ;
- classe les territoires par indice de vigilance ;
- produit un rapport `rapport.html` lisible dans un navigateur.

Indicateurs suivis : demandes d'aide, délai moyen de traitement, taux de couverture et satisfaction des bénéficiaires.

## Lancer

```bash
python3 src/dashboard.py
python3 -m unittest discover -s tests
```

Ouvrez ensuite `rapport.html`.

## Données

Données **synthétiques**, créées pour la démonstration. La structure est prête à recevoir des données réelles anonymisées au format CSV.

## Suite possible

- import CSV réel ;
- graphiques par territoire ;
- export PDF ;
- alertes automatiques mensuelles.
