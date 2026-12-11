# 5. Dossier de ROI de l'objectif de rang 1 (S4)

**Objectif évalué :** O1, déclencher le dispositif renforcé dès le niveau 2 au lieu du niveau 3 (01_diagnostic_objectifs.md, classement dans 04_classement.md).
**Calcul :** `kpi/calcul_roi.py` → `kpi/resultats/roi_*.csv` [ROI]. Tous les chiffres de ce fichier en sortent ; les sources entre crochets sont listées dans le [README](README.md).
**Horizon :** trois saisons, 2027 à 2029 (même horizon que l'attribution, D-18 ; D-27).

Chaque chiffre porte un statut : **sourcé** (repris d'une source citée), **estimé** (calculé à partir d'un chiffre sourcé et d'une règle écrite) ou **hypothèse** (supposé). Ce que nous ne savons pas est dit comme tel.

## 5.1 La baseline

- **Baseline :** le SDMIS continue de déclencher au **niveau 3**. C'est **supposé** : le seuil actuel est inconnu (M-6).
- Seul entre dans le ROI ce que le seuil 2 **ajoute** : les jours de niveau 2 exactement, et les feux de ces jours-là.
- Les jours de niveau 3, déjà renforcés dans la baseline, n'y entrent pas.
- Les salaires des sapeurs-pompiers professionnels n'y entrent pas non plus : ils sont payés avec ou sans renfort. Seules les indemnités des volontaires mobilisés en plus sont comptées.
- **Si le SDMIS déclenche déjà au niveau 2, le ROI de O1 vaut zéro par construction :** il n'y a rien à ajouter, et O1 devient un simple contrôle du coût (O2).

## 5.2 Les coûts

| Famille | Poste | Central | Statut et origine |
|---|---|---|---|
| Initial (une fois, 2027) | Écrire la règle, paramétrer le compteur J(2), informer les chefs de centre | 4 000 € | **hypothèse** : 10 jours-agent × 400 € |
| Récurrent (chaque saison) | Jours de renfort ajoutés : 25 jours × 2 466 € | 61 645 € | jours : **estimé** (été type 2025 : J(2) − J(3) = 29 − 4 [MdF]) ; coût d'un jour : **hypothèse construite** (détail ci-dessous) |
| Récurrent | Mesurer les indicateurs : compteur quotidien, bilan d'octobre, extraction M-1 | 2 000 € | **hypothèse** : 5 jours-agent × 400 € par an |
| Caché | Indisponibilité des équipes pour d'autres interventions, fatigue des volontaires, absences chez les employeurs | 6 164 € (10 % du coût des jours) | **hypothèse** ; non chiffré par le SDMIS |

**Coût d'une journée de renfort : 2 466 € (hypothèse construite).**

- **Indemnités horaires des volontaires** au 1er novembre 2026 (**sourcé**, [arrêté SPV]) : officier 13,21 €, sous-officier 10,63 €, caporal 9,42 €, sapeur 8,77 €.
- **Équipe supposée :** un groupe d'intervention feux de forêt (4 camions-citernes feux de forêt et 1 véhicule de commandement, 18 volontaires) et une patrouille (1 camion, 4 volontaires). Soit 1 officier, 5 sous-officiers, 6 caporaux et 10 sapeurs. **Hypothèse.**
- **Durée :** 10 heures. **Hypothèse.**
- **Engins :** 6 engins × 60 € de carburant et d'usure. **Hypothèse.**
- **Calcul :** (13,21 + 5 × 10,63 + 6 × 9,42 + 10 × 8,77) × 10 + 6 × 60 = 2 466 €.
- Le vrai chiffre est demandé au SDMIS (M-5). **Nous ne l'avons pas.**

## 5.3 Les bénéfices

Le SDMIS n'encaisse aucune recette : le bénéfice est un **coût évité**, celui des hectares qui ne brûlent pas.

| Famille | Bénéfice | Indicateur qui le mesurera | Central |
|---|---|---|---|
| Direct | Aucun (pas de recette) | — | 0 € |
| Évité | Surface non brûlée grâce à une attaque plus précoce les jours ajoutés : 35 ha × 0,75 × 25 % × 8 550 €/ha | **Y(S)** (02bis_fiches_indicateurs.md), avec la surface par feu des jours de niveau 2 | 56 109 € par saison pleine |
| Non monétaire | Maisons et personnes protégées (une maison détruite à Saint-Clément-sur-Valsonne en 2026 [presse]) ; réserve propre quand les renforts extérieurs manquent ; feux couverts | **C(s)** pour l'adéquation ; Y pour la gravité | non converti en euros |

Statut de chaque terme du bénéfice évité :
- **35 ha brûlés dans le Rhône par été de type 2025 : estimé.** La presse donne plus de 240 ha au 31 juillet 2026, soit sept fois 2025 [presse]. C'est une saison partielle, donc une **sous-estimation**.
- **0,75 : estimé.** C'est la part des feux couverts au seuil 2 que le seuil 3 ne couvrait pas : (70,6 − 17,4) ÷ 70,6 [S3].
- **25 % de surface évitée : hypothèse.** Aucune donnée ne mesure l'effet du renfort sur la surface.
- **8 550 €/ha : sourcé** auprès de l'ONF, cité par UFC-Que Choisir [ONF], travaux compris. C'est une valeur de forêt : elle **surestime** la valeur des chaumes et des broussailles, nombreux dans le Rhône.
- **Montée en charge : hypothèse.** La première saison ne donne que la moitié de l'effet (mise en place, habitudes). Un bénéfice plein dès 2027 ne serait pas crédible.

**Plafond du bénéfice** (effet de 100 %) [ROI, `roi_plafond.csv`] :
- **Sur l'hypothèse de la presse :** 35 ha × 0,75 × 8 550 € = **224 438 € par saison** (estimé).
- **Sur la couche que lisent les indicateurs** (`data/marts/fct_feux_ifm`, Rhône, 2006-2025, jours de niveau 2 seul) : la valeur est écrite dans `roi_plafond.csv` quand le script tourne sur l'entrepôt. Elle est **très inférieure** à cause de la sous-déclaration de la BDIFF (0,7 %). C'est donc un plancher du plafond, pas le plafond réel.

## 5.4 L'échéancier (scénario central)

| Saison | Coût initial | Coûts récurrents | Coût caché | Coût total | Bénéfice | Flux net | Cumul net |
|---|---|---|---|---|---|---|---|
| 2027 | 4 000 | 63 645 | 6 164 | 73 810 | 28 055 | −45 755 | −45 755 |
| 2028 | 0 | 63 645 | 6 164 | 69 810 | 56 109 | −13 700 | −59 455 |
| 2029 | 0 | 63 645 | 6 164 | 69 810 | 56 109 | −13 700 | −73 155 |

En euros [ROI, `roi_echeancier.csv`]. Les échéanciers des scénarios prudent et optimiste sont dans le même fichier.

## 5.5 ROI et délai de retour

| Scénario | Coûts 2027-2029 | Bénéfices 2027-2029 | ROI | Délai de retour |
|---|---|---|---|---|
| Prudent | 458 844 € | 28 055 € | −94 % | au-delà de 2029 |
| **Central** | **213 429 €** | **140 273 €** | **−34 %** | **au-delà de 2029** |
| Optimiste | 97 468 € | 608 672 € | +525 % | 2027 |

Ce que chaque scénario fait varier : le coût d'un jour (×2 ou ×0,5), le coût caché (20 % ou 0 %), l'effet (10 % ou 50 %), la valeur d'un hectare (4 275 € ou 18 550 € = 8 550 € [ONF] + 10 000 € de coût d'extinction [Navarre]), les coûts initiaux et de mesure. Le climat reste celui d'un été de type 2025 (voir 5.7).

**Lecture.** Dans le scénario central, O1 **ne se rembourse pas** en trois saisons en euros évités. L'écart entre les scénarios (de −94 % à +525 %) montre que le ROI dépend presque entièrement de paramètres qui sont des hypothèses. Il ne peut donc pas, à lui seul, justifier ou condamner la règle.

## 5.6 Sensibilité et hypothèse critique

**Un paramètre à la fois, depuis le central** [ROI, `roi_sensibilite.csv`] :

| Paramètre | Valeur testée | ROI | La conclusion change-t-elle ? |
|---|---|---|---|
| Coût d'un jour | 4 932 € / 1 233 € | −66 % / **+26 %** | **oui**, côté optimiste |
| Effet | 10 % / 50 % | −74 % / **+31 %** | **oui**, côté optimiste |
| Valeur d'un hectare | 4 275 € / 18 550 € | −67 % / **+43 %** | **oui**, côté optimiste |
| Coût caché | 20 % / 0 % | −40 % / −28 % | non |
| Coût initial | 6 000 € / 2 000 € | −35 % / −34 % | non |
| Coût de mesure | 3 000 € / 1 000 € | −35 % / −33 % | non |

**Variation qui fait basculer la conclusion** (cumul net 2029 = 0) [ROI, `roi_hypothese_critique.csv`] :

| Paramètre | Statut | Central | Valeur de bascule | Variation |
|---|---|---|---|---|
| **Coût d'un jour** | hypothèse | 2 466 € | 1 578 € | **−36 %** |
| Jours ajoutés par saison | estimé | 25 | 16 | −36 % |
| Effet (surface évitée) | hypothèse | 25 % | 38 % | +52 % |
| Valeur d'un hectare | hypothèse | 8 550 € | 13 013 € | +52 % |
| Surface brûlée les jours de niveau ≥ 2 | estimé | 35 ha | 53 ha | +52 % |
| Part des feux de niveau 2 seul | estimé | 0,75 | 1,14 | impossible (une part ne dépasse pas 1) |
| Coûts initial, de mesure et caché | hypothèse | — | — | ne font jamais basculer |

**Hypothèse critique : le coût d'une journée de renfort.** Une baisse de 36 % suffit à rendre le ROI nul. C'est justement le chiffre que nous n'avons pas (M-5).

Le nombre de jours ajoutés bascule pour la même variation, mais ce n'est pas une hypothèse : il est donné par le bulletin et dépend du climat (5.7).

Parmi les bénéfices, le paramètre le plus fragile est l'**effet**. Il faut qu'il passe de 25 % à 38 % pour atteindre l'équilibre, et c'est le seul qu'aucune source ne documente.

## 5.7 Le même calcul selon l'été (contexte)

Paramètres centraux ; seuls changent les jours ajoutés et la surface brûlée [ROI, `roi_selon_ete.csv`] :

| Été | Jours ajoutés | Surface les jours de niveau ≥ 2 | ROI 2027-2029 | Délai de retour |
|---|---|---|---|---|
| Type 2024 | 10 (estimé [MdF]) | 10 ha (**hypothèse** : surface 2024 non publiée) | −56 % | au-delà de 2029 |
| Type 2025 | 25 (estimé) | 35 ha (estimé, saison partielle) | −34 % | au-delà de 2029 |
| Type 2026 | 72 (estimé) | 240 ha (estimé [presse]) | **+61 %** | 2028 |

**Lecture.** Le renfort au niveau 2 coûte cher les étés calmes et se rembourse les étés extrêmes. C'est un dispositif d'assurance plus qu'un investissement. Ce constat est cohérent avec la fiche J : le coût suit le climat, pas la règle.

## 5.8 Le lien avec l'attribution

- **L'écart qui confirmerait le ROI.** Dans le scénario central, le ROI est nul pour un effet de **38 %** : il faudrait que Y(S), mesuré sur les interventions du SDMIS, baisse d'au moins 38 % (en relatif) dans le Rhône par rapport au groupe de comparaison, sur 2027-2029.
- **Ce que l'attribution peut voir.** Avec les interventions du SDMIS, un effet n'est détectable en trois saisons qu'à partir de **38 à 50 %** (part de base de 20 à 30 %, 03bis_attribution.md). Sur la BDIFF, il ne l'est pas du tout (il faudrait 5 fois le niveau de départ).
- **Conséquence.** Le ROI ne pourra être confirmé que si M-1 est obtenu et que l'effet est grand. Un effet de 10 à 30 % est plausible, mais il donnerait à la fois un ROI négatif en euros évités et un résultat « non attribuable », sans prouver que le dispositif est inutile : ses bénéfices non monétaires (maisons, personnes, réserve propre) ne sont pas dans le calcul.

## 5.9 Ce que nous ne savons pas

| Information | Effet sur le ROI | Où la trouver |
|---|---|---|
| Coût réel d'une journée et enveloppe 2027 | C'est l'hypothèse critique | SDMIS (M-5) |
| Seuil actuel | S'il vaut déjà 2, le ROI de O1 n'a pas d'objet | SDMIS (M-6) |
| Surface brûlée par jour et par niveau dans le Rhône | Plafond et bénéfice réels | interventions du SDMIS (M-1) |
| Effet d'un renfort sur la surface | Paramètre le plus fragile des bénéfices | aucune source publique trouvée ; à mesurer en 2027-2029 (attribution) |
| Valeur d'un hectare de chaume ou de broussaille | Le central surestime probablement | non trouvée |
