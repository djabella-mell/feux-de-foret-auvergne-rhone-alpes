# Note de décision · Saison feux 2027

**À :** direction départementale du SDMIS 69 · **De :** groupe G12 (MD5 HETIC) · **Version :** 3, du 10/12/2026 · **Réponse attendue :** 11/12/2026

Cette note répond point par point à la commande du 16/11. Elle n'ajoute aucune donnée : chaque chiffre vient de `kpi/resultats/` (script `kpi/calcul_seance3.py`). Le coût est compté **en jours de renfort** : le coût d'une journée n'a pas été communiqué (M-5). La page « 3 · Nos recommandations » du tableau de bord convertit les jours en euros dès que ce montant est saisi.

**Ce que demande la commande, et ce que nous avons choisi de mesurer.** La direction demande deux arbitrages (où concentrer ses moyens humains et financiers ; à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé), veut savoir comment l'indice se comporte dans le Rhône, dans la région et face au reste de la France, et sur quoi s'appuyer. Elle ne fixe ni cible ni indicateur. Pour rendre ces arbitrages mesurables, nous avons **choisi** : la part des feux de plus d'1 ha partis un jour renforcé (couverture, le bénéfice), toujours lue avec le nombre de jours de renfort (le coût) ; le risque de dépasser l'enveloppe en 2027 ; la part de la forêt située loin des casernes (le « où »). Notre objectif : faire passer la couverture de 17 % à au moins 70 % sur trois saisons, dans une enveloppe de jours votée avant le 31 mai 2027.

---

## 1. La recommandation en une phrase

**Déclencher le dispositif renforcé dès le niveau 2 (modéré) de la Météo des forêts à J+1, dans une enveloppe de jours de niveau 2 votée avant la saison (proposition : 38 jours), avec les règles d'action de la matrice de décision (`docs/matrice_decision.md`).**

## 2. « Le seuil actuel ne nous convient pas » : vos chefs de centre ont tous les deux raison

| Ce qu'ils observent | Ce que disent vingt étés (région, 2006-2025) |
|---|---|
| « L'indice annonce souvent un danger élevé alors qu'aucun feu ne se déclare » | **93 %** des jours de niveau 2 ou plus n'ont aucun feu de plus d'1 ha (4 629 jours-département sur 4 999). Au niveau 3 : **84 %**. |
| « Des feux partent les jours où l'indice est au plus bas » | **29 %** des feux d'été de plus d'1 ha partent un jour de niveau 1 (186 sur 632). Et **56 %** des feux de l'année tombent hors de la saison du bulletin. |

**Lecture.** Les deux constats sont exacts et ne contredisent pas l'indice : il mesure un **danger météorologique**, pas des départs de feu (9 feux sur 10 sont d'origine humaine). Aucun seuil ne supprimera les jours renforcés sans feu ni les feux des jours calmes. Choisir un seuil, c'est donc choisir **combien de jours on accepte de payer pour combien de feux couverts**. C'est ce que mesurent les deux sections suivantes.

## 3. À quel niveau déclencher

| Option | Feux ≥ 1 ha couverts, région (632 feux, 2006-2025) | France, bulletins 2024-2025 (534 feux) | Verdict |
|---|---|---|---|
| Seuil 4 (très élevé) | 0 % | 4 % | **Écartée** : jamais atteint dans le Rhône (371 bulletins). |
| Seuil 3 (élevé) | 17 % | 30 % | **Insuffisante** : laisse passer la majorité des feux. Dans le Rhône : 1 feu sur 40 en vingt ans. |
| **Seuil 2 (modéré)** | **71 %** | **84 %**, pour 18 % des jours | **Retenue.** |
| Seuil 1 (faible) | 100 % par construction | 100 % | **Écartée** : renforcer tout l'été, ce que le budget exclut. |

**Le prix d'un feu couvert**, en jours de renfort (région, 2006-2025) : **128 jours** au niveau 1, **13 jours** au niveau 2, **5 jours** au niveau 3. Le niveau 1 est dix fois plus cher par feu : le renfort raisonnable s'arrête au niveau 2. Dans le Rhône, 11 jours par feu au niveau 2.

## 4. Comment le Rhône se situe

