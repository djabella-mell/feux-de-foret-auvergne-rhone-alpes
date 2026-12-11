# Fiches indicateurs, version séance 3

Groupe G12 · Rayan IOUSSAIDENE, Melissa DJABELLA, Lynda LAZRI, Yakoub KEBAILI · MD5 HETIC · 07/12/2026
Territoire : Rhône et Métropole de Lyon (SDMIS 69), règle calibrée sur les 12 départements d'Auvergne-Rhône-Alpes.

Ce fichier prolonge les trois fiches de l'atelier 1 (`G12_Atelier1_KPI.html`). Il complète les champs 11 (référence et cible) et 12 (seuil d'action), et il y ajoute ce qui manquait pour qu'un chiffre guide une décision : une situation de référence qui tient compte de la saison, une estimation du bruit, et un seuil d'alerte écrit à partir de l'historique.
Tous les chiffres viennent de `kpi/calcul_seance3.py` (lancé depuis la racine du dépôt). Les tables sont dans `kpi/resultats/s3_*.csv`.

---

## 0. L'essentiel

| | J(s) · jours de renforcement | C(s) · couverture | R(s) · rendement |
|---|---|---|---|
| **Référence** | Rhône : médiane des 5 étés précédents, 13 jours au niveau ≥ 2 | Région : médiane 2006-2024, 68,6 % au niveau ≥ 2 | Région : médiane 2006-2024, 0,064 feu par jour-département |
| **Bruit** (variation habituelle d'un été à l'autre) | jusqu'à 35 jours (Rhône) | jusqu'à 29 points (étés de 10 feux ou plus) | jusqu'à 0,13 feu par jour |
| **Seuil d'alerte** | plus de 38 jours dans la saison (maximum de 20 étés) | sous 40 % sur une saison de 10 feux ou plus | au-dessus de 0,19 (maximum de 20 étés) |
| **Valeur la plus récente** | 83 jours en 2026 : hors du bruit | 75 % en 2025 : dans le bruit | 0,066 en 2025 : dans le bruit |
| **Cible** | pas de cible unique : une enveloppe à deux niveaux (§ 4.1) | ≥ 70 % sur trois saisons cumulées | pas de cible : indicateur d'arbitrage |

Trois résultats à retenir.

1. **L'écart visé dépasse le bruit pour la couverture.** Passer d'un renfort réservé au niveau 3 (couverture de 17 %) à un renfort dès le niveau 2 (71 %) ajoute 53 points. La plus forte variation d'un été à l'autre est de 29 points, et l'écart-type de 16 points.
2. **Il ne le dépasse pas pour le coût dans le Rhône.** Le seuil 2 ajoute en moyenne 13 jours par été par rapport au seuil 3, alors que le nombre de jours de niveau 2 varie de 35 jours d'un été à l'autre. On ne juge donc pas le coût sur un été : on le dimensionne sur la distribution, et l'été 2026 (83 jours) sort de toute celle qu'on connaît.
3. **Le chiffre de 81 % du tableau de bord est la moyenne de deux étés, pas la couverture attendue.** Il repose sur 47 feux (intervalle à 95 % : 67 à 90 %). Sur vingt étés, la couverture est de 71 % (67 à 74 %). On planifie avec 71 %.

---

## 1. Objectif chiffré et test contre le bruit

L'énoncé de l'objectif de la séance 1 n'est pas dans le dépôt : on reprend l'objectif de l'atelier 1 (« déclencher le dispositif renforcé les jours où il protège le plus, sans dépasser l'enveloppe de jours ») et on lui donne les deux valeurs que demande la séance 3. À remplacer par votre énoncé si le texte diffère.

> **Objectif 2027.** Faire passer la part des feux de plus d'1 ha de la saison survenus un jour renforcé de **a = 17 %** (renfort réservé au niveau 3) à **b ≥ 70 %** (renfort dès le niveau 2), lue sur trois saisons cumulées, avec une enveloppe de jours de renforcement dimensionnée sur la distribution des étés (§ 4.1).

