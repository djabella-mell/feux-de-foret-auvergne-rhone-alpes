# 1. Diagnostic et objectifs (S1)

Les sources des chiffres sont abrégées entre crochets : la liste est dans le [README](README.md). Les termes sont définis dans le [glossaire](glossaire.md).

## 1.1 La décision à éclairer

| Composante | Notre cas | Statut |
|---|---|---|
| Décideur | Le directeur départemental du SDMIS 69, commanditaire. | établi (commande) |
| Décision | Fixer le niveau J+1 de la Météo des forêts à partir duquel le dispositif renforcé est déclenché pour la journée. Fixer aussi où concentrer les moyens. | établi (commande) |
| Options | Seuil 2, 3 ou 4. Le seuil 4 n'a jamais été atteint dans le Rhône en 2024-2026 [MdF] : cette option revient à ne jamais déclencher. | établi (analyse) |
| Périmètre | Le 69 : 266 communes, 86 060 ha de forêt (26 %) [BD Forêt]. La règle est calibrée sur la région (D-03). | établi |
| Horizon | Réponse le 11/12/2026 ; règle arrêtée avant les premiers bulletins 2027 (fin mai) ; bilan en octobre 2027, puis sur trois saisons. | établi (commande, D-18) |

## 1.2 Les quatre niveaux