**Dans la région** (20 étés, niveau reconstitué, `s3_departements.csv`) : au seuil 2, la part des feux couverts va de **39 % (Ain) à 90 % (Drôme)** ; le Rhône est à **62 %**, avec 14 jours de niveau 2 par été (11,5 dans le Puy-de-Dôme, 76 dans la Drôme). L'indice discrimine moins bien dans les départements de montagne et du nord de la région, où les feux sont rares et souvent printaniers.

**En France** (`s3_national.csv`) :

| | Rhône | Médiane des départements | Rang du Rhône |
|---|---|---|---|
| Jours de niveau ≥ 2 en 2026 | 83 | 74 | 34e sur 96 |
| Interventions pour feux de végétation par an (2014-2024) | 720 | 411 | 18e sur 95 |
| Feux de la base nationale pour 100 interventions | 0,7 | 1,9 | 71e sur 95 |

**Lecture.** Le danger météo du Rhône est proche de la médiane française ; son activité de lutte est parmi les plus fortes du pays ; mais ses feux sont presque absents de la base nationale. Le Rhône ne peut donc pas se juger sur ses seuls feux déclarés : la règle est calibrée sur la région et devra être vérifiée sur les interventions du SDMIS.

## 5. Combien de jours, donc quel budget

| Rhône, jours de renfort par saison | Été médian | Été chaud (9 sur 10) | Pire été 2006-2025 | 2026 |
|---|---|---|---|---|
| Seuil 3 seul | 0 | 1 | 10 | 14 |
| Seuil 2 sans plafond | 10 | 37 | 38 | **84** |
| Seuil 2, enveloppe de 38 jours de niveau 2 | 10 | 37 | 38 | 52 |

| Enveloppe (jours de niveau 2 par saison) | 0 | 10 | 20 | 30 | 38 | 60 | sans plafond |
|---|---|---|---|---|---|---|---|
| Feux couverts, région | 17 % | 30 % | 42 % | 52 % | 57 % | 69 % | 71 % |
| Feux couverts, Rhône (sur 40) | 1 | 12 | 22 | 23 | 25 | 25 | 25 |

Le niveau 3 est toujours renforcé ; les jours de niveau 2 sont consommés dans l'ordre d'arrivée. Dans le Rhône, 35 des 40 feux datent de 2015 : la ligne du Rhône est un ordre de grandeur.

**Proposition.** Une enveloppe de **38 jours de niveau 2** aurait suffi à chaque saison de 2006 à 2025 ; en 2026, elle aurait plafonné le renfort à 52 jours au lieu de 84 et imposé une décision explicite le 30 juillet. **Budget saisonnier = jours × coût d'une journée (M-5).** Son risque d'être dépassée en 2027 est de 15 % (§ 6 bis) ; pour un risque d'une année sur dix, il faut 48 jours.

## 6 bis. Prévoir : la saison 2027, puis la fin de saison pendant l'été

**Avant la saison : combien de jours payer en 2027 ?** (`kpi/prevision.py`, `s3_prevision_2027.csv`) Nous avons ajusté sur les 68 saisons reconstituées du Rhône (1959-2026) une loi du nombre de jours de niveau ≥ 2 par saison, en prolongeant la hausse observée, puis simulé 20 000 saisons 2027 plausibles. Ce n'est pas une prévision météo : c'est la loi des étés possibles.

