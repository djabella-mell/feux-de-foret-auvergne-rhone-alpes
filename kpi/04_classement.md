# 4. Classement des objectifs (S4)

Les objectifs sont définis dans [01_diagnostic_objectifs.md](01_diagnostic_objectifs.md) ; le détail des coûts de O1 est dans [05_roi.md](05_roi.md). Chaque chiffre porte son statut : **sourcé**, **estimé** ou **hypothèse** (glossaire).

## 4.0 Les recommandations au SDMIS, dans l'ordre

| Rang | Recommandation | Objectif | Statut |
|---|---|---|---|
| **1** | Déclencher le dispositif renforcé **dès le niveau 2** de la Météo des forêts (J+1), pour la saison 2027. | O1 | établi par l'analyse : le seuil 2 couvre 71 % des feux significatifs, le seuil 3 en couvre 17 % (fiche C) |
| **2** | Encadrer le coût par une **enveloppe à deux niveaux** décidée avant la saison : réexamen par le directeur au 39e jour de niveau ≥ 2, seconde enveloppe d'environ 85 jours pour un été extrême. | O2 | établi (fiche J, D-17) |
| **3** | **Transmettre avant la saison** les interventions 2015-2026 (M-1), le seuil actuel (M-6), le coût d'une journée (M-5) et le journal des jours renforcés (M-13). Sans eux, la règle reste une transposition régionale et son effet ne pourra pas être attribué. | condition de O1 et O5 | établi (03_attribution.md, 05_roi.md) |
| reporté | Une règle hors saison fondée sur l'IFM reconstitué, à étudier pour 2028. | O4 | bénéfice supposé |
| reporté | Un zonage des communes prioritaires, dès que les temps de trajet et les effectifs sont connus. | O3 | donnée manquante |

**Ce que la recommandation 1 ne promet pas.** Elle garantit que le renfort tombe les jours où partent les feux, pas qu'il évite des feux. En euros évités, elle ne se rembourse que les étés extrêmes, ou si elle évite au moins 38 % de la surface brûlée les jours ajoutés (05_roi.md). Elle se justifie d'abord par la couverture et par les bénéfices non monétaires.

## 4.1 Étape 1 — Écarter ou reporter les objectifs dont la donnée manque

| Objectif | Question | Donnée qui manque | Décision |
|---|---|---|---|
| O5 — la règle régionale vaut-elle pour le Rhône ? | Q4 | Les interventions du SDMIS de 2015-2026 (M-1). La BDIFF n'en contient que 0,7 %. | **Reporté** jusqu'à la réception de M-1 (D-25). |
| O3 — zonage du prépositionnement | Q1 | Le point d'éclosion des feux (absent de la BDIFF), les temps de trajet réels (M-9), les effectifs et engins par caserne (M-10). Pas de valeur de départ, donc pas de cible. | **Reporté** à la saison 2028 (D-25). |

## 4.2 Étape 2 — Classer le reste en lisant l'impact et le coût ensemble

L'impact et le coût sont lus côte à côte. Ils ne sont jamais divisés l'un par l'autre.

| Objectif | Question | Impact | Coût | Réserve |
|---|---|---|---|---|
| O1 — couvrir les feux significatifs (seuil 2) | Q2 | **Élevé.** La couverture passe de 17 % à 71 % des feux d'au moins 1 ha, soit +53 points (**estimé** [S3]). | **Élevé et variable.** +25 jours de renfort dans un été comme 2025, +72 dans un été comme 2026 (**estimé** [MdF]), soit environ 70 000 € par saison en central (**hypothèse**, 05_roi.md). | Le bénéfice en surface évitée est une **hypothèse** : le ROI central est négatif (05_roi.md). |
| O2 — tenir l'enveloppe de jours | Q2 | **Moyen et indirect.** Il ne protège rien par lui-même ; il évite qu'un été extrême fasse sortir du budget sans décision. | **Faible.** Un compteur quotidien et une décision au 39e jour, compris dans le coût de mesure de O1 (2 000 € par an, **hypothèse**). | Aucune : la règle est écrite et calculable dès 2027. |
| O4 — couvrir les feux hors de la fenêtre du bulletin | Q3 | **Potentiellement élevé.** 56 % des feux d'au moins 1 ha de la région sont hors fenêtre (**estimé** [S3]). Mais la couverture que donnerait l'IFM hors saison **n'est pas mesurée**. | **Inconnu.** Les jours hors saison n'ont pas été comptés, et aucun bulletin n'existe pour déclencher. | Le bénéfice est une **hypothèse** ; classé avec cette réserve. |

**Matrice impact × coût**

```
                 coût faible            coût élevé
impact élevé  |  O4 (impact supposé,  |  O1
              |  coût inconnu)        |
impact moyen  |  O2                   |
```

## 4.3 Classement retenu

| Rang | Objectif | Pourquoi ce rang |
|---|---|---|
| **1** | **O1** — déclencher dès le niveau 2 | C'est le seul objectif dont l'impact est mesuré et dépasse le bruit (+53 points contre 29). C'est la réponse attendue par la commande le 11/12. Son coût est élevé mais encadré par O2. C'est l'objet du dossier de ROI. |
| **2** | **O2** — tenir l'enveloppe | Mené **en même temps** que O1, dont il est le contrepoids : son coût est faible, mais il ne produit aucun bénéfice seul. Il n'est pas abandonné ; il est en deuxième position parce qu'il ne répond pas à la question de la commande. |
| **3** | **O4** — signal hors saison | Impact potentiellement élevé, mais supposé et de coût inconnu. Reporté à 2028. |
| reporté | O3 — zonage | Donnée manquante (étape 1). |
| reporté | O5 — calibrage dans le Rhône | Donnée manquante (étape 1). |

## 4.4 Ce que l'on reporte, pourquoi, et ce que ça coûte

| Objectif | Ce qu'on reporte | Pourquoi | Ce que ça coûte |
|---|---|---|---|
| O2 | Rien n'est abandonné, mais **aucune cible** n'est fixée sur les jours, seulement une enveloppe (D-17). | Le surcoût moyen (+13 jours) est inférieur au bruit (35 jours) : une cible serait atteinte ou manquée par le climat. | Le budget n'est pas plafonné : un été comme 2026 coûterait environ 72 jours de plus que le seuil 3, soit environ 195 000 € (**hypothèse** de coût journalier). |
| O4 | La règle hors saison, en 2027. | La couverture hors saison n'est pas mesurée, il n'y a pas de bulletin hors saison, et le coût n'est pas compté. | En 2027, les feux de février à avril et de fin septembre restent hors dispositif : 56 % des feux d'au moins 1 ha de la région (**estimé**). Deux feux importants de 2026 sont partis fin septembre (**sourcé** [presse]). |
| O3 | Le zonage : 2027 se fait avec un renfort départemental, sans communes prioritaires. | Ni point d'éclosion, ni temps de trajet, ni effectifs. | Les moyens prépositionnés ne sont pas forcément là où les feux deviennent graves ; les communes boisées éloignées (3,6 km en médiane d'une caserne, contre 2,0 km) restent servies comme les autres (**estimé**). |
| O5 | La vérification de la règle dans le Rhône. | M-1 manque. | La règle 2027 est une **transposition** de la région : si le Rhône brûle à d'autres niveaux que ses voisins, le seuil 2 peut couvrir moins de 62,5 % de ses feux (dernière valeur BDIFF, **estimé**, non représentative). |