| Niveau | Notre cas | Statut et pièce |
|---|---|---|
| **Stratégie** : que veut faire l'organisation ? | Concentrer les moyens humains et financiers là et quand les feux deviennent graves, au lieu de renforcer partout. | **Établi.** La commande demande « où concentrer les moyens humains et financiers pour lutter contre les départs de feu ». |
| **Enjeu** : qu'est-ce qui bloque ? qui contraint ? | (1) Le budget ne permet pas de renforcer tout le département tout l'été. (2) Les renforts extérieurs manquent : 171 sapeurs-pompiers du Rhône envoyés dans 10 départements en 2026. (3) La base nationale ne voit que 0,7 % des interventions de végétation du Rhône. (4) La disponibilité des volontaires et de leurs employeurs limite la durée d'un renfort. | (1) **établi** (commande) ; (2) **établi** [presse] ; (3) **établi** [DGSCGC × BDIFF] ; (4) **supposé** (non documenté par le SDMIS). |
| **Objectif** : quel résultat vise-t-on ? | Que les jours renforcés soient ceux où partent les feux significatifs, avec un nombre de jours que le budget peut payer. | **Supposé.** La commande ne fixe pas de critère de succès (moins de départs ? moins d'hectares ?). C'est notre lecture, à faire valider. |
| **Action** : que décide-t-on ? | Déclencher le dispositif renforcé dès le niveau 2 (J+1), dans une enveloppe de jours dimensionnée sur la distribution des étés. | Le principe d'un seuil est **établi** (commande). Le choix du niveau 2 est **établi** par notre analyse (fiche C). |

## 1.3 L'hypothèse stratégique

**Hypothèse H1 : renforcer à partir du niveau 2 couvre la majorité des feux significatifs pour une petite partie de la saison.**

- **La pièce qui la fonde.** Sur les six feux notables de 2026 dans le Rhône, trois sont partis un jour « élevé », trois un jour « modéré » et aucun un jour « faible » [presse × MdF]. Sur 2024-2025, le seuil 2 couvre 38 des 47 feux de plus d'1 ha de la région [S3, contrôle].
- **Ce qui la confirmerait :** C(2) d'au moins 2/3 sur vingt étés, et J(2) inférieur au quart des jours de saison.
- **Ce qui l'infirmerait :** C(2) inférieure à 50 %, ou J(2) supérieur à la moitié des jours de saison.
- **Verdict :**
  - À l'échelle régionale, **confirmée** : C(2) = 70,6 % (intervalle de Wilson : 66,9 à 74,0 %, 446 feux sur 632), pour environ un jour sur six [S3].
  - Dans le Rhône seul, **les données ne permettent pas de trancher** : 40 feux en vingt étés, C(2) = 62,5 % (47 à 76 %), et une BDIFF qui ne contient que 0,7 % des interventions. Limite notée : la confirmation dans le Rhône dépend du fichier M-1.

**Hypothèse du commanditaire (H0) : « 2027 comptera autant de feux de forêt que l'été 2026, voire davantage ».**

- **La pièce qui la fonde :** la commande, et la saison 2026 (606 feux de végétation de fin mai au 15 juillet, contre 424 sur toute la saison 2025) [presse].
- **Ce qui la confirmerait :** une tendance significative du nombre de feux ou des jours de danger.
- **Verdict : les données ne permettent pas de trancher.** Le nombre de jours de danger augmente (p = 0,03 ; +13 jours-département par été) mais le nombre de feux d'au moins 1 ha n'a pas de tendance (p = 0,40) [S3]. 2026 sort de toute la distribution connue : un seul été, ce n'est pas une tendance. Limite : on ne prévoit pas un été, on dimensionne une enveloppe (fiche J).

## 1.4 Les limites du diagnostic

1. **Mesure des feux dans le Rhône.** La BDIFF sous-déclare massivement (0,7 %). Toute conclusion sur le Rhône est une transposition de la région.
2. **Niveau d'avant 2024.** C'est un proxy, qui sous-estime C(2) d'environ 10 points sur 2024-2025 [S3].
3. **Seuil actuel inconnu (M-6).** La valeur de départ de O1 suppose que le SDMIS déclenche aujourd'hui au niveau 3.
4. **Feu significatif.** La valeur de 1 ha est provisoire (D-08).
5. **Une partie de l'année n'est pas couverte.** 56 % des feux d'au moins 1 ha de la région tombent hors de la fenêtre du bulletin [S3] : la règle ne couvre qu'une partie de l'année.
6. **Des feux qui ne sont pas des feux de forêt.** Une partie des feux du Rhône touche des chaumes et des broussailles, que la carte de danger forestier décrit mal (**supposé** d'après la presse 2026).

## 1.5 Les objectifs

Doublons fusionnés (D-24) :
- « réduire la surface brûlée » est rattaché à O1 et à l'indicateur Y ;
- « mieux couvrir la fin de saison » est fusionné dans O4 ;
- « éviter les jours inutiles » est fusionné dans O2.

### O1 — Couvrir les feux significatifs (Q2)

- **Question :** Q2 — à quel niveau de la Météo des forêts les feux significatifs se produisent-ils réellement ?
- **Décision éclairée :** choisir le seuil (2 ou 3).
- **Action** (pas un objectif) : déclencher le dispositif renforcé dès le niveau 2.
- **Objectif** (non SMART) : que la plupart des feux significatifs partent un jour renforcé.
- **Constat dans les données :** sur vingt étés (2006-2025, région), 71 % des feux de plus d'1 ha sont partis un jour de niveau 2 ou plus, contre 17 % un jour de niveau 3 ou plus, alors que les jours de niveau 2 ou plus ne représentent qu'environ un jour de saison sur six [S3].
- **Objectif SMART :** sur les feux de plus d'1 ha de la saison (4 juin au 1er octobre) dans le territoire du SDMIS (*spécifique*), déclencher patrouilles, guet et prépositionnement dès que la Météo des forêts annonce le niveau 2 pour le lendemain (*réaliste* : le bulletin est publié chaque veille à 16 h 50, sans investissement) ferait passer la part de ces feux survenus un jour renforcé de **17 % à au moins 70 %** (*mesurable*, indicateur C). Nous visons 70 % et non les 71 % observés, parce que la règle est calibrée sur la région et que le Rhône seul donne 62,5 % (47 à 76 %) : la cible est placée sous la valeur régionale, dans l'intervalle du Rhône. Lecture sur les **saisons 2027 à 2029 cumulées** (*temporel*), car sur un seul été la couverture passe sous 70 % onze fois sur vingt. Taille et fenêtre restent figées (D-08, D-10).
- **Valeur de départ :** a = 17,4 % (14,6 à 20,6 %), 110 feux sur 632, mesurée sur `data/marts/` [S3]. **Supposé :** le seuil actuel est le niveau 3 (M-6).
- **Indicateur principal :** C(s). L'écart visé (+53 points) dépasse le bruit (29 points) : voir la fiche C.

### O2 — Tenir l'enveloppe de jours (Q2)

- **Question :** Q2.
- **Décision éclairée :** poursuivre au niveau 2 ou relever le seuil en cours de saison.
- **Action :** compter chaque matin les jours de niveau 2 ou plus déjà renforcés.
- **Objectif :** ne pas dépasser le budget de jours.
- **Constat dans les données :** le même seuil 2 a représenté 10 jours de renfort dans le Rhône en 2024, 29 en 2025 et 83 en 2026 [MdF] ; sur vingt étés, le nombre de jours de danger varie de 35 jours d'un été à l'autre, plus que l'écart entre les seuils 2 et 3 (+13 jours en moyenne) [S3].
- **Objectif SMART :** sur les jours de niveau 2 ou plus de la saison 2027 dans le Rhône (*spécifique*), compter chaque matin les jours déjà renforcés et faire réexaminer la règle par le directeur au 39e jour (*réaliste* : un compteur et une décision, sans moyen nouveau) pour tenir le renfort sous **38 jours** dans un été chaud, au lieu d'une référence de 13 jours (médiane des cinq derniers étés) (*mesurable*, indicateur J). Le seuil de 38 jours correspond au maximum observé sur vingt étés (2015 et 2022) : au-delà, l'été sort de la distribution connue, comme 2026. Une seconde enveloppe d'environ 85 jours est décidée avant la saison pour ce cas. Échéance : **la saison 2027, du 4 juin au 1er octobre** (*temporel*).
- **Valeur de départ :** 13 jours (médiane des cinq étés précédents, Rhône, seuil 2) [S3]. Le coût en euros n'est pas mesuré (M-5).
- **Indicateur principal :** J(s). Il n'y a pas d'écart visé : c'est une contrainte (D-17).

### O3 — Concentrer les moyens là où les feux deviennent graves (Q1)

- **Question :** Q1 — où les feux deviennent-ils graves, et est-ce toujours au même endroit ?
- **Décision éclairée :** le zonage du prépositionnement et des investissements.
- **Action :** prépositionner les groupes dans les communes boisées éloignées des casernes.
- **Objectif :** réduire le délai d'arrivée sur les feux en zone boisée.
- **Objectif SMART :** avant la saison 2028, réduire de X minutes le délai médian d'arrivée sur les feux des communes boisées situées à plus de 3,6 km d'une caserne, les jours de niveau 2 ou plus.
- **Valeur de départ : non mesurée.** Il manque le point d'éclosion (absent de la BDIFF), les temps de trajet réels (M-9) et les effectifs par caserne (M-10). X n'est pas fixé : on ne fixe pas de seuil sans valeur de départ. Seule la distance à vol d'oiseau est connue : 3,6 km en médiane pour les communes boisées éloignées, contre 2,0 km [casernes × BD Forêt].
- **Statut :** reporté (D-25).

### O4 — Couvrir les feux hors de la fenêtre du bulletin (Q3)

- **Question :** Q3 — les feux des jours à indice bas, ou sans bulletin, ont-ils un profil qu'un autre signal aurait vu venir ?
- **Décision éclairée :** créer ou non un déclencheur complémentaire hors saison (février à avril, fin septembre).
- **Action :** déclencher hors saison quand l'IFM reconstitué dépasse le seuil du niveau 2.
- **Objectif :** ne plus laisser hors dispositif la majorité des feux de l'année.
- **Objectif SMART :** d'ici la saison 2028, disposer d'une règle hors saison qui couvre au moins Y % des feux d'au moins 1 ha survenus hors fenêtre, pour au plus Z jours par an.
- **Valeur de départ :** 0 % des feux hors fenêtre couverts (**supposé** : aucun dispositif hors saison n'est documenté). La part de feux hors fenêtre est de 56 % [S3]. La couverture qu'apporterait l'IFM hors saison **n'est pas mesurée**, donc Y et Z ne sont pas fixés.
- **Statut :** reporté à 2028 (D-25).

### O5 — Vérifier que la règle régionale vaut pour le Rhône (Q4)

- **Question :** Q4 — à danger égal, le Rhône brûle-t-il plus que ses voisins, et en même temps qu'eux ?
- **Décision éclairée :** garder le seuil régional ou fixer un seuil propre au Rhône, et dimensionner une réserve propre.
- **Action :** recalculer C(2) sur les interventions du SDMIS.
- **Objectif :** savoir si le seuil calibré sur la région protège autant dans le Rhône.
- **Objectif SMART :** avant le 31 mars 2027, établir si C(2) calculée sur les interventions du SDMIS de 2016-2025 s'écarte de la valeur régionale de plus que son intervalle de confiance.
- **Valeur de départ :** 62,5 % (47 à 76 %) sur la BDIFF [S3], non représentative à 0,7 % de déclaration. La valeur sur les interventions **n'est pas mesurée** (M-1).
- **Statut :** reporté, donnée manquante (D-25).

Le classement de ces cinq objectifs est dans [04_classement.md](04_classement.md).
