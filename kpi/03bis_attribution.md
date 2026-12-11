# 3. Plan d'attribution (S3)

Ce plan est écrit **avant la saison 2027** : aucune action n'a eu lieu et aucun résultat d'effet n'est annoncé. On vérifie ce qui peut l'être sur les données disponibles, puis on conçoit l'attribution du reste. Les indicateurs sont définis dans [02bis_fiches_indicateurs.md](02bis_fiches_indicateurs.md), les termes dans le [glossaire](glossaire.md), les sources entre crochets dans le [README](README.md).

Une couverture élevée prouve que le renfort tombe les bons jours, pas qu'il change quelque chose : un feu survenu un jour renforcé n'est pas un feu évité. L'attribution porte donc sur un résultat situé plus loin dans la chaîne.

## 3.1 Ce qu'on veut attribuer

| Élément | Contenu |
|---|---|
| Action évaluée | Déclencher le dispositif renforcé dès le niveau 2 (prévision J+1) en 2027, avec une enveloppe de jours dimensionnée sur la distribution des étés (O1, O2). |
| Chaîne causale supposée | Jour de niveau ≥ 2 → patrouilles, guet, prépositionnement → détection et attaque plus précoces → moins de feux qui dépassent une taille S → moins de surface brûlée. Chaque flèche est **supposée**. |
| Indicateur suivi | **Résultat primaire Y(S)** : part des feux de végétation d'un jour de niveau ≥ 2 qui dépassent la taille S dans le Rhône. S est fixée avant la saison pour que 10 à 30 % des feux la dépassent (fiche Y). **Résultat secondaire** : R(2) sur la BDIFF, témoin de cohérence, pas une preuve. |
| Variation attendue | Une baisse de Y dans le Rhône plus forte que dans le groupe de comparaison. Pour que le ROI de O1 soit nul dans le scénario central, la baisse relative doit atteindre **au moins 38 %** (05_roi.md [ROI]). |
| Référence | Y sur la période « avant » 2016-2025, dans le Rhône et dans le groupe de comparaison (différence de différences). |
| Bruit | Sur la BDIFF, il est mesuré par le placebo (3.4) : écart-type de 0,28 feu par jour sur R(2). Sur les interventions du SDMIS, il est **non estimable** avant d'obtenir M-1. |

## 3.2 Les explications possibles d'une variation de Y

| Explication | Ce qu'on observerait si elle était vraie | Comment la vérifier |
|---|---|---|
| **1. L'action a produit la variation** : le renfort au niveau 2 a fait attaquer les feux plus tôt. | Y baisse dans le Rhône **les jours de niveau ≥ 2**, mais pas les jours de niveau 1 ; la baisse est plus forte que dans le groupe de comparaison ; le délai d'attaque raccourcit les jours renforcés (fichier M-1 : heure d'alerte, heure d'arrivée). | Différence de différences sur Y, Rhône contre Allier, Loire et Puy-de-Dôme, avec les cinq conditions de la règle de lecture (3.5). Contrôle interne : Y des jours de niveau 1 doit rester stable. |
| **2. Autre chose a changé en même temps** : été plus humide, débroussaillement, nouveaux moyens, autre règle chez les voisins. | Y baisse aussi dans le groupe de comparaison et aussi les jours de niveau 1 ; les jours de niveau ≥ 2 sont beaucoup moins nombreux qu'avant ; un événement daté (achat d'engins, arrêté) précède la baisse. | Jours de danger de chaque département (IFM reconstitué [SAFRAN]) ; Y mesuré **par jour de niveau ≥ 2**, ce qui compare à météo égale ; le groupe de comparaison vit le même été ; liste des changements de moyens et de règles demandée au SDMIS et aux trois SDIS (M-14). |
| **3. Ce n'est pas un vrai changement** : bruit, changement de mesure, hasard. | La baisse reste dans la distribution du placebo 2016-2025 ; le nombre de petits feux saisis augmente (davantage de déclaration) ; l'indicateur T (détections FIRMS par feu) baisse fortement ; la part des surfaces « estimées » change. | Comparer l'écart au 95e centile du placebo (3.4) ; suivre le volume de feux par jour de niveau ≥ 2 et l'indicateur T (fiches Y et T) ; garder la même source, la même taille S et la même définition avant et après. |