**D'où vient a.** Le seuil actuel du SDMIS est inconnu (question M-6). On prend comme point de départ la règle la plus prudente, « renforcer au niveau élevé » (niveau 3). Si le SDMIS applique déjà le niveau 2, l'écart visé disparaît et il ne reste que le contrôle du coût.

| Valeur | Sur 20 étés reconstitués (2006-2025) | Sur les bulletins réels 2024-2025 |
|---|---|---|
| a · couverture au seuil 3 | **17,4 %** (14,6 à 20,6) · 110 feux sur 632 | 10,6 % · 5 feux sur 47 |
| b · couverture au seuil 2 | **70,6 %** (66,9 à 74,0) · 446 feux sur 632 | 80,9 % · 38 feux sur 47 |
| Écart visé | **+53 points** | +70 points |

Les intervalles sont des intervalles de Wilson à 95 %.

**L'écart visé dépasse-t-il le bruit ?**

| Grandeur | Écart visé | Bruit | Lecture |
|---|---|---|---|
| Couverture C | +53 points | écart-type de 16 points ; plus forte variation fiable de 29 points | **Oui** : 1,8 fois la plus forte variation, 3,2 écarts-types. La couverture est un bon critère pour choisir entre les seuils 2 et 3. |
| Jours de renforcement dans le Rhône | +13 jours par été (14 contre 0,75) | écart-type de 14 jours ; plus forte variation de 35 jours | **Non** : le surcoût d'un été ordinaire est inférieur à la variation naturelle du nombre de jours de danger. |

**Pourquoi la cible b est lue sur trois saisons.** La couverture dépend du seuil et du climat, pas d'un effort : sur un seul été, elle passe sous 70 % onze fois sur vingt (méthode de fixation : historique, médiane de 20 étés). Trois saisons cumulées donnent environ 100 feux : l'erreur d'échantillonnage tombe à 5 points (± 9 points à 95 %).

![Tendance par blocs de cinq étés](resultats/s3_tendance_blocs.png)

---

## 2. Méthode commune

| Choix | Valeur retenue | Pourquoi |
|---|---|---|
| Saison | du 4 juin au 1er octobre (120 jours cibles) | Fenêtre des bulletins 2024-2025 (journal D-10). |
| Niveau d'un jour avant 2024 | niveau reconstitué : l'indice forêt météo (IFM) du jour est comparé au seuil qui reproduit, département par département, le nombre de jours de niveau 2 ou 3 des bulletins 2024-2026 | La Météo des forêts n'est archivée que depuis 2024. Le SAFRAN de Météo-France permet de recalculer l'IFM depuis 1958 (D-12). |
| Période historique | 2006-2025 (20 étés) | Les feux de la BDIFF commencent en 2006. |
| Historique retenu pour estimer le bruit | la plus ancienne année de départ où la série n'a pas de tendance significative (test de Mann-Kendall, p > 0,10), avec au moins dix étés | Règle écrite avant le calcul (D-11), pas choisie à l'œil. |
| Bruit | variation d'un été à l'autre sur l'historique retenu. Pour la couverture : seulement entre deux étés de 10 feux ou plus | Avec moins de 10 feux, une couverture varie par hasard : en 2008, 1 feu sur 3. |
| Seuil d'alerte | médiane de référence moins la plus forte variation habituelle (couverture) ; maximum de l'historique (jours, rendement) | « Au-delà de la plus forte variation habituelle » (séance 3), lié à une action écrite. |

**Contrôle de la reconstitution sur 2024-2025 (région).** Le niveau reconstitué est un proxy ; voici l'écart avec les bulletins réels.

