# Glossaire du dossier KPI

Chaque terme utilisé dans une formule, une fiche ou un calcul de `kpi/` est défini ici, une seule fois. Les formules complètes des indicateurs sont dans [02bis_fiches_indicateurs.md](02bis_fiches_indicateurs.md) ; ce glossaire en donne le sens.

## 1. Termes du cours de KPI

| Terme | Définition retenue dans ce dossier |
|---|---|
| **Situation de référence** | Valeur à laquelle on compare la valeur observée d'un indicateur, choisie avant de regarder les résultats et calculée sur la même fenêtre saisonnière. Exemple : la médiane de C(2) sur 2006-2024. Ne pas confondre avec la baseline. |
| **Valeur de départ [a]** | Situation de référence de l'objectif : la valeur de l'indicateur si l'on ne change rien. Pour O1, a = couverture au seuil 3. |
| **Bruit** | Variation habituelle d'un indicateur d'une saison à l'autre, mesurée sur l'historique retenu (D-11) après avoir vérifié l'absence de tendance. Exprimé par l'écart-type et par la plus forte variation entre deux étés consécutifs. |
| **Tendance** | Évolution régulière d'une série dans le temps, testée par Mann-Kendall (significative si p ≤ 0,10) et mesurée par la pente de Theil-Sen. Une série avec tendance ne se compare pas à une moyenne de long terme. |
| **Seuil d'alerte** | Valeur placée au-delà de la plus forte variation habituelle, dont le franchissement déclenche une décision écrite à l'avance. Ce n'est pas la cible. |
| **Cible** | Valeur visée par un objectif, à une échéance donnée. |
| **Écart visé** | Cible moins valeur de départ. On le compare au bruit : un écart inférieur au bruit n'est pas lisible. |
| **Attribution** | Démontrer qu'une variation de l'indicateur est due à l'action et non au contexte ou à la mesure. Voir [03bis_attribution.md](03bis_attribution.md). |
| **Point de comparaison (groupe de comparaison)** | Territoires qui n'ont pas reçu l'action et dont l'évolution sert de contrefactuel : Allier, Loire et Puy-de-Dôme (D-14). |
| **Différence de différences** | Variation de l'indicateur dans le Rhône entre « avant » et « après », moins la même variation dans le groupe de comparaison. |
| **Placebo** | Même calcul rejoué sur des années sans action, pour mesurer le bruit propre à l'attribution. |
| **Différence détectable** | Plus petit effet qu'un test repère avec un risque de 5 % et une puissance de 80 %. |
| **Baseline** | Scénario « on ne fait rien de plus » dans le calcul du ROI : le dispositif reste déclenché au seuil 3 (supposé, M-6). Seul ce qui s'ajoute à la baseline entre dans le ROI. |
| **ROI** | (bénéfices − coûts) ÷ coûts, cumulés sur l'horizon 2027-2029. |
| **Flux net** | Bénéfices de l'année moins coûts de l'année. |
| **Cumul net** | Somme des flux nets depuis la première année. |
| **Délai de retour** | Première année où le cumul net devient positif ou nul. Si cela n'arrive pas avant la fin de l'horizon, on écrit « au-delà de 2029 ». |
| **Coût initial / récurrent / caché** | Payé une fois / chaque saison / non budgété mais réel (par exemple l'indisponibilité des équipes pour d'autres interventions). |
| **Bénéfice direct / évité / non monétaire** | Recette encaissée / dépense qui n'a pas lieu / effet réel non converti en euros. |
| **Plafond du bénéfice** | Bénéfice maximal si l'action évitait 100 % de ce qu'elle peut éviter, calculé sur la couche de données que lisent les indicateurs. |
| **Hypothèse critique** | Paramètre du ROI dont la plus petite variation (en %) suffit à changer le signe de la conclusion. |
| **Scénarios prudent / central / optimiste** | Jeu de valeurs défavorable, médian ou favorable pour les paramètres incertains du ROI, appliqué à tous à la fois. La sensibilité, elle, fait varier un seul paramètre. |
| **Établi / supposé** | Établi : citation de la commande ou résultat d'un calcul commité. Supposé : hypothèse, jamais présentée comme un fait. |
| **Statut d'un chiffre** | **Sourcé** : repris d'une source citée. **Estimé** : calculé à partir d'un chiffre sourcé et d'une règle écrite. **Hypothèse** : supposé. |
| **Objectif SMART** | Objectif qui énonce un résultat, une échéance et une condition de lecture (spécifique, mesurable, atteignable, réaliste, temporel). |
| **Question analytique Q1 à Q4** | Les quatre questions de la commande (voir [01_diagnostic_objectifs.md](01_diagnostic_objectifs.md)). Elles ne se confondent pas avec les questions GQM G1 à G3 (D-22). |
| **GQM** | Goal, Question, Metric : on part de l'objectif, on en tire des questions (G1 à G3), puis des indicateurs. |
| **RACER** | Critères d'un bon indicateur : Relevant (pertinent), Accepted (accepté), Credible (crédible), Easy (facile à produire), Robust (robuste). |
| **Test du doublement** | « Si la valeur double, qui fait quoi différemment ? » Si personne, l'indicateur est écarté. |
| **KPI principal / secondaire / garde-fou / contexte / écarté** | Principal : un seul par question de décision. Secondaire : il éclaire la décision. Garde-fou : il surveille un effet indésirable. Contexte : il est suivi sans être piloté. Écarté : il ne passe pas le test du doublement. |
| **Proxy** | Mesure de remplacement d'un terme qui n'a pas de champ dans les données. Son biais et le sens de ce biais sont déclarés. |
| **Détournement (loi de Goodhart)** | Quand un indicateur devient un objectif, on peut améliorer le chiffre sans améliorer la réalité. |
| **Garde-fou** | Règle ou mesure qui ne mesure pas la même chose que l'indicateur et qui révèle son détournement. |
| **Risque résiduel** | Ce que le garde-fou ne voit pas. |
| **Pré-mortem** | Exercice où l'on suppose que l'indicateur a échoué dans un an, et où l'on en cherche les causes plausibles. |
| **Intervalle de Wilson** | Intervalle de confiance à 95 % d'une proportion, fiable avec de petits effectifs. |

