# Dossier KPI — Saison feux 2027, SDMIS 69 (groupe G12)

Tout ce qui est évalué pour le cours de KPI se trouve dans ce dossier. Chaque information est écrite dans une seule pièce ; les autres y renvoient.

## Ordre de lecture

| Pièce | Contenu | Séance |
|---|---|---|
| [glossaire.md](glossaire.md) | Termes du cours, termes des métriques, définitions qui divergent d'une source à l'autre | toutes |
| [01_diagnostic_objectifs.md](01_diagnostic_objectifs.md) | Décision, quatre niveaux, hypothèse stratégique et verdict, limites, objectifs O1 à O5 | S1 |
| [02bis_fiches_indicateurs.md](02bis_fiches_indicateurs.md) | Jeu v0 et rôles, indicateurs écartés, fiches (RACER, détournement, garde-fou), pré-mortem, référence, bruit et seuils d'alerte | S2, S3 |
| [03bis_attribution.md](03bis_attribution.md) | Plan d'attribution | S3 |
| [02_fiches_indicateurs.md](02_fiches_indicateurs.md) | Version du 10/12 : référence, bruit, seuils d'alerte, enveloppe de jours, prévisions | S3 |
| [03_attribution.md](03_attribution.md) | Plan d'attribution, version citée par `docs/` | S3 |
| [04_classement.md](04_classement.md) | Classement des objectifs, ce qu'on reporte et ce que ça coûte | S4 |
| [05_roi.md](05_roi.md) | Dossier de ROI de O1 | S4 |
| [decisions.md](decisions.md) | Journal des décisions sur les indicateurs | toutes |
| `calcul_seance3.py` | Calcul de la référence, du bruit, des seuils d'alerte et de la valeur de départ a | S3 |
| `calcul_roi.py` | Calcul du ROI, des scénarios, de la sensibilité et du plafond | S4 |
| `resultats/` | Tables et figures produites par les deux scripts | — |

## Reproduire les calculs

Depuis la racine du dépôt, une fois l'entrepôt reconstruit (`pipeline/construire_entrepot.py`, puis `pipeline/sources_longues.py`, qui écrivent `data/marts/`, hors Git) :

```
pip install -r kpi/requirements.txt
python kpi/calcul_seance3.py
python kpi/calcul_roi.py
```

`calcul_roi.py` tourne aussi sans l'entrepôt. Dans ce cas, seul le plafond lu dans `data/marts/` est absent de `resultats/roi_plafond.csv`.

## Sources citées entre crochets

| Repère | Source |
|---|---|
| [S3] | `kpi/calcul_seance3.py` → `kpi/resultats/s3_*`, calculé sur `data/marts/` |
| [ROI] | `kpi/calcul_roi.py` → `kpi/resultats/roi_*.csv` |
| [BDIFF] | Base de données sur les incendies de forêt en France, ministère de l'Agriculture et IGN, https://bdiff.agriculture.gouv.fr/incendies — export par région 2006-2025, extrait le 18/11/2026 ; usage non commercial |
| [MdF] | Archives de la Météo des forêts, Météo-France, https://www.data.gouv.fr/datasets/692f01d38fef6c5815d9262a/ — `mdf_2024` à `mdf_2026` |
| [SAFRAN] | Réanalyse SAFRAN-ISBA, Météo-France, via l'API EDR de GéoSAS (INRAE, Institut Agro), https://api.geosas.fr/edr/collections/safran-isba |
| [FIRMS] | NASA FIRMS, https://firms.modaps.eosdis.nasa.gov — détections MODIS et VIIRS |
| [DGSCGC] | Statistiques des services d'incendie et de secours, ministère de l'Intérieur, data.gouv.fr |
| [BD Forêt] | BD Forêt V2, IGN, https://geoservices.ign.fr/bdforet |
| [casernes] | Casernes du SDMIS, https://data.grandlyon.com |
| [presse] | Lyon Capitale et info.fr, citant le SDMIS ou la préfecture, juin-juillet 2026 (chiffres repris dans `docs/sources/`) |
| [arrêté SPV] | Arrêté du 29 septembre 2026 fixant le montant de l'indemnité horaire de base des sapeurs-pompiers volontaires, JO du 2 octobre 2026 ; montants relayés par Banque des Territoires (Localtis) |
| [ONF] | Valeur d'un hectare brûlé, 8 550 €, travaux compris : Office national des forêts, cité par UFC-Que Choisir, « Feux de forêt : les budgets flambent », https://www.quechoisir.org/enquete-feux-de-foret-les-budgets-flambent-n9017/ |
| [Navarre] | Coût d'extinction de 10 000 € par hectare, agence forestière de Navarre (Espagne), cité par Euronews, 27/07/2026 |

## Ce qui est hors de ce dossier

Le pipeline (`pipeline/`), le tableau de bord (`dashboard/`) et le dossier de sources (`docs/sources/`) relèvent des modules A et C. Le rendu de l'atelier 1 a été déposé sur Drive ; son contenu utile est repris ici (D-29).
