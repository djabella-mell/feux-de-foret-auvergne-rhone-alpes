# Journal des décisions du dossier KPI

Une décision n'est jamais effacée : si elle change, une nouvelle ligne la remplace et renvoie à l'ancienne. Les décisions de modélisation (D-01, D-02, D-04 à D-07, D-09) restent dans `docs/decisions.md`. Celles qui portent sur les indicateurs sont tenues **ici** ; `docs/decisions.md` y renvoie.

Les décisions marquées **à valider** sont des propositions : elles ne sont pas encore validées par le groupe.

## Décisions reprises de la phase de cadrage

| N° | Date | Décision | Justification | Porteur |
|---|---|---|---|---|
| D-03 | 17/11 | Les indicateurs sont calculés à l'échelle des 12 départements de la région ; une conclusion sur le Rhône est une transposition tant que les interventions du SDMIS manquent. | Le Rhône seul compte 3 feux de plus d'1 ha en 2024-2025 et 40 en vingt étés : trop peu pour estimer une couverture par été. | Sources |
| D-08 | 17/11 | Feu significatif = surface parcourue d'au moins 1 ha. **Provisoire**, à faire valider par le SDMIS. | La commande ne fixe pas de taille. La sensibilité de 0 à 10 ha ne change pas le choix entre les seuils 2 et 3 (fiche C). | Groupe |

## Décisions de la séance 3 (7/12)

| N° | Date | Décision | Justification | Porteur |
|---|---|---|---|---|
| D-10 | 07/12 | Saison = fenêtre fixe du 4 juin au 1er octobre (120 jours cibles), la même pour tous les étés. | C'est la fenêtre des bulletins 2024-2025. Une fenêtre qui change d'un été à l'autre changerait C sans rien changer sur le terrain. | Pipeline et modèle |
| D-11 | 07/12 | Historique du bruit = la plus ancienne année de départ sans tendance significative (Mann-Kendall, p > 0,10), avec au moins 10 étés. | Règle écrite avant le calcul, et non choisie en regardant les courbes. | Groupe |
| D-12 | 07/12 | Avant 2024, le niveau d'un jour est le niveau reconstitué (IFM SAFRAN calé sur les bulletins) ; à partir de 2024, ce sont les bulletins réels. | La Météo des forêts n'est archivée que depuis juin 2024. Le proxy sous-estime C(2) d'environ 10 points (contrôle dans la fiche C). | Pipeline et modèle |
| D-13 | 07/12 | Bruit = variation d'un été à l'autre. Pour C, on ne prend que les étés de 10 feux ou plus. Dans le Rhône seul, C et R sont « non estimables par été ». | En dessous de 10 feux, une couverture varie au hasard (2008 : 1 feu sur 3). Le Rhône compte 15 étés sur 20 sans feu d'au moins 1 ha. | Groupe |
| D-14 | 07/12 | Groupe de comparaison : Allier, Loire, Puy-de-Dôme. Un 5e critère (manière de déclarer) a été ajouté **avant** tout résultat d'effet. | La Haute-Loire déclare 6 fois plus de feux à la BDIFF que le Rhône : c'est une différence de mesure, pas de risque. | Groupe |
| D-15 | 07/12 | Cible de couverture : au moins 70 % sur trois saisons cumulées ; valeur de départ a = 17 % (seuil 3). | Sur une seule saison, C passe sous 70 % onze étés sur vingt. Trois saisons donnent environ 100 feux. | Groupe |
| D-16 | 07/12 | Seuils d'alerte : J(2) > 38 jours ; C(2) < 40 % (vigilance sous 53 %) ; R(2) > 0,19. | Chaque seuil est placé au-delà de la plus forte variation de l'historique et lié à une action (fiches). | Groupe |
| D-17 | 07/12 | Pas de cible unique pour les jours de renforcement : une enveloppe à deux niveaux, 38 jours puis environ 85 jours. | Le surcoût moyen (+13 jours) est inférieur au bruit (35 jours). | Groupe |
| D-18 | 07/12 | Période d'attribution : avant = 2016-2025 ; 2026 est exclu ; après = 2027-2029. | 2026 est un été de transition : record de jours de danger, dispositif non documenté. | Groupe |
| D-19 | 07/12 | Nouvelles demandes au SDMIS : M-13 (journal des jours renforcés en 2027) et M-14 (mêmes extraits pour les SDIS 03, 42 et 63). | Sans elles, ni le traitement ni la « même mesure » du groupe de comparaison ne sont vérifiables. | Cheffe de projet |
| D-20 | 07/12 | Le rapport R(3) ÷ R(2) peut être cité, avec ses conditions : 2,4 sur 20 étés (rééchantillonnage : 1,5 à 3,0). | L'atelier 1 le jugeait non robuste sur deux étés. Sur vingt étés il l'est, mais il dépend en partie de 2015 et de 2022. | Groupe |

