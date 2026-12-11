# Plan d'attribution de la recommandation

Groupe G12 · MD5 HETIC · 07/12/2026
Ce fichier écrit le **plan** d'attribution, pas son résultat : aucune action n'a eu lieu, la saison 2027 n'a pas commencé. Il dit ce qu'il faudrait observer pour confirmer l'effet de la recommandation, et il sera repris en séance 4 pour le retour sur investissement.
Les chiffres viennent de `kpi/calcul_seance3.py` (tables `kpi/resultats/s3_comparabilite.csv`, `s3_placebo.csv`, `s3_emd.csv`, `s3_puissance_hypothetique.csv`).

---

## 1. Ce qu'on veut attribuer

**Recommandation évaluée.** Déclencher le dispositif renforcé « feux de forêt » du SDMIS 69 dès le niveau 2 de la Météo des forêts (prévision J+1), pour la saison 2027, avec une enveloppe de jours dimensionnée sur la distribution des étés (`02_fiches_indicateurs.md`, § 4.1).

**Chaîne causale supposée.**

```
jour de niveau ≥ 2  →  patrouilles, guet, prépositionnement  →  détection et attaque plus précoces
                    →  moins de feux qui dépassent une taille S  →  moins de surface brûlée
```

**Ce que la couverture C(s) ne prouve pas.** C(s) et R(s) mesurent si le renfort tombe les bons jours (adéquation). Ils ne disent pas si le renfort **change** quelque chose : un feu survenu un jour renforcé n'est pas un feu évité. L'attribution porte donc sur un autre résultat, en aval.

**Résultat à attribuer (primaire).** Y = part des feux de végétation d'un jour de niveau ≥ 2 qui dépassent une taille S, dans le Rhône. S est fixée **avant la saison** à partir de l'historique du SDMIS, de sorte qu'entre 10 et 30 % des feux la dépassent (sinon l'effectif est trop faible, § 5).
**Résultat secondaire (public).** R(2), feux ≥ 1 ha par jour de niveau ≥ 2, calculable aujourd'hui sur la BDIFF. Il sert de contrôle et de témoin de cohérence, pas de preuve (§ 5).

**Données dont on a besoin et qui n'existent pas encore.**

| Réf. | Donnée | Pourquoi |
|---|---|---|
| M-1, M-2 | interventions « feux de végétation » 2015-2026 du SDMIS, avec surface et heure | mesurer Y ; estimer son bruit sur l'historique |
| **M-13 (nouvelle)** | **journal des jours renforcés en 2027** (date, niveau, moyens engagés) | sans lui, on ne sait pas quels jours sont « traités » ; un jour de niveau 2 non renforcé fausserait tout |
| **M-14 (nouvelle)** | le même extrait pour les trois départements du groupe de comparaison (§ 3), ou à défaut leurs statistiques de feux avec surface | « même mesure, même source » (§ 2) |

---

## 2. Trois explications concurrentes, et comment on les écarte

Si Y baisse dans le Rhône en 2027, trois explications sont possibles.

| Explication | Exemple | Comment on la neutralise |
|---|---|---|
| **L'action a marché** | le renfort au niveau 2 a permis d'arrêter des feux plus tôt | c'est l'hypothèse à tester |
| **Le contexte a changé** | 2027 est plus humide ; moins de jours de danger | on mesure Y **par jour de niveau ≥ 2**, donc à météo comparable ; le groupe de comparaison vit le même été ; l'IFM reconstitué fournit les jours de danger de chaque département |
| **La mesure a changé** | le SDMIS déclare plus de petits feux, ou arrondit les surfaces ; la BDIFF se remplit mieux | même définition, même taille S, même source avant et après (§ 3, condition 3) ; contrôle par un tiers : détections satellitaires NASA FIRMS, alertes reçues au CODIS |

Le premier risque est le troisième. La BDIFF ne contient que 0,7 % des interventions de végétation du Rhône. Si le SDMIS se mettait à la remplir, Y bougerait sans qu'aucun feu n'ait changé.

---

## 3. Le groupe de comparaison

Effet attribuable = baisse de Y dans le Rhône − baisse de Y dans les territoires comparables.

### 3.1 Critères, fixés avant de regarder un résultat

Un département est comparable au Rhône si les cinq conditions sont réunies. Les cinq portent sur le climat, le couvert, l'histoire des feux et la manière de déclarer : jamais sur un résultat de 2027.