**Le premier risque est le troisième.** La BDIFF ne contient que 0,7 % des interventions de végétation du Rhône [DGSCGC × BDIFF]. Si le SDMIS se mettait à la remplir, Y bougerait sans qu'aucun feu n'ait changé.

## 3.3 Le point de comparaison

**Effet attribuable** = baisse de Y dans le Rhône − baisse de Y dans les territoires comparables.

Un département est comparable s'il remplit **cinq conditions**, fixées avant tout résultat d'effet et testées sur l'historique [S3] :
1. corrélation annuelle des jours de niveau 2 avec le Rhône d'au moins 0,70 ;
2. IFM moyen d'été compris entre 0,75 et 1,33 fois celui du Rhône ;
3. taux de boisement compris entre 0,5 et 2 fois celui du Rhône ;
4. corrélation de rang des feux par été d'au moins 0,30 ;
5. part des interventions retrouvée dans la BDIFF comprise entre 0,5 et 2 fois celle du Rhône.

| Département | Corr. météo | IFM ÷ Rhône | Boisement ÷ Rhône | Corr. feux | Déclaration ÷ Rhône | Comparable |
|---|---|---|---|---|---|---|
| Allier (03) | 0,75 | 1,24 | 0,79 | 0,48 | 0,88 | **oui** |
| Loire (42) | 0,94 | 1,20 | 1,17 | 0,49 | 0,54 | **oui** |
| Puy-de-Dôme (63) | 0,77 | 1,15 | 1,42 | 0,52 | 1,84 | **oui** |
| Haute-Loire (43) | 0,76 | 0,95 | 1,65 | 0,47 | **6,28** | non : déclaration |
| Ain (01) | 0,83 | **0,62** | 1,38 | **0,09** | 0,51 | non |
| Savoie (73) | 0,80 | **0,63** | 1,39 | **0,09** | 1,60 | non |
| Haute-Savoie (74) | 0,80 | **0,32** | 1,66 | **−0,19** | **4,65** | non |
| Isère (38) | 0,75 | 0,80 | 1,54 | **−0,16** | **10,0** | non |
| Cantal (15) | 0,78 | 0,78 | 1,20 | **0,19** | **21,3** | non |
| Ardèche (07) | **0,63** | 1,04 | **2,25** | 0,30 | **21,2** | non |
| Drôme (26) | **0,31** | 1,27 | **2,04** | **0,17** | **3,76** | non |

Les valeurs en gras sont celles qui excluent le département.

Le cinquième critère a été ajouté après un premier passage sur les quatre premiers, **avant tout résultat d'effet**. Le premier groupe comptait la Haute-Loire, qui déclare six fois plus de feux à la BDIFF que le Rhône : c'est une différence de mesure, pas de risque (D-14).

**Groupe retenu : Allier, Loire, Puy-de-Dôme.**