| | Bulletin réel | Reconstitué | Écart |
|---|---|---|---|
| Jours-département de niveau ≥ 2 | 510 | 545 | +7 % |
| Jours-département de niveau ≥ 3 | 51 | 52 | +2 % |
| Feux ≥ 1 ha sur la saison | 47 | 47 | 0 |
| … dont un jour de niveau ≥ 2 | 38 | 33 | −13 % |
| Couverture C(2) | 80,9 % | 70,2 % | −10,7 points |

La reconstitution **sous-estime la couverture** de quelques points : un chiffre de 71 % sur vingt étés est une estimation prudente. Attention, les seuils d'IFM sont calibrés sur 2024-2026 : ces deux étés ne sont donc pas un test indépendant, les dix-huit autres le sont. Dans le Rhône, l'erreur annuelle atteint 8 jours (2 jours reconstitués en 2024 contre 10 au bulletin ; 34 contre 29 en 2025 ; 84 contre 83 en 2026). À partir de 2024, on utilise les bulletins réels.

### 2.1 Tendance, saisonnalité, résidu

La série mensuelle des feux de la région (2006-2025) se décompose en une tendance (moyenne mobile sur 12 mois), un profil saisonnier et un résidu.

![Décomposition mensuelle](resultats/s3_decomposition_mensuelle.png)

| Constat | Chiffre | Conséquence pour les indicateurs |
|---|---|---|
| **Saisonnalité forte** | feux ≥ 1 ha de la région par mois : juin 61, juillet 208, août 248, septembre 114. Hors fenêtre, février à avril concentrent à eux seuls 684 feux ≥ 1 ha | On compare toujours à la même fenêtre de saison. Septembre à −54 % par rapport à août est habituel : ce n'est pas un signal. Et 56 % des feux ≥ 1 ha de la région tombent **hors** de la fenêtre du bulletin. |
| **Pas de saisonnalité hebdomadaire** | 25 % des feux d'été ≥ 1 ha un week-end (intervalle de 22 à 29 %), contre 28,6 % si les jours étaient équivalents | Pas de correction jour de semaine. |
| **Pas de tendance du nombre de feux** | blocs de cinq étés : 24, 30, 40, 33 feux ; Mann-Kendall p = 0,40 | Une longue période est utilisable pour la référence des feux. |
| **Tendance des jours de danger** | blocs : 175, 203, 327, 295 jours-département de niveau ≥ 2 ; Mann-Kendall p = 0,03 ; +13 jours-département par été en moyenne (Theil-Sen) | La référence de J(s) est la médiane des cinq étés précédents, pas celle de toute la période. |
| **Couverture et rendement stables** | C(2) : 61, 72, 60, 80 % par bloc (p = 0,24) ; R(2) : 0,079, 0,078, 0,074, 0,072 (p = 0,87) | Ces deux indicateurs sont structurels : on peut leur associer une référence de long terme. |

Un point pour la lecture : le nombre de jours de danger croît alors que la couverture et le rendement ne bougent pas. Le budget suit le climat, pas la règle.

---

## 3. Réponse aux quatre étapes de l'exercice

### 3.1 Formule, paramètre, source, proxy (rappel des trois fiches)

| | Numérateur | Dénominateur | Paramètres |
|---|---|---|---|
| **J(s)** | jours cibles de la saison où `niveau_j1` ≥ s | sans objet (compte) | s ∈ {2, 3, 4} ; département |
| **C(s)** | F(s) : feux ≥ 1 ha d'un jour où `niveau_j1` ≥ s | F saison : feux ≥ 1 ha d'un jour de bulletin | s ; taille du feu (1 ha) ; zone |
| **R(s)** | F(s) | J(s) | s ; taille du feu ; zone |

Relations exactes : `R(s) = P(s) × M(s)` et `C(s) = J(s) × R(s) / F saison`.

### 3.2 Changer un paramètre : la taille du « feu significatif »

On fait varier la taille retenue pour un feu significatif. Région, 20 étés reconstitués.