## 2. Termes des métriques et des données

| Terme | Définition retenue |
|---|---|
| **Météo des forêts** | Carte de danger feux de forêt publiée par Météo-France, un niveau par département. Archivée publiquement depuis le 3 juin 2024. |
| **Niveau de danger** | 1 faible, 2 modéré, 3 élevé, 4 très élevé. C'est une variable ordinale : elle ne se moyenne pas. |
| **Niveau J+1** | Niveau prévu pour le lendemain, publié la veille vers 16 h 50. C'est le seul niveau utilisé dans les indicateurs. Le niveau J+2 n'est qu'un test de sensibilité. |
| **Jour cible** | Jour auquel s'applique un niveau J+1, soit la date d'émission du bulletin + 1 jour. Voir le conflit n° 2. |
| **Seuil s** | Niveau J+1 minimal qui déclenche le dispositif renforcé (s = 2, 3 ou 4). |
| **Dispositif renforcé** | Patrouilles, guet et prépositionnement de groupes d'intervention, déclenchés pour une journée (commande du SDMIS). |
| **Jour de renforcement** | Jour cible de la saison où le niveau J+1 est au moins égal à s. |
| **Jour-département** | Un jour pour un département : unité de compte des jours de danger quand on agrège plusieurs départements. |
| **Jour actif** | Jour de renforcement où survient au moins un feu significatif. |
| **Feu (BDIFF)** | Ligne de la BDIFF identifiée par (Année, Numéro), après retrait des doublons. Voir le conflit n° 1. |
| **Feu significatif** | Feu BDIFF dont la surface parcourue est d'au moins 10 000 m², soit 1 ha (D-08). Définition provisoire, à valider par le SDMIS. |
| **Taille S** | Seuil de surface du résultat Y, fixé avant la saison pour que 10 à 30 % des feux le dépassent (plan d'attribution). |
| **Date d'un feu** | Date de première alerte dans la BDIFF, ramenée au jour. |
| **Intervention de végétation** | Sortie du SDMIS pour un feu de végétation, quelle que soit la surface (statistiques DGSCGC, futur fichier M-1). |
| **Saison** | Fenêtre fixe du 4 juin au 1er octobre, soit 120 jours cibles, identique pour tous les étés (D-10). Voir le conflit n° 4. |
| **Hors saison** | Feu dont la date tombe hors de la fenêtre de saison. Il est publié à part, jamais retiré en silence. |
| **IFM (indice forêt météo, FWI)** | Danger météorologique calculé à partir de la température, de l'humidité, du vent et de la pluie (Van Wagner, 1987). |
| **IFM reconstitué** | IFM recalculé à partir de la réanalyse SAFRAN-ISBA (maille de 8 km, depuis 1958). |
| **Niveau reconstitué** | Niveau 2 (ou 3) attribué à un jour d'avant 2024 lorsque l'IFM reconstitué dépasse le seuil calé sur les bulletins 2024-2026. Pour le Rhône : 19,5 pour le niveau 2, 35,6 pour le niveau 3 (D-12). |
| **AUC** | Probabilité qu'un jour de niveau 2 ou plus ait un IFM reconstitué plus élevé qu'un jour de niveau 1. 0,5 correspond au hasard, 1 à un classement parfait. |
| **Rhône (69)** | Territoire du SDMIS : le département du Rhône (69D, 208 communes) et la Métropole de Lyon (69M, 58 communes). Voir le conflit n° 3. |
| **Région** | Les 12 départements d'Auvergne-Rhône-Alpes (code région 84 du COG 2026), échelle de calibrage de la règle (D-03). |
| **Détection FIRMS** | Point chaud satellitaire de la NASA (MODIS, VIIRS) de type 0 (feu de végétation présumé). Ce n'est pas un feu. |
| **Taux de déclaration BDIFF** | Feux BDIFF pour 100 interventions de végétation (DGSCGC), par département. Dans le Rhône : 0,7 %. |
| **Surface boisée** | Postes FF, FO et FP de la BD Forêt V2 (forêts fermées, forêts ouvertes, peupleraies). Landes et formations herbacées exclues. |

## 3. Définitions qui divergent d'une source à l'autre, et ce que nous retenons

| N° | Concept | Ce que disent les sources | Ce que nous retenons |
|---|---|---|---|
| 1 | **Feu** | La BDIFF ne recense que les feux de forêt déclarés (forêts, landes, maquis, garrigues). Les statistiques DGSCGC comptent les « feux de végétation », qui regroupent forêts, chaumes, talus et jardins. La presse reprend le chiffre du SDMIS, soit des interventions. | Les indicateurs comptent des **feux BDIFF**. Les interventions servent de contexte et au taux de déclaration. On n'additionne et on ne compare jamais directement les deux. |
| 2 | **Jour** | Le champ `date` de la Météo des forêts est la date d'**émission**. Un feu est daté par son alerte. | La jointure se fait sur le **jour cible** (émission + 1) = date d'alerte du feu. |
| 3 | **Rhône** | La Météo des forêts et la BDIFF ne connaissent que « 69 ». Le COG distingue 69D et 69M (colonne CTCD). | Dans les indicateurs, « Rhône » désigne le 69 entier, territoire du SDMIS. La séparation 69D / 69M sert seulement au repérage communal (D-09). |
| 4 | **Saison** | Bulletin 2026 : du 28 mai au 5 octobre. Bulletins 2024-2025 : du 4 juin au 2 octobre. Table `fct_ifm_ete` du pipeline : du 1er juin au 30 septembre. | Les indicateurs utilisent la **fenêtre fixe du 4 juin au 1er octobre** (D-10, D-28). `fct_ifm_ete` ne sert qu'au graphique 1958-2026. |
| 5 | **Feu significatif** | La commande ne le définit pas. La doctrine nationale vise des feux attaqués avant 1 ha. | **1 ha** (D-08), avec une sensibilité publiée de 0 à 10 ha dans la fiche C. |