**Ce qui empêche une comparabilité parfaite :**
- Le Rhône est urbain (1,9 million d'habitants) : aucun département du groupe ne lui ressemble par la population, donc par les causes humaines de départ de feu.
- Trois départements, c'est peu : l'estimation sera refaite en retirant chacun d'eux.
- **Hypothèse non vérifiée** : ces trois SDIS ne changent pas leur règle en 2027 (à demander, M-14).

## 3.4 Ce qu'on peut déjà vérifier : le bruit de l'attribution

On rejoue la comparaison sur le passé, là où aucune action n'a eu lieu (différence de différences « placebo »). Pour chaque année t de 2009 à 2025, on calcule la variation de R(2) du Rhône entre deux périodes de deux étés, moins celle du groupe [S3]. Si l'écart placebo est souvent grand, un effet de même taille ne prouve rien.

| Grandeur | Valeur |
|---|---|
| Écart-type de l'écart placebo | 0,28 feu par jour |
| 95e centile de sa valeur absolue | 0,46 |
| Niveau de R(2) dans le Rhône (20 étés) | 0,09 |
| Rapport | **5 fois le niveau** |

**Lecture.** Sur la BDIFF, une baisse de R(2) dans le Rhône n'est pas détectable : il faudrait qu'elle dépasse cinq fois le niveau de départ. Le résultat secondaire public ne peut donc pas porter la preuve. Ce constat tient en retirant chacun des trois départements (écart-type de 0,24 à 0,29). Les valeurs extrêmes viennent de 2015, année où le Rhône compte 35 feux de plus d'1 ha.

**Avec les interventions du SDMIS (hypothèse).** Le Rhône compte en moyenne 720 interventions de végétation par an [DGSCGC, 2014-2024]. Si elles se répartissaient comme les jours de niveau ≥ 2 (borne basse), on aurait environ 250 feux par bras sur trois saisons. La différence détectable (risque 5 %, puissance 80 %) serait :

| Part de base des feux au-dessus de S | Différence détectable | Soit, en relatif |
|---|---|---|
| 5 % | 5,4 points | 109 % : indétectable |
| 10 % | 7,5 points | 75 % |
| 20 % | 10,0 points | 50 % |
| 30 % | 11,4 points | 38 % |

Même avec les interventions, seul un effet d'au moins 38 à 50 % serait attribuable en trois saisons. Un effet plus modeste (10 à 30 %) donnerait « non attribuable », sans que cela prouve l'inefficacité du dispositif.

## 3.5 La règle de lecture, fixée avant de regarder les résultats

| Période | Saisons | Justification |
|---|---|---|
| Avant | 2016 à 2025 (dix étés) | Assez longue pour tester les tendances parallèles, assez récente pour que la tendance des jours de danger n'écrase pas la comparaison. |
| Exclue | 2026 | Été de transition : record de jours de danger, dispositif de l'année non documenté, feux connus seulement par la presse. |
| Après | 2027, 2028, 2029 | Lecture annuelle provisoire ; lecture définitive à trois saisons, dont au moins une avec 20 jours ou plus de niveau 2 dans le Rhône (D-18). |

**Calcul de l'effet :** différence de différences sur Y(S), (Y après − Y avant) dans le Rhône moins la même différence dans le groupe, Y étant calculé par jour de niveau ≥ 2.

**On conclut à un effet attribuable seulement si les cinq conditions sont réunies :**

| # | Condition | Vérification |
|---|---|---|
| 1 | L'écart dépasse le bruit : la différence de différences est supérieure au 95e centile de la différence placebo de 2016-2025. | placebo (3.4) |
| 2 | Tendances parallèles avant : pas de pente significative de l'écart « Rhône moins groupe » sur 2016-2025. | test de Mann-Kendall |
| 3 | Même mesure : même définition, même taille S, même source, même taux de renseignement de la surface ; indicateur T stable. | comparaison des deux périodes |
| 4 | Même contexte : jours de niveau ≥ 2 qui évoluent dans le même sens ; aucune autre règle modifiée dans le groupe. | jours reconstitués ; M-14 |
| 5 | Robustesse : même signe en retirant chacun des trois départements, puis la saison la plus chaude. | trois estimations, plus une |

**On ne conclut pas** si une seule condition manque : on écrit « non attribuable » et on dit ce qu'on peut affirmer, c'est-à-dire une association, avec son intervalle.

**Lien avec le ROI.** Le ROI de O1 n'est nul, dans le scénario central, que pour un effet de 38 % (05_roi.md). C'est aussi, à peu près, le plus petit effet détectable avec les interventions du SDMIS. S'il est assez grand pour être rentable, il sera assez grand pour être attribué ; en dessous de 38 %, la conclusion sera « non attribuable » et le ROI ne pourra pas être confirmé par les données.

## 3.6 Les limites : ce que ce plan ne permet pas de conclure

1. **Rien sur la BDIFF seule.** Sans le fichier d'interventions (M-1), aucun effet n'est attribuable : il faudrait une baisse de cinq fois le niveau de départ.
2. **Pas d'effet modeste.** Un effet réel de 10 à 30 % restera « non attribuable » en trois saisons, même avec M-1.
3. **Pas les feux hors saison.** Le plan ne dit rien des 56 % de feux d'au moins 1 ha qui tombent hors de la fenêtre (O4).
4. **Pas l'effet de chaque composante.** On ne pourra pas séparer patrouilles, guet et prépositionnement : on évalue le dispositif entier.
5. **Pas le traitement réel sans M-13.** Sans le journal des jours réellement renforcés, on évalue la règle annoncée, pas ce qui a été fait.
6. **Une comparabilité imparfaite.** Elle repose sur trois départements ruraux face à un département urbain, et sur l'hypothèse que leurs règles ne changent pas (M-14).