## Décisions de la séance 4 (8/12) — à valider

| N° | Date | Décision | Justification | Ce que ça coûte | Porteur |
|---|---|---|---|---|---|
| D-21 | 08/12 | **KPI principal de la décision de seuil (Q2) : C(s)** au lieu de R(s). R devient KPI secondaire (arbitrage). | La décision « seuil 2 ou 3 » se lit sur C : l'écart (+53 points) dépasse le bruit (29 points). R n'a pas de cible : en fixer une pousserait à retirer des jours renforcés (Goodhart). R(3) ÷ R(2) = 2,4 dit qu'un jour de niveau 3 est plus productif, pas qu'il faille s'y limiter. | L'atelier 1 présentait R comme KPI de décision : les deux pièces divergent, et c'est ce dossier qui fait foi. | Groupe (à valider) |
| D-22 | 08/12 | Les questions GQM de l'atelier 1 (Q1 à Q3) sont **renommées G1 à G3**. | Elles portaient les mêmes numéros que les questions analytiques Q1 à Q4 de la commande, avec un autre sens. | Aucun. | Groupe (à valider) |
| D-23 | 08/12 | Ajout de l'indicateur **Y(S)** au jeu : part des feux d'un jour de niveau 2 ou plus qui dépassent la taille S. | Le ROI exige un indicateur pour chaque bénéfice. C ne mesure que l'adéquation du déclenchement, pas un feu évité. | Y n'est pas mesurable sur la BDIFF dans le Rhône : il dépend de M-1 (D-26). | Groupe (à valider) |
| D-24 | 08/12 | **Cinq objectifs retenus** (O1 à O5), après fusion des doublons (liste dans 01_diagnostic_objectifs.md). | La consigne demande 3 à 5 objectifs. Les doublons fusionnés y sont listés. | — | Groupe (à valider) |
| D-25 | 08/12 | Classement : **O5 reporté** (calibrage Rhône contre région, donnée M-1 manquante), **O3 reporté** (zonage, données M-9 et M-10 manquantes), **O4 reporté à la saison 2028** (signal hors saison, bénéfice non mesuré). | Méthode de la consigne : on écarte d'abord les objectifs dont la donnée manque, puis on classe le reste par impact et coût. | Voir 04_classement.md, colonne « ce que ça coûte ». | Groupe (à valider) |
| D-26 | 08/12 | **Indicateurs impossibles à calculer** : C et R dans le Rhône par été → approximer par la région et collecter (M-1). Y(S) dans le Rhône → collecter (M-1), sinon renoncer à l'attribuer. Coût en euros d'un jour → approximer par une hypothèse construite et collecter (M-5). Densité de feux par hectare boisé → reportée avec O5. | Trois réponses possibles (collecter, approximer, renoncer) : chacune est choisie explicitement. | Tant que M-1 manque, la règle reste une transposition régionale. | Groupe (à valider) |
| D-27 | 08/12 | ROI : baseline = seuil 3 (**supposé**, M-6) ; horizon = 2027-2029 ; coût d'une journée = hypothèse construite sur les indemnités SPV (arrêté du 29/09/2026) ; valeur d'un hectare = 8 550 € (ONF). | Même horizon que l'attribution (D-18). Faute de M-5, un coût construit et déclaré vaut mieux qu'un chiffre inventé. | Si le SDMIS renforce déjà au niveau 2, le ROI n'a plus d'objet (05_roi.md). | Pipeline et modèle (à valider) |
| D-28 | 08/12 | Quand la table `fct_ifm_ete` (1er juin-30 septembre) et la fenêtre de saison (4 juin-1er octobre) divergent, la fenêtre de D-10 l'emporte pour tout indicateur. | Il faut une seule définition de la saison (glossaire, conflit n° 4). | `fct_ifm_ete` sert seulement au graphique 1958-2026. | Pipeline et modèle (à valider) |
| D-29 | 08/12 | Le rendu de l'atelier 1 (déposé sur Drive) n'est pas versionné dans `kpi/`. Ses fiches sont **remplacées** par 02bis_fiches_indicateurs.md, et ce qui reste valable est repris ici. | Règle « ne pas redire » : une seule version des fiches. | Les chiffres de l'atelier 1 calculés sur deux étés (C(2) = 80,9 %) ne sont plus la référence (fiche C). | Groupe (à valider) |
