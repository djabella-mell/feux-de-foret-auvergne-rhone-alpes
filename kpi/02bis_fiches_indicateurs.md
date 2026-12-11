# 2. Fiches d'indicateurs et jeu v0 (S2), référence, bruit et seuils d'alerte (S3)

Ce fichier est la **seule** version des fiches. Il remplace les fiches de l'atelier 1 (D-29). Les sources entre crochets sont listées dans le [README](README.md) ; les termes sont définis dans le [glossaire](glossaire.md).

Notations communes : **s** = seuil (niveau J+1) ; **F(s)** = feux significatifs survenus un jour cible de niveau J+1 ≥ s ; **F saison** = feux significatifs de la fenêtre de saison qui ont un niveau ; **J(s)** = jours de renforcement.

## 2.1 Le jeu d'indicateurs v0 et le rôle de chacun

Questions de décision :
- **DQ1** : quel seuil retenir pour 2027 ? (O1, Q2)
- **DQ2** : faut-il réexaminer l'enveloppe en cours de saison ? (O2, Q2)

Questions GQM (renommées G1 à G3, D-22) :
- **G1** : quelle part des feux le dispositif couvre-t-il ?
- **G2** : combien de jours coûte-t-il ?
- **G3** : combien de feux couvre un jour, et la règle vaut-elle pour le Rhône ?

| Indicateur | Rôle | Question | Décision qu'il sert |
|---|---|---|---|
| **C(s)** couverture | **KPI principal de DQ1** (D-21) | G1, Q2 | choisir le seuil |
| **J(s)** jours de renforcement | **KPI principal de DQ2**, et contrepoids de C | G2, Q2 | poursuivre ou relever le seuil en saison |
| **R(s)** rendement | KPI secondaire (arbitrage, sans cible) | G3, Q2 | comparer la productivité d'un jour selon le seuil |
| **Y(S)** feux qui dépassent la taille S | KPI secondaire (bénéfice, attribution) (D-23) | Q2, ROI | savoir si le renfort change la gravité des feux |
| **T** rapport détections FIRMS ÷ feux déclarés | Garde-fou de C et de Y | — | suspecter un changement de mesure |
| **H** part des feux significatifs hors saison | Contexte | Q3, O4 | dire s'il faut une règle hors saison |
| **P(s)** précision | Contexte (décomposition de R) | G2 | repérer une lassitude due aux renforts « sans feu » |

**Indicateurs écartés** (test du doublement : « si la valeur double, qui fait quoi différemment ? ») :

| Indicateur écarté | Raison |
|---|---|
| Nombre de feux par an dans le 69 | Il dépend de la météo et de la déclaration (0,7 %). S'il double, personne ne change de seuil. |
| Surface brûlée par an dans le 69 | Elle est tirée par une année : 41 des 62 feux du Rhône en 2006-2025 datent de 2015 [BDIFF]. Elle ne guide pas le seuil. La surface sert seulement de bénéfice dans le ROI, à travers Y. |
| Surface moyenne par feu | Tirée par un seul grand feu ; personne ne change de seuil pour elle. |
| Niveau J+1 moyen de la saison | Un niveau ordinal ne se moyenne pas, et aucune action n'en découle. |
| Feux d'au moins 1 ha pour 100 000 ha boisés | Il passe le test, mais il ne sert que la question Q4, reportée avec O5. Il n'est pas calculé dans ce dossier (D-26). |