| Rhône, saison 2027 | Jours de renfort (niveau ≥ 2) | Jours de niveau 2 seul (l'enveloppe) |
|---|---|---|
| Valeur médiane | 15 | 14 |
| 8 étés sur 10 entre | 1 et 55 | 2 et 48 |
| Risque de dépasser 20 jours | 40 % | 37 % |
| Risque de dépasser 38 jours | **19 %** | **15 %** |
| Risque de dépasser 60 jours | 8 % | 6 % |
| Pour être couvert 9 étés sur 10 | 55 jours | 48 jours |

**Validation.** Chaque saison de 1991 à 2026 a été prévue avec les seules saisons antérieures : la valeur réelle est tombée dans l'intervalle à 80 % **31 fois sur 36 (86 %)**, contre 78 % sans la tendance, d'où le choix du réglage « avec tendance ». Les étés hors intervalle sont les étés extrêmes ; 2026 sort largement. Sans la tendance, le risque de dépasser 38 jours tomberait à 5 % : c'est l'hypothèse qui compte, et elle est affichée dans le tableau de bord. La prévision sera mise à jour en mai 2027 avec les prévisions saisonnières de Météo-France, qui couvriront alors l'été.

**Pendant la saison : à ce rythme, où va-t-on ?** À une date donnée, avec les jours déjà engagés, l'outil prolonge la saison en cours avec chacune des 68 saisons passées, pondérée par la ressemblance de son cumul à la même date. Il donne la fin de saison probable, le risque de franchir l'alerte de 38 jours et la date probable d'épuisement de l'enveloppe. Rejouée sur 1991-2026, la prévision faite au 15 juillet encadre le total réel **30 fois sur 36 (83 %)**, avec une erreur moyenne de **6 jours** (8 pour une règle naïve). Au 15 juillet 2026, elle donnait déjà **6 chances sur 10** de franchir l'alerte.

**Un modèle ferait-il mieux que le niveau pour choisir les jours ?** Une régression logistique sur 11 variables météo de la réanalyse (humidité du sol, humidité de l'air, sécheresse de fond, vent…), entraînée sur 2006-2019 et jugée sur 2020-2025 (210 feux, 12 départements), couvre **88 % des feux au lieu de 80 %** avec le même nombre de jours dans chaque département, ou les mêmes feux avec **12 % de jours en moins**. La variable la plus utile est l'humidité du sol, que le niveau ne voit pas directement. Ce gain reste à confirmer : nous proposons de faire tourner le modèle **en parallèle en 2027, sans décider avec**, et de comparer en octobre.

## 6. Coût, bénéfice et retour sur investissement dans le temps

- **Coût marginal.** Passer du seuil 3 au seuil 2 coûte en moyenne **13 jours de renfort de plus par été** dans le Rhône (10 un été médian, 37 un été chaud) et couvre **53 points de feux en plus** dans la région.
- **Seuil de rentabilité.** Un jour de niveau 2 couvre un feu tous les 11 jours dans le Rhône (13 dans la région). Le renfort au niveau 2 est donc rentable **si un feu couvert évite en moyenne plus que le coût de 11 journées de renfort** (surface, moyens engagés, dégâts). Ce critère se chiffre en euros dès que M-5 est connu, sans autre hypothèse.
- **Calendrier.** Règle votée avant le 31 mai 2027 · premier bilan (jours, couverture) le 15 octobre 2027 · effet sur la gravité des feux mesuré sur trois saisons, en 2029, avec le plan d'attribution (`kpi/03_attribution.md`) et les interventions du SDMIS.

## 7. Où renforcer en priorité

20 communes du Rhône sont boisées à 40 % ou plus **et** à plus de 4 km de la caserne la plus proche (à vol d'oiseau). Elles portent 20 % de la forêt du département, au nord-ouest (Claveisolles, Cenves, Joux, Marchampt, Ranchal, Propières, Chamelet, Saint-Didier-sur-Beaujeu, Rivolet, Vaux-en-Beaujolais…). Ce sont les candidates au prépositionnement les jours de niveau 2. **Hypothèse à valider** : ce repérage repose sur la forêt et la distance, pas sur des feux observés ; les interventions du SDMIS (M-1) et des temps de trajet réels le confirmeront.

## 8. Ce que nous demandons à la direction

| À décider | Avant |
|---|---|
| Adopter le niveau 2 à J+1 comme déclencheur | 31 mai 2027 |
| Voter une enveloppe de jours de niveau 2 (proposition : 38, risque de dépassement 15 % ; 48 pour un risque d'une année sur dix) et la matrice de décision | 31 mai 2027 |
| Prépositionner en priorité au nord-ouest les jours de niveau 2 | saison 2027 |

| À nous transmettre | Ce que cela débloque |
|---|---|
| M-6 · Seuil appliqué aujourd'hui | S'il s'agit déjà du niveau 2, la décision porte seulement sur l'enveloppe |
| M-5 · Coût d'une journée de renfort, enveloppe 2027 | Le budget et le seuil de rentabilité en euros |
| M-1, M-2 · Interventions « feux de végétation » 2015-2026 | La couverture mesurée dans le Rhône, et la validation du « où » |
| M-13 · Journal des jours renforcés en 2027 | Le bilan de saison et la mesure de l'effet |