| Taille minimale | Feux de saison | C(2) | C(3) | C(2) ÷ C(3) | R(3) ÷ R(2) |
|---|---|---|---|---|---|
| tous | 2 046 | 65,4 % | 14,1 % | 4,6 | 2,1 |
| 0,1 ha | 1 321 | 70,0 % | 14,5 % | 4,8 | 2,0 |
| 0,5 ha | 871 | 70,5 % | 16,3 % | 4,3 | 2,3 |
| **1 ha (retenu)** | **632** | **70,6 %** | **17,4 %** | **4,1** | **2,4** |
| 5 ha | 185 | 76,8 % | 22,7 % | 3,4 | 2,9 |
| 10 ha | 112 | 79,5 % | 22,3 % | 3,6 | 2,8 |

**Ce qui change dans la fiche :** l'effectif des feux (divisé par 18 entre « tous » et 10 ha), donc la précision ; le niveau de C(2) (de 65 à 80 %), donc la cible b (qui passerait de 70 à environ 77 % à 5 ha) ; et R(2), qui est une valeur absolue sans portée tant qu'on ne fixe pas la taille.
**Ce qui ne change pas, décision comprise :** le seuil 2 couvre 3,4 à 4,8 fois plus de feux que le seuil 3 ; un jour de niveau 3 produit plus de 2 fois plus de feux qu'un jour de niveau 2. Le choix entre les seuils 2 et 3, et sa lecture en jours contre couverture, résistent à la définition du feu significatif. La taille doit rester figée avant la saison (D-08) : la changer en cours d'année serait une manière d'améliorer le chiffre.

### 3.3 Ouvrir les données : sources exactes et faisabilité

| Terme | Source exacte | Remplissage et couverture | Ligne de faisabilité |
|---|---|---|---|
| Feu, date, surface | BDIFF (MASA-IGN), export du 18/11/2026, champs `Année`, `Numéro`, `Département`, `Date de première alerte`, `Surface parcourue (m2)` | 52 810 feux, date et surface renseignées à 100 % | **Calculable**, 2006-2025 |
| Niveau J+1 | Météo des forêts, `mdf_2024` à `mdf_2026`, champs `date`, `num_dep`, `niveau_j1` | 100 % des bulletins (près de 36 000 lignes), 96 départements chaque jour | **Calculable**, 2024-2026 seulement |
| Niveau avant 2024 | SAFRAN-ISBA (Météo-France) par l'API EDR de GéoSAS : IFM recalculé à 15 points, 1958-2026 ; seuils calibrés sur les bulletins | tous les jours du 01/08/1958 au 19/11/2026, sans jour manquant | **Proxy** (reconstitution, AUC de 0,80 à 0,93 selon les départements, 0,93 dans le Rhône) |
| Coût d'un jour | aucune | aucun champ | **Manquant** : demande M-5 au SDMIS. Proxy : le nombre de jours |
| Feux du Rhône | BDIFF, mais seulement 0,7 % des interventions de végétation du SDMIS y figurent | 40 feux ≥ 1 ha de saison en 20 ans, dont 35 en 2015 | **Non estimable par été** (15 étés sur 20 sans aucun feu) |

### 3.4 Proxys, biais, sens du biais

| Terme sans champ | Proxy | Biais | Sens |
|---|---|---|---|
| Feu qui justifie le dispositif | feu ≥ 1 ha | un petit feu qui a mobilisé beaucoup de moyens est ignoré ; la surface est parfois estimée, pas mesurée | **sous-estimation** de l'effectif ; effet sur C(2) de 65 à 80 % selon la taille (§ 3.2) |
| Niveau publié la veille | IFM du jour, calibré | 545 jours reconstitués contre 510 réels ; 33 feux couverts contre 38 | surestimation de J, **sous-estimation de C(2) d'environ 10 points** |
| Coût en euros d'un jour | nombre de jours | un jour de niveau 3 engage plus de moyens qu'un jour de niveau 2 | **sous-estimation du coût du seuil 3** par rapport au seuil 2 |
| Feux du Rhône | BDIFF | 0,7 % des interventions de végétation y sont déclarées | **sous-estimation massive** : la règle est calibrée sur la région |