## 2.2 Fiche C(s) — Couverture des feux significatifs

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | G1 et Q2 ; objectif O1. |
| 2. Formule | C(s) = F(s) ÷ F saison. Numérateur : feux significatifs dont le jour cible a un niveau J+1 ≥ s. Dénominateur : feux significatifs de la fenêtre de saison ayant un niveau. Unité : %, toujours publié avec son effectif (x feux sur n). |
| 3. Paramètres | **Taille du feu significatif.** De « tous » à 10 ha, C(2) passe de 65,4 à 79,5 % et la cible b de 70 à environ 77 % ; mais le seuil 2 couvre toujours 3,4 à 4,8 fois plus de feux que le seuil 3, donc la décision ne change pas [S3]. **Échéance J+1 ou J+2.** Avec J+2, C(2) baisse (74,5 % contre 80,9 % sur 2024-2025) et la décision ne change pas. **Échelle.** France ou région : la décision ne change pas. **Fenêtre de saison.** Elle change F saison ; elle est figée (D-10). **Proxy d'avant 2024.** Il baisse C d'environ 10 points (contrôle ci-dessous). |
| 4. Périmètre, période, granularité, fréquence | Région (calibrage) et 69 (cumulé seulement, D-13) ; saisons 2006-2025, puis 2027-2029 ; département × jour ; bilan annuel en octobre, lecture de l'objectif sur trois saisons cumulées. |
| 5. Source et champs | BDIFF [BDIFF] : `Année`, `Numéro`, `Département`, `Date de première alerte`, `Surface parcourue (m2)`. Météo des forêts [MdF] : `date`, `num_dep`, `niveau_j1`. Avant 2024 : `fct_feux_ifm.eq_niveau2`, `eq_niveau3` (IFM SAFRAN [SAFRAN]). Lu dans `data/marts/` par `calcul_seance3.py` [S3]. |
| 6. Lignes utilisables | 100 % des 52 810 feux ont une date et une surface ; 52 798 feux sont rattachés à une commune du COG 2026 (99,98 %) ; le niveau est renseigné sur 100 % des jours de la fenêtre (IFM sans jour manquant, bulletins complets). Les feux hors fenêtre (56 % des feux d'au moins 1 ha de la région) ne sont pas dans la formule : ils sont publiés à part (indicateur H). |
| 7. Proxy et biais | (a) « Feu d'au moins 1 ha » remplace « feu qui justifie le renfort », que la commande ne définit pas. Biais : un feu de 0,8 ha qui a mobilisé beaucoup de moyens est ignoré ; le sens n'est pas connu. (b) Niveau reconstitué avant 2024 : **sous-estimation** de C(2), de 70,2 % contre 80,9 % au bulletin sur 2024-2025 [S3]. (c) BDIFF dans le Rhône : sous-déclaration, sens inconnu sur C. |
| 8. Décision éclairée | Si C(2) dépasse nettement C(3) au-delà du bruit, on retient le seuil 2. Si C(2) passe sous le seuil d'alerte, on revoit le seuil avant la saison suivante. |
| 9. Propriétaire | Calcul : responsable pipeline et modèle (G12), puis le CODIS. Relecture : chef du groupement Opérations du SDMIS. |

**RACER**

| Critère | Jugement |
|---|---|
| Relevant | Il répond directement à « quel seuil couvre les feux » (DQ1). |
| Accepted | Il est lisible par un directeur (« x feux sur 100 ») ; reste à faire valider la taille de 1 ha (D-08). |
| Credible | Il repose sur 632 feux et vingt étés, avec un intervalle publié ; il est faible dans le Rhône seul (40 feux). |
| Easy | Il se calcule à partir de données ouvertes, par un script commité. |
| Robust | La décision résiste à la taille, à l'échéance et à l'échelle (paramètres) ; une valeur annuelle n'est pas robuste, d'où la lecture sur trois saisons. |

C est **finalisé** à l'échelle régionale. Dans le Rhône, il est **approximé** par la région en attendant M-1 (D-26).

**Détournement, garde-fou, risque résiduel**

- **Détournement.** Un service qui saisit les surfaces pourrait arrondir sous 1 ha un feu survenu un jour non renforcé, ou au-dessus un feu d'un jour renforcé. C monterait sans aucun changement sur le terrain.
- **Garde-fou.** Une règle fixée à l'avance : taille et fenêtre figées avant la saison (D-08, D-10). S'y ajoute un contrôle par un tiers, l'indicateur T (détections FIRMS, alertes reçues au CODIS), qui ne mesure pas la couverture.
- **Risque résiduel.** FIRMS manque les petits feux rapides : un arrondi sur des feux de 0,5 à 2 ha reste invisible.

**Référence, bruit, seuil d'alerte (S3)**

| Élément | Valeur |
|---|---|
| Référence | Région : C(2) = 68,6 % (médiane 2006-2024, même fenêtre). Choisie avant de lire 2025 (D-11). Pas de tendance : 61, 72, 60 et 80 % par blocs de cinq étés, p = 0,24 [S3]. |
| Historique retenu | 2006-2024, soit vingt étés sans tendance (règle D-11). On ne compare que les étés de 10 feux ou plus (D-13). |
| Bruit | Jusqu'à 29 points d'un été à l'autre ; écart-type de 16 points [S3]. |
| Seuil d'alerte | Vigilance sous 53 % ; alerte sous 40 %, sur une saison de 10 feux ou plus (D-16). |
| Action liée | Vigilance : vérifier d'abord la mesure (indicateur T). Alerte : revoir le seuil avant la saison suivante. |
| Valeur la plus récente | 75 % en 2025 (27 feux sur 36) : dans le bruit. |
| Contrôle du proxy (2024-2025, région) | 545 jours-département de niveau ≥ 2 reconstitués contre 510 au bulletin (+7 %) ; C(2) de 70,2 % contre 80,9 % [S3]. |

**Objectif O1 : la valeur de départ mesurée et l'écart comparé au bruit**

| Grandeur | 20 étés reconstitués | Bulletins 2024-2025 |
|---|---|---|
| a = C(3) | 17,4 % (14,6 à 20,6), 110 feux sur 632 | 10,6 %, 5 feux sur 47 |
| b = C(2) | 70,6 % (66,9 à 74,0), 446 feux sur 632 | 80,9 %, 38 feux sur 47 |
| Écart | **+53 points** | +70 points |

L'écart visé dépasse le bruit : il vaut 1,8 fois la plus forte variation fiable (29 points) et 3,2 écarts-types. Le calcul est dans `calcul_seance3.py` et lit `data/marts/` [S3].

## 2.3 Fiche J(s) — Jours de renforcement

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | G2 et Q2 ; objectif O2 ; KPI principal de DQ2. |
| 2. Formule | J(s) = nombre de jours cibles de la saison où `niveau_j1` ≥ s pour le 69. Pour la région : la somme sur les 12 départements, en jours-département. Unité : jours par saison. |
| 3. Paramètres | **Seuil s.** C'est le levier : de s = 3 à s = 2, environ +13 jours dans un été ordinaire, +25 en 2025, +72 en 2026 [MdF]. **Climat.** Il fait varier J(2) de 35 jours d'un été à l'autre, plus que le seuil lui-même. **Fenêtre.** Figée (D-10). **Proxy d'avant 2024.** Jusqu'à 8 jours d'écart par été dans le Rhône. |
| 4. Périmètre, période, granularité, fréquence | 69 ; 2006-2026, puis 2027-2029 ; jour ; compté **chaque matin** en saison, bilan en octobre. |
| 5. Source et champs | Météo des forêts [MdF] : `date`, `num_dep`, `niveau_j1`. Avant 2024 : `fct_ifm_jour` et `ref_ifm_seuils` [SAFRAN]. |
| 6. Lignes utilisables | 100 % : 120 à 131 bulletins par saison, aucun jour manquant ; IFM reconstitué sans trou depuis 1958. |
| 7. Proxy et biais | Les jours de renforcement remplacent le coût en euros (M-5). Biais : on suppose un coût journalier constant, ce qui **sous-estime** les jours chers (été extrême, deux groupes engagés). Avant 2024, niveau reconstitué : 2 jours contre 10 en 2024 (sous-estimation), 34 contre 29 en 2025 (surestimation). |
| 8. Décision éclairée | Si le compteur dépasse l'enveloppe, le directeur poursuit au niveau 2 ou relève le seuil pour la fin de saison. |
| 9. Propriétaire | Calcul quotidien : CODIS. Relecture : directeur départemental, qui porte l'enveloppe. |

**RACER**

| Critère | Jugement |
|---|---|
| Relevant | C'est le coût de l'option, ce que le budget contraint. |
| Accepted | Il est accepté en jours ; le coût en euros reste à obtenir (M-5). |
| Credible | Il compte des bulletins publiés, sans interprétation. |
| Easy | Il se lit chaque soir sur le bulletin. |
| Robust | Il est très dépendant du climat, d'où une enveloppe à deux niveaux plutôt qu'une cible (D-17). |

J est **finalisé**, avec un proxy déclaré pour le coût.

**Détournement, garde-fou, risque résiduel**

- **Détournement.** Pour rester dans l'enveloppe, la direction pourrait ne pas déclencher certains jours de niveau 2 sans le noter. J (jours prévus) resterait exact, mais les jours réellement renforcés seraient moins nombreux.
- **Garde-fou.** Un contrôle par échantillon : le journal des jours réellement renforcés (M-13) est comparé chaque mois aux jours de niveau 2 ou plus.
- **Risque résiduel.** Un jour « renforcé » au journal mais avec des moyens réduits n'est pas visible.

**Référence, bruit, seuil d'alerte (S3)**

| Élément | Valeur |
|---|---|
| Référence | 13 jours (Rhône, seuil 2) : médiane des **cinq** étés précédents. La médiane sur vingt étés n'est pas retenue, à cause de la tendance (p = 0,03 ; +13 jours-département par été, Theil-Sen) [S3]. |
| Historique retenu | Cinq derniers étés pour la référence ; vingt étés pour le bruit et le maximum. |
| Bruit | Jusqu'à 35 jours ; écart-type de 13,6 ; maximum sur vingt étés : 38 jours (2015 et 2022) [S3]. |
| Seuil d'alerte | Plus de 38 jours dans la saison, compté chaque matin (D-16). |
| Action liée | Le directeur réexamine l'enveloppe : il poursuit au niveau 2 ou relève à 3 pour la fin de saison. |
| Valeur la plus récente | 83 jours en 2026 : hors du bruit (alerte dépassée le 30 juillet, au 39e jour de niveau ≥ 2). |
| Écart et bruit | Surcoût moyen du seuil 2 : +13 jours par été (14 contre 0,75), **inférieur** au bruit (35 jours). Le coût dépend de l'été plus que du seuil, d'où l'absence de cible (D-17). |

## 2.4 Fiche R(s) — Rendement

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | G3 et Q2 ; il arbitre entre O1 et O2. |
| 2. Formule | R(s) = F(s) ÷ J(s). Unité : feux significatifs par jour-département. Décomposition exacte : R = P × M (M = feux par jour actif) et C = J × R ÷ F saison. Ces relations sont vérifiées par assertion [S3]. |
| 3. Paramètres | **Taille du feu.** R(3) ÷ R(2) varie de 2,0 à 2,9 entre « tous » et 10 ha. **Mesure en surface plutôt qu'en nombre.** Sur deux étés, le rapport passe sous 1 (0,78). **Période.** Sur deux étés, le rapport va de 0,78 à 2,09 ; sur vingt étés, il vaut 2,4 (1,5 à 3,0). La décision ne change pas : R ne choisit pas le seuil (D-21). |
| 4. Périmètre, période, granularité, fréquence | Région ; 2006-2025 ; département × jour ; annuel. |
| 5. Source et champs | Les mêmes que C et J. |
| 6. Lignes utilisables | Les mêmes que C (100 % des champs de la formule). |
| 7. Proxy et biais | Les mêmes que C. Le numérateur est sous-estimé avant 2024, le dénominateur légèrement surestimé (+7 %) : R est **sous-estimé** sur la période reconstituée. |
| 8. Décision éclairée | Il dit si un jour supplémentaire au niveau 2 « rapporte » assez de feux couverts pour être payé ; il ne fixe pas le seuil. |
| 9. Propriétaire | Calcul : G12, puis le service prévision du SDMIS. Relecture : directeur. |

**RACER**

| Critère | Jugement |
|---|---|
| Relevant | Il éclaire l'arbitrage, mais ne répond pas seul à DQ1. |
| Accepted | Son unité (feu par jour-département) est peu parlante pour un décideur. |
| Credible | Il est robuste sur vingt étés, mais il dépend en partie de 2015 et 2022 (D-20). |
| Easy | Il se déduit de C et de J. |
| Robust | Robuste seulement avec ses conditions. On ne lui fixe pas de cible. |

R est **finalisé comme secondaire**.

**Détournement, garde-fou, risque résiduel**

- **Détournement.** Avec une cible, on retirerait les jours de niveau 2 « calmes » pour gonfler R, ce qui ferait baisser la couverture.
- **Garde-fou.** Une règle fixée à l'avance : R n'a **pas de cible** et se lit toujours à côté de C (contrepoids).
- **Risque résiduel.** Un grand feu isolé (2015) peut faire bondir R sans que la règle soit meilleure.

**Référence, bruit, seuil d'alerte (S3)**

| Élément | Valeur |
|---|---|
| Référence | Région : 0,064 feu par jour-département (médiane 2006-2024). Pas de tendance : 0,079, 0,078, 0,074 et 0,072 par blocs de cinq étés, p = 0,87 [S3]. |
| Bruit | Jusqu'à 0,13 ; écart-type de 0,048 ; maximum de 0,194 en 2015. |
| Seuil d'alerte | Au-dessus de 0,19 sur une saison (D-16). |
| Action liée | Vérifier l'été (feu hors norme, saisie en lot) ; si la valeur est confirmée, remonter la question à la direction. |
| Valeur la plus récente | 0,066 en 2025 : dans le bruit. |

## 2.5 Fiche Y(S) — Feux d'un jour renforcé qui dépassent la taille S

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | Q2 et O1. C'est l'indicateur du bénéfice dans le ROI (05_roi.md) et le résultat primaire de l'attribution (03bis_attribution.md). |
| 2. Formule | Y(S) = feux de végétation survenus un jour de niveau J+1 ≥ 2 et dont la surface dépasse S, divisés par l'ensemble des feux de végétation de ces jours. Unité : %. |
| 3. Paramètres | **Taille S.** Elle est fixée avant la saison pour que 10 à 30 % des feux la dépassent. Plus S est grand, plus l'effectif est petit et plus l'effet détectable augmente (de 38 % pour 30 % de feux à 109 % pour 5 %, 03bis_attribution.md). **Source.** Sur la BDIFF, le bruit est 5 fois le niveau : un effet n'y est pas détectable. |
| 4. Périmètre, période, granularité, fréquence | 69 et le groupe de comparaison ; avant = 2016-2025, après = 2027-2029 ; feu ; annuel, lecture définitive à trois saisons. |
| 5. Source et champs | Interventions du SDMIS (M-1, **à obtenir**) : date et heure, commune, surface, engins, durée. Faute de mieux : la BDIFF (même champs que C). |
| 6. Lignes utilisables | **Non mesurable** tant que M-1 manque. Sur la BDIFF, 100 % des champs sont renseignés, mais elle ne couvre que 0,7 % des interventions dans le Rhône. |
| 7. Proxy et biais | Proxy : la BDIFF. Biais : elle ne retient que les feux de forêt déclarés, donc les plus gros ; Y est **surestimé**, et une amélioration de la déclaration le ferait baisser sans aucun feu évité. |
| 8. Décision éclairée | Si Y baisse dans le Rhône plus que dans le groupe de comparaison, au-delà du placebo, le renfort est maintenu et le ROI est confirmé. Sinon, on écrit « non attribuable ». |
| 9. Propriétaire | Calcul : G12 sur l'extraction du SDMIS. Relecture : CODIS. |

**RACER**

| Critère | Jugement |
|---|---|
| Relevant | C'est l'effet recherché (des feux qui grossissent moins). |
| Accepted | Il doit être compris des SDIS du groupe de comparaison (M-14). |
| Credible | **Non crédible sur la BDIFF** (0,7 %). |
| Easy | Il dépend d'une extraction annuelle par le SDMIS. |
| Robust | Il ne l'est qu'avec environ 250 feux par bras sur trois saisons. |

Y **n'est pas finalisé** : il est collecté (M-1), sinon on renonce à l'attribuer (D-26).

**Détournement, garde-fou, risque résiduel**

- **Détournement.** En saisissant plus de petits feux à partir de 2027, on ferait baisser Y sans aucun effet réel.
- **Garde-fou.** Un indicateur de volume : le nombre d'interventions de végétation par jour de niveau ≥ 2 est suivi à part ; s'il monte, on suspecte la saisie. S'y ajoute T.
- **Risque résiduel.** Un changement de la manière de mesurer les surfaces (estimée ou mesurée) n'est pas vu.

**Référence, bruit, seuil d'alerte (S3)**

| Élément | Valeur |
|---|---|
| Référence | Le même Y sur 2016-2025 dans le Rhône et le groupe de comparaison (différence de différences). |
| Bruit | **Non estimable sur la BDIFF dans le Rhône** : 15 étés sur 20 sans feu d'au moins 1 ha. Sur R(2), le placebo donne un écart-type de 0,28 et un 95e centile de 0,46, soit 5 fois le niveau (0,09). Sur les interventions, il n'est pas estimable avant M-1. |
| Seuil d'alerte | Non fixé tant que le bruit n'est pas estimable. |

## 2.6 Fiche T — Contrôle par un tiers (garde-fou)

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | Garde-fou de C et de Y : la mesure a-t-elle changé ? |
| 2. Formule | T = détections FIRMS de végétation dans le 69 pendant la saison ÷ feux de végétation déclarés (BDIFF, puis interventions SDMIS). Unité : détections par feu. |
| 3. Paramètres | **Confiance FIRMS retenue** et **capteur** (MODIS ou VIIRS) : figés avant la saison. |
| 4. Périmètre, période, granularité, fréquence | 69 ; 2000-2025, puis 2027-2029 ; saison ; annuel. |
| 5. Source et champs | NASA FIRMS [FIRMS] : `acq_date`, `latitude`, `longitude`, `type` = 0, `confidence` ; `fct_firms_detections`. |
| 6. Lignes utilisables | 100 % des détections de type 0 sont géolocalisées dans un département (jointure spatiale). |
| 7. Proxy et biais | Une détection n'est pas un feu : les brûlages agricoles sont mal distingués (**surestimation**) et les petits feux rapides sont manqués (**sous-estimation**). |
| 8. Décision éclairée | Si C monte ou si Y baisse alors que T baisse fortement, on vérifie la saisie avant de conclure. |
| 9. Propriétaire | G12, puis le service prévision. |

**RACER.** Relevant : il détecte un changement de mesure. Accepted : la source est indépendante du SDMIS. Credible : c'est une source satellitaire publique. Easy : un téléchargement annuel. Robust : faible pour les petits feux. Rôle : garde-fou, sans cible.

- **Détournement :** sans objet (il n'est pas produit par le service évalué).
- **Garde-fou :** aucun. **Risque résiduel :** les nuits nuageuses et les feux courts sont manqués.

## 2.7 Fiche H — Part des feux significatifs hors saison (contexte)

- **Formule :** feux d'au moins 1 ha hors de la fenêtre de saison ÷ feux d'au moins 1 ha de l'année ; en %. Région, 2006-2025, annuel ; mêmes sources que C.
- **Lignes utilisables :** 100 %. **Proxy :** la fenêtre fixe remplace la saison réelle du bulletin, ce qui la sous-estime en 2026 (28 mai au 5 octobre).
- **Valeur :** 56 % des feux d'au moins 1 ha de la région tombent hors de la fenêtre ; février à avril en concentrent 684 [S3].
- **Décision :** s'il double, il faut une règle hors saison (O4). **Propriétaire :** G12.
- **RACER :**
  - Relevant pour Q3.
  - Accepted.
  - Credible (BDIFF, région).
  - Easy.
  - Robust : non, à cause de la saisonnalité, donc il se lit sur vingt étés.
- **Référence, bruit et seuil :** non fixés. C'est un indicateur de contexte, sans action en saison.
- **Détournement :** sans objet (suivi, pas piloté).

## 2.8 Fiche P(s) — Précision (contexte)

- **Formule :** P(s) = jours actifs ÷ J(s) ; en %. Mêmes sources, périmètre et lignes utilisables que R.
- **Valeur :** sur 2024-2025, P(2) = 7,1 % et P(3) = 9,8 % (région). La valeur sur vingt étés est à ajouter à `calcul_seance3.py`.
- **Décision :** si elle chute, les équipes risquent de se lasser des renforts « sans feu ». C'est un signal pour expliquer la règle, pas pour la changer.
- **RACER :** le point faible est Accepted, car un jour sans feu n'est pas un échec (le renfort a pu en éviter un).
- **Détournement :** déclencher seulement les jours « sûrs ». **Garde-fou :** C, en contrepoids. **Risque résiduel :** aucun pour un indicateur sans cible.

## 2.9 Pré-mortem du jeu v0

On suppose qu'en octobre 2028 le jeu d'indicateurs a échoué. Raisons plausibles, classées par probabilité puis par gravité :

| Rang | Raison de l'échec | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | **Le Rhône reste invisible.** Le fichier d'interventions (M-1) n'arrive pas, et C comme Y restent calculés sur une BDIFF qui ne voit que 0,7 % des feux. La règle n'est jamais vérifiée dans le Rhône. | élevée | élevée | Demander M-1 avant le 11/12 et en faire une condition du bilan d'octobre 2027. En attendant, publier C sous l'étiquette « région, transposée » et suivre T. |
| 2 | **Un été extrême épuise l'enveloppe dès juillet.** Le directeur relève le seuil sans le noter, les jours réellement renforcés divergent des jours de niveau 2, et C ne mesure plus la règle appliquée. | moyenne | élevée | Enveloppe à deux niveaux décidée avant la saison (D-17), compteur quotidien et alerte au 39e jour, journal des jours renforcés (M-13) comparé chaque mois. |
| 3 | **C est bon mais la protection ne l'est pas.** Les feux qui comptent sont hors saison ou hors forêt (chaumes), et C atteint 70 % sans que les surfaces baissent. | moyenne | moyenne | (Non exigé pour le rang 3.) H et Y sont suivis à part ; c'est la raison d'être de O4. |