| # | Critère | Seuil | Pourquoi |
|---|---|---|---|
| 1 | même météo : corrélation annuelle du nombre de jours de niveau 2 (2006-2025) | ≥ 0,70 | mêmes étés chauds et mêmes étés froids |
| 2 | même niveau de risque : IFM moyen d'été rapporté à celui du Rhône | de 0,75 à 1,33 | « même niveau de risque météo » |
| 3 | même couvert : taux de boisement rapporté à celui du Rhône | de 0,5 à 2 | « même type de couvert » |
| 4 | histoire proche : corrélation de rang des feux ≥ 1 ha par été | ≥ 0,30 | « tendances historiques proches » |
| 5 | même manière de déclarer : part des interventions de végétation retrouvée dans la BDIFF, rapportée à celle du Rhône | de 0,5 à 2 | « même mesure » |

Le critère 5 a été ajouté après un premier passage sur les quatre premiers, **avant tout résultat d'effet** : le groupe retenu au premier passage comptait la Haute-Loire, qui déclare six fois plus de feux à la BDIFF que le Rhône. Un tel écart est une différence de mesure, pas de risque (journal D-14).

### 3.2 Test sur l'historique

| Département | Corrélation météo | IFM / Rhône | Boisement / Rhône | Corrélation feux | Déclaration / Rhône | Comparable |
|---|---|---|---|---|---|---|
| **Allier (03)** | 0,75 | 1,24 | 0,79 | 0,48 | 0,88 | **oui** |
| **Loire (42)** | 0,94 | 1,20 | 1,17 | 0,49 | 0,54 | **oui** |
| **Puy-de-Dôme (63)** | 0,77 | 1,15 | 1,42 | 0,52 | 1,84 | **oui** |
| Haute-Loire (43) | 0,76 | 0,95 | 1,65 | 0,47 | **6,28** | non : déclaration |
| Ain (01) | 0,83 | **0,62** | 1,38 | **0,09** | 0,51 | non : risque et feux |
| Savoie (73) | 0,80 | **0,63** | 1,39 | **0,09** | 1,60 | non : risque et feux |
| Haute-Savoie (74) | 0,80 | **0,32** | 1,66 | **-0,19** | **4,65** | non |
| Isère (38) | 0,75 | 0,80 | 1,54 | **-0,16** | **10,0** | non |
| Cantal (15) | 0,78 | 0,78 | 1,20 | **0,19** | **21,3** | non |
| Ardèche (07) | **0,63** | 1,04 | **2,25** | 0,30 | **21,2** | non |
| Drôme (26) | **0,31** | 1,27 | **2,04** | **0,17** | **3,76** | non |

**Groupe retenu : Allier, Loire, Puy-de-Dôme.** Les valeurs en gras sont celles qui excluent le département.