---

## 4. Les trois fiches complétées

### 4.1 Fiche 3 · J(s), jours de renforcement par saison

*(la fiche est présentée en premier : elle porte le budget et dépend le plus du climat)*

| Champ | Valeur |
|---|---|
| 1 Nom | Jours de renforcement par saison, J(s) |
| 2 Question | Q2 : combien de jours chaque seuil coûte-t-il ? |
| 3 à 10 | inchangés (voir `G12_Atelier1_KPI.html`) |
| **11 Référence** | Rhône, seuil 2 : **13 jours** (médiane des cinq étés précédents, 2020-2024 pour juger 2025 et 2021-2025 pour juger 2026 : 13 dans les deux cas ; moyenne de 14 et médiane de 9,5 sur 2006-2025). Seuil 3 : 0 à 2 jours en général. La tendance (+13 jours-département par été sur la région, p = 0,03) rend la médiane de 20 ans trompeuse : on prend les cinq derniers étés. |
| **Écart de 2025** | 34 jours reconstitués (29 au bulletin) : +21 jours, soit 1,6 écart-type ; la plus forte variation habituelle est de 35 jours : **dans le bruit**. |
| **Bruit** | historique 2009-2025 (16 étés ; 2009 est la première année sans tendance significative, p = 0,12). Écart-type de 13,6 jours ; plus forte variation d'un été à l'autre : 35 jours ; maximum de 20 étés : 38 jours (2015 et 2022). |
| **Cible** | **Enveloppe à deux niveaux, pas de cible d'un seul chiffre.** Été ordinaire à chaud : 38 jours (le maximum de 20 étés, 90ᵉ centile à 37 jours). Été extrême : environ 85 jours, ordre de grandeur de 2026. Le montant en euros dépend de la réponse M-5. |
| **12 Seuil d'alerte** | **J(2) > 38 jours dans la saison, compté chaque matin** (cumul depuis la première émission). **Action :** le directeur départemental réexamine l'enveloppe et décide de poursuivre au niveau 2 ou de relever le seuil à 3 pour le reste de la saison. |
| Lecture de 2026 | 83 jours au bulletin (84 reconstitués) : plus de deux fois le maximum de 20 étés, +54 jours en un an (29 en 2025). **Hors du bruit : le compteur de 38 jours aurait été dépassé le 30 juillet 2026** (39ᵉ jour de niveau ≥ 2 de la saison). |
| 13 Limites | Dépend du climat plus que de la règle. Un seul été (2026) dépasse le maximum observé : la queue de la distribution est connue par un point. Erreur de la reconstitution de ± 8 jours par été dans le Rhône. Pas de coût journalier. |

### 4.2 Fiche 2 · C(s), couverture des feux significatifs

