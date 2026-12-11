# Spécification du projet « Saison feux 2027 »

Groupe G12 · MD5 HETIC · v4 du 10/12/2026 (v1 du 07/12/2026)

## 1. Décision à éclairer

**Décideur :** le directeur départemental du SDMIS 69 (Rhône et Métropole de Lyon).
**Question de décision :** à partir de quel niveau J+1 de la Météo des forêts (2, 3 ou 4) déclencher le dispositif renforcé pendant la saison 2027, pour couvrir le plus de feux significatifs avec le nombre de jours de renforcement que le budget permet ?
**Échéance :** réponse le 11/12/2026, règle arrêtée avant les premiers bulletins de la saison (fin mai 2027), bilan en octobre 2027 puis sur trois saisons.
**Périmètre :** département 69 ; règle calibrée sur les 12 départements d'Auvergne-Rhône-Alpes, faute d'assez de feux dans le Rhône seul.

## 2. Objectif chiffré

Faire passer la part des feux de plus d'1 ha de la saison survenus un jour renforcé de 17 % (renfort réservé au niveau 3) à au moins 70 % (renfort dès le niveau 2), lue sur trois saisons cumulées, avec une enveloppe de jours dimensionnée sur la distribution des étés. Détail et test contre le bruit : `kpi/02_fiches_indicateurs.md`, § 1.

C'est un **objectif de conception de la règle**, pas un objectif de performance des équipes : la couverture découle du seuil choisi et de la météo de l'été. Dans le Rhône seul, le point de départ au seuil 3 est de 1 feu sur 40 (2006-2025), dont 35 en 2015 ; le chiffre régional reste la référence.

## 2 bis. Recommandation

Déclencher dès le **niveau 2** à J+1, dans une **enveloppe de jours de niveau 2 votée avant la saison** (proposition : 38 jours, le maximum observé de 2006 à 2025), avec réexamen obligatoire au-delà de 38 jours de renfort cumulés. Options comparées, prix d'un feu couvert (13 jours au niveau 2, 128 au niveau 1), rendement de chaque enveloppe et questions au SDMIS : `docs/note_decision.md`. Simulation interactive : page « 3 · Nos recommandations » du tableau de bord. Le coût reste exprimé en jours tant que le coût d'une journée (M-5) n'est pas connu.

**Règles d'action** : `docs/matrice_decision.md` (cinq règles « si… alors… », avec propriétaire et échéance).

**Réponse aux constats des chefs de centre** : 93 % des jours de niveau ≥ 2 sans feu ≥ 1 ha ; 29 % des feux d'été ≥ 1 ha un jour de niveau 1. L'indice mesure un danger, pas des feux : tout seuil est un arbitrage jours contre feux couverts.

**Retour sur investissement** : seuil de rentabilité = un feu couvert doit éviter plus que le coût de 11 journées de renfort (Rhône) ; bilan le 15/10/2027 ; effet mesuré sur trois saisons (2029). Détail : `docs/note_decision.md`, § 6.

## 2 ter. Prévisions

| Question | Méthode | Résultat (Rhône) | Validation |
|---|---|---|---|
| Combien de jours de renfort en 2027 ? | loi binomiale négative avec tendance, 68 saisons 1959-2026, 20 000 tirages | médiane 15 jours ; 8 étés sur 10 entre 1 et 55 ; 19 % de risque de dépasser 38 jours | intervalle à 80 % juste 31 fois sur 36 (1991-2026) |
| À ce rythme, où va la saison ? | analogues pondérés par le cumul à la même date | fin de saison, risque d'alerte, date d'épuisement de l'enveloppe | au 15 juillet : 30 fois sur 36, erreur 6 jours |
| Un modèle choisit-il mieux les jours ? | régression logistique, 11 variables météo, test 2020-2025 | 88 % des feux couverts au lieu de 80 %, mêmes jours | AUC 0,87 contre 0,85 ; en test parallèle en 2027 |

Code : `kpi/prevision.py` (utilisé tel quel par le tableau de bord) et `kpi/calcul_seance3.py`, § 6.

## 3. Indicateurs

Chaque ligne renvoie à la fiche. Saison : du 4 juin au 1er octobre. Feu significatif : au moins 1 ha (journal, D-08).

| Indicateur | Rôle | Formule | Référence | Bruit (variation d'un été à l'autre) | Seuil d'alerte | Fiche |
|---|---|---|---|---|---|---|
| **R(s)** Rendement | KPI de décision | R(s) = F(s) ÷ J(s) | 0,064 feu par jour-département (région, médiane 2006-2024) | jusqu'à 0,13 | au-dessus de 0,19 sur une saison | `kpi/02_fiches_indicateurs.md`, § 4.3 |
| **C(s)** Couverture | pilotage | C(s) = F(s) ÷ F saison | 68,6 % au seuil 2 (région) ; cible ≥ 70 % sur trois saisons | jusqu'à 29 points (étés de 10 feux ou plus) | sous 40 % (vigilance sous 53 %) | § 4.2 |
| **J(s)** Jours de renforcement | pilotage | nombre de jours cibles où `niveau_j1` ≥ s | Rhône, seuil 2 : 13 jours (médiane des 5 étés précédents) | jusqu'à 35 jours | plus de 38 jours dans la saison | § 4.1 |
| **P(s)** Précision | pilotage (dérivé) | jours renforcés avec au moins un feu ≥ 1 ha ÷ J(s) | 7,1 % au seuil 2 (bulletins 2024-2025) | non estimable sur 20 étés | à fixer en 2027 | § 5 |
| Part des feux hors fenêtre | contexte | feux ≥ 1 ha hors saison ÷ feux ≥ 1 ha | 59 % (région, médiane annuelle) ; 56 % sur 20 saisons cumulées | jusqu'à 54 points | aucun (suivi) | § 5 |
| Feux ≥ 1 ha pour 100 000 ha boisés | contexte | feux de saison ÷ hectares boisés × 100 000 | 0,74 (région) ; non estimable dans le Rhône | écart-type de 1,1 | aucun (suivi) | § 5 |

## 4. Attribution

Groupe de comparaison (Allier, Loire, Puy-de-Dôme), période (avant 2016-2025, après 2027-2029) et règle de lecture : `kpi/03_attribution.md`.

## 5. Décisions et vocabulaire

Journal : `docs/decisions.md`. Glossaire : `docs/glossaire.md`.