**Limites écrites.**
- Le Rhône est urbain (1,9 million d'habitants, boisement de 26 %) : aucun département du groupe ne lui ressemble par la population. Le critère porte sur le risque et le couvert, pas sur l'enjeu.
- Trois départements, c'est peu. On refera l'estimation en retirant chacun d'eux (condition 5, § 4).
- Hypothèse non vérifiée : **ces trois SDIS ne modifient pas leur règle en 2027**. À demander (M-14).

---

## 4. Période et règle de lecture

**Période.**

| Période | Saisons | Justification |
|---|---|---|
| **Avant** | **2016 à 2025** (dix étés) | assez longue pour tester les tendances parallèles (au moins huit étés), assez récente pour que la tendance des jours de danger (+13 jours-département par été) n'écrase pas la comparaison |
| **Exclue** | **2026** | été de transition : record de jours de danger, dispositif de l'année non documenté, feux connus par la presse seulement |
| **Après** | **2027, 2028, 2029** | lecture annuelle provisoire ; lecture définitive à trois saisons, dont au moins une avec 20 jours ou plus de niveau 2 dans le Rhône (sinon l'effet n'a eu aucune occasion de se produire) |

Le groupe et la période sont figés par ce fichier, avant la saison (journal D-14, D-18).

**Règle de lecture.** Un effet n'est dit **attribuable** que si les cinq conditions sont vraies.

| # | Condition | Comment on la vérifie |
|---|---|---|
| 1 | **L'écart dépasse le bruit** : la différence de différences est supérieure, en valeur absolue, au 95ᵉ centile de la différence de différences « placebo » de 2016-2025 | § 5 |
| 2 | **Tendances parallèles avant** : l'écart Rhône moins groupe n'a pas de pente significative sur 2016-2025 | test de Mann-Kendall sur l'écart |
| 3 | **Même mesure** : définition, taille S, source et taux de renseignement de la surface inchangés dans le Rhône et dans le groupe ; l'indicateur de contrôle (rapport entre détections FIRMS et interventions) ne bouge pas de plus de son bruit | comparaison des deux périodes |
| 4 | **Même contexte** : les jours de niveau ≥ 2 du Rhône et du groupe évoluent dans le même sens (corrélation maintenue) ; aucune autre règle n'a changé dans le groupe | jours reconstitués par département ; question M-14 |
| 5 | **Robustesse** : le signe est le même en retirant chacun des trois départements, et en retirant la saison la plus chaude | trois estimations, plus une |

Sinon, on écrit « **non attribuable** », et on dit ce qu'on peut affirmer : une association, avec son intervalle.

Piste complémentaire, non retenue comme preuve : le renfort se déclenche à un seuil précis du niveau publié. Comparer les jours juste au-dessus et juste en dessous du seuil donnerait une estimation locale sans groupe de comparaison, mais avec des effectifs encore plus faibles.

---

## 5. Ce qu'on peut déjà vérifier : le bruit de l'attribution

On rejoue la comparaison **sur le passé, là où aucune action n'a eu lieu** (différence de différences « placebo »). Pour chaque année t de 2009 à 2025, on compare la variation de R(2) du Rhône entre deux périodes de deux étés à celle du groupe. Si l'écart placebo est souvent grand, un effet de même taille ne prouve rien.

![Écart placebo Rhône moins groupe](resultats/s3_placebo.png)

| Grandeur | Valeur |
|---|---|
| Écart-type de l'écart placebo | 0,28 feu par jour |
| 95ᵉ centile de sa valeur absolue | 0,46 |
| Niveau de R(2) dans le Rhône (20 étés) | 0,09 |
| Rapport | **5 fois le niveau** |

Les valeurs extrêmes viennent de 2015, où le Rhône compte 35 feux de plus d'1 ha. Le résultat tient en retirant chacun des trois départements (écart-type de 0,24 à 0,29).

**Lecture.** Sur la BDIFF, une baisse de R(2) dans le Rhône n'est pas détectable : il faudrait qu'elle dépasse cinq fois le niveau de départ. Il y a 15 étés sur 20 sans feu de plus d'1 ha dans le Rhône. **Le résultat secondaire public ne peut donc pas porter la preuve.**

**Avec les interventions du SDMIS (hypothèse).** Le Rhône compte en moyenne 720 interventions de végétation par an (DGSCGC, 2014-2024). Si elles se répartissaient comme les jours de niveau ≥ 2 (14 jours sur 120 en moyenne, borne basse : elles se concentrent en réalité sur les jours de danger), on aurait environ 250 feux par bras sur trois saisons.

| Part de base p₀ des feux au-dessus de S | Différence détectable (5 %, puissance 80 %) | Soit, en relatif |
|---|---|---|
| 5 % | 5,4 points | 109 % : indétectable |
| 10 % | 7,5 points | 75 % |
| 20 % | 10,0 points | 50 % |
| 30 % | 11,4 points | 38 % |

Même avec des données d'intervention, seul un effet **d'au moins 40 à 50 %** serait attribuable en trois saisons. Un effet plus modeste (10 à 30 %) ne le serait pas : on lirait « non attribuable » sans que le dispositif soit inefficace. Cette incertitude doit entrer dans le calcul du retour sur investissement de la séance 4, en fourchette et non en valeur unique.

---

## 6. Ce qui se vérifie, ce qui se conçoit

| Se vérifie aujourd'hui | Résultat |
|---|---|
| Chaque terme est calculable | oui pour C, R, J sur la région ; pas pour Y (pas de surface par intervention) |
| Situation de référence | oui, `02_fiches_indicateurs.md` |
| Bruit estimé sur l'historique | oui : bruit des indicateurs (fiches) et bruit d'attribution (§ 5) |
| Comparabilité du groupe sur l'historique | oui, § 3 |
| **Se conçoit** | **Statut** |
| Plan de mesure une fois déployé | M-13, jours renforcés ; suivi quotidien du compteur de J(2) |
| Plan d'attribution | ce fichier : groupe, période, règle de lecture |
| Résultat de l'attribution | **non écrit : aucune action n'a eu lieu** |