| Champ | Valeur |
|---|---|
| 1 Nom | Couverture C(s) |
| 2 Question | Q1 |
| 3 à 10 | inchangés |
| **11 Référence** | Région, seuil 2 : **68,6 %** (médiane 2006-2024, 19 étés ; moyenne pondérée de 70,6 %). Aucune tendance significative (p = 0,24) : l'historique complet est justifié. La médiane des cinq derniers étés (83 %) est trop influencée par les petits effectifs. Seuil 3 : 17 %. |
| **Écart de 2025** | 75,0 % (27 feux sur 36) : +6 points, soit 0,4 écart-type : **dans le bruit**. Les deux étés 2024-2025 des bulletins (80,9 %, 38 sur 47) sont aussi dans le bruit, et leur intervalle à 95 % (67 à 90 %) recouvre la couverture de long terme. |
| **Bruit** | historique 2006-2024. Écart-type de 16 points. Plus forte variation entre deux étés de 10 feux ou plus : **29 points** (2023 à 2024). Neuf variations fiables sur quatorze étés. |
| **Cible** | **b ≥ 70 % sur trois saisons cumulées** (méthode historique, médiane de 20 étés ; départ a = 17 %). |
| **12 Seuil d'alerte** | **Vigilance (orange) :** moins de 53 % sur une saison de 10 feux ou plus (10ᵉ centile des quatorze étés fiables). **Alerte (rouge) :** moins de **40 %** (médiane − 29 points), niveau jamais observé sur une saison de 10 feux ou plus (minimum fiable : 44 %). **Actions :** orange, vérifier d'abord la mesure (déclarations, surfaces, hors saison) ; rouge, revue du seuil de déclenchement avant la saison suivante. |
| 13 Limites | Valeur non publiable sans l'effectif. **Dans le Rhône, non estimable par été** : 15 étés sur 20 sans feu, une valeur peut passer de 0 à 100 % avec un seul feu. Sur 20 étés cumulés (40 feux), 62,5 % (47 à 76 %). 56 % des feux ≥ 1 ha de la région tombent hors fenêtre du bulletin. Risque de Goodhart : voir § 6. |

![Bruit de J(2) dans le Rhône et de C(2) dans la région](resultats/s3_bruit.png)

### 4.3 Fiche 1 · R(s), rendement du déclenchement

| Champ | Valeur |
|---|---|
| 1 Nom | Rendement R(s) |
| 2 Question | Q3, et arbitrage entre Q1 et Q2 |
| 3 à 10 | inchangés |
| **11 Référence** | Région, seuil 2 : **0,064 feu ≥ 1 ha par jour-département** (médiane 2006-2024 ; valeur poolée de 0,089). Aucune tendance (p = 0,87). |
| **Écart de 2025** | 0,066 : **dans le bruit** (0,4 écart-type). Sur les bulletins 2024-2025, R(2) = 0,075. |
| **Bruit** | historique 2006-2024. Écart-type de 0,048 ; plus forte variation d'un été à l'autre : 0,131 ; maximum : 0,194 (2015). |
| **Cible** | Aucune. R est un indicateur d'arbitrage entre couverture et jours, pas un objectif : le fixer comme cible inciterait à retirer des jours de renforcement (Goodhart). |
| **12 Seuil d'alerte** | **R(2) > 0,19 sur une saison** (au-dessus de tout l'historique). **Action :** vérifier d'abord l'été (feu hors norme, saisie en lot) ; s'il est confirmé, remonter la question de l'engagement au niveau 2 à la direction. |
| **Rendement relatif** | R(3) ÷ R(2) = **2,4 sur 20 étés** (intervalle de rééchantillonnage des étés : 1,5 à 3,0 ; de 2,0 à 2,5 en retirant n'importe quel été, 2,0 sans 2022). Sur les deux bulletins 2024-2025 il valait 1,3, et de 0,8 à 2,1 selon la variante. |
| 13 Limites | Le rapport R(3) ÷ R(2) était jugé non robuste dans l'atelier 1 sur deux étés. Sur vingt étés il l'est (toujours > 1,5), mais **il repose en partie sur 2015 et 2022** (54 des 110 feux de niveau 3 en 2022). Il confirme qu'un jour de niveau 3 est plus productif, pas qu'il faille s'y limiter : la décision reste un arbitrage de budget (C contre J). Dans le Rhône, R(s) n'est pas estimable par été. |

---

## 5. Les autres indicateurs du jeu

| Indicateur | Statut | Référence | Bruit | Seuil d'alerte |
|---|---|---|---|---|
| **P(s)**, précision | dérivé : R(s) = P(s) × M(s) | 7,1 % au seuil 2 (bulletins 2024-2025) | **non estimable sur 20 étés** : il faudrait connaître chaque jour actif, hors du champ de la reconstitution | à fixer sur les bulletins des saisons 2027 et suivantes |
| 9 · Part des feux ≥ 1 ha hors fenêtre du bulletin | contexte, suivi | région : 59 % (médiane 2006-2024) ; 31 % en 2025 | écart-type de 20 points ; plus forte variation 54 points | aucun : indicateur de contexte, pas de levier. Son niveau (56 % sur 20 ans) justifie qu'on demande une règle hors saison (février à avril) |
| 10 · Feux ≥ 1 ha en saison pour 100 000 ha boisés | contexte, suivi | région : 0,74 (médiane 2006-2024) ; 1,33 en 2025 | écart-type de 1,1 | **Rhône : non estimable** (médiane de 0, 2015 à 41 feux pour 100 000 ha) |

---

## 6. Ce qu'on a corrigé en revérifiant les fiches de l'atelier 1

| Fiche | Correction | Raison |
|---|---|---|
| Les trois | historique porté de 2 à 20 étés | la référence et le bruit exigent de l'historique ; il vient du proxy reconstitué, dont l'écart est publié (§ 2) |
| J(s) | référence sur les cinq derniers étés, pas sur la moyenne | tendance significative (p = 0,03) |
| J(s) | cible remplacée par une enveloppe à deux niveaux | le surcoût moyen est inférieur au bruit (§ 1) |
| C(s) | le 80,9 % de l'atelier 1 devient « deux étés », la cible est lue sur trois saisons | 47 feux, intervalle de 67 à 90 % |
| C(s) | variations calculées seulement entre étés de 10 feux ou plus | 2008 : 1 feu sur 3, bruit d'échantillonnage |
| R(s) | R(3) ÷ R(2) réévalué sur 20 étés : robuste (> 1,5), mais avec conditions | l'atelier 1 le jugeait non robuste sur deux étés |
| C(s), R(s) | « non estimable par été » dans le Rhône | 15 étés sur 20 sans feu ≥ 1 ha |
| Garde-fous (Goodhart) | trois règles ajoutées ci-dessous | voir ci-dessous |

**Garde-fous contre le détournement.**
1. La taille du feu significatif et la fenêtre de saison sont figées avant la saison (D-08, D-10).
2. Chaque valeur de C est publiée avec son effectif. Sous 10 feux, elle est notée « non concluante ».
3. Un indicateur de contrôle produit par un tiers accompagne C : détections satellitaires NASA FIRMS (déjà dans l'entrepôt) et alertes reçues au CODIS. Si C monte pendant que le rapport entre détections et interventions baisse, on suspecte la mesure.

## 7. Aide à la décision : prix d'un feu couvert et enveloppe de jours

Ajout du 09/12/2026. Les fiches mesurent le seuil ; cette section traduit les mêmes données en options budgétaires. Calcul : `kpi/calcul_seance3.py`, § 4. Tables : `s3_rendement_par_niveau.csv`, `s3_enveloppe.csv`. Figure : `s3_enveloppe.png`.

**Prix d'un feu couvert** (feux ≥ 1 ha de saison, 2006-2025, niveau reconstitué) :

| Jour de niveau… | Région : jours | Région : feux | Jours par feu | Rhône : jours par feu |
|---|---|---|---|---|
| 1 | 23 801 | 186 | 128 | 141 (15 feux) |
| 2 seul | 4 490 | 336 | 13 | 11 (24 feux) |
| 3 | 509 | 110 | 5 | 15 (1 feu) |

**Enveloppe** : niveau 3 toujours renforcé, jours de niveau 2 dans l'ordre d'arrivée jusqu'à N par saison et par département.

| N | 0 | 10 | 20 | 30 | 38 | 60 | sans plafond |
|---|---|---|---|---|---|---|---|
| Couverture, région | 17,4 % | 30,2 % | 42,1 % | 52,1 % | 57,4 % | 69,0 % | 70,6 % |
| Feux couverts, Rhône (sur 40) | 1 | 12 | 22 | 23 | 25 | 25 | 25 |
| Saisons épuisées, Rhône | 90 % | 45 % | 30 % | 15 % | 0 % | 0 % | 0 % |

Jours de niveau ≥ 2 par saison dans le Rhône : médiane 9,5, 9 étés sur 10 sous 37, maximum 38 (2006-2025) ; 84 en 2026 (reconstitué ; 83 au bulletin). Limite : 35 des 40 feux du Rhône datent de 2015.

![Enveloppe](resultats/s3_enveloppe.png)

---

## 8. Les constats de la commande et la position du Rhône

Ajout du 09/12/2026 (`kpi/calcul_seance3.py`, § 5 ; tables `s3_plaintes.csv`, `s3_departements.csv`, `s3_national.csv`).

| Constat des chefs de centre | Mesure (région, 2006-2025) |
|---|---|
| Danger annoncé sans feu | 92,6 % des jours de niveau ≥ 2 sans feu ≥ 1 ha (4 629 / 4 999) ; 83,7 % au niveau 3 (426 / 509) |
| Feux les jours d'indice bas | 29,4 % des feux d'été ≥ 1 ha un jour de niveau 1 (186 / 632) |

| Rhône face à la France | Rhône | Médiane | Rang |
|---|---|---|---|
| Jours de niveau ≥ 2 (bulletin) 2024 / 2025 / 2026 | 10 / 29 / 83 | 1 / 25 / 74 | 22e / 41e / 34e sur 96 |
| Interventions feux de végétation par an, 2014-2024 | 720 | 411 | 18e sur 95 |
| Feux BDIFF pour 100 interventions | 0,7 | 1,9 | 71e sur 95 |

Bulletins réels 2024-2025, France (534 feux ≥ 1 ha) : le seuil 2 couvre 84 % des feux pour 18 % des jours ; le seuil 3, 30 % pour 3 %.

Matrice de décision complète : `docs/matrice_decision.md`.

---

## 9. Prévisions

Ajout du 10/12/2026 (`kpi/prevision.py`, `kpi/calcul_seance3.py` § 6 ; tables `s3_prevision_2027.csv`, `s3_backtest_annuel.csv`, `s3_backtest_saison.csv`, `s3_modele_*.csv` ; figure `s3_prevision_2027.png`).

| Rhône, 2027 | Niveau ≥ 2, avec tendance | Niveau ≥ 2, sans tendance | Niveau 2 seul, avec tendance |
|---|---|---|---|
| Médiane | 15 | 5 | 14 |
| Intervalle à 80 % | 1-55 | 0-27 | 2-48 |
| P(> 38 jours) | 19,1 % | 4,8 % | 15,4 % |

Backtest annuel (1991-2026) : 31/36 dans l'intervalle à 80 %. Backtest en saison (1991-2026) : 81 % au 1er juillet (erreur 8,1 jours), 83 % au 15 juillet (6,2), 83 % au 1er août (5,0) ; règle naïve : 9,4 ; 8,3 ; 5,7 jours. Modèle (test 2020-2025, 210 feux) : AUC 0,81 (IFM brut), 0,85 (IFM rapporté au seuil du département), 0,87 (modèle) ; à jours égaux, 168 puis 185 feux couverts.

![Prévision 2027](resultats/s3_prevision_2027.png)

---

## 10. Ce qui reste à confirmer

| Élément | Qui | Effet sur ce fichier |
|---|---|---|
| Seuil de déclenchement actuel du SDMIS (M-6) | SDMIS | fixe la valeur de départ a (17 % ou 71 %) |
| Coût d'un jour de renforcement et enveloppe 2027 (M-5) | SDMIS | transforme J(s) en euros et donne la cible de l'enveloppe |
| « 1 ha » comme définition du feu significatif (D-08) | SDMIS | la cible b varie de 65 à 80 % selon cette taille |
| Interventions 2015-2026 avec surface et heure (M-1, M-2) | SDMIS | rend le Rhône estimable ; sert à l'attribution (`03_attribution.md`) |
