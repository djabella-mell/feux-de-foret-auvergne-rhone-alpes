# Matrice de décision · Saison feux 2027

Groupe G12 · 09/12/2026. Chaque indicateur de pilotage se termine par une règle écrite sur le modèle du polycopié (§ 12) :

> **Si** [indicateur] franchit [seuil] sur [période], **alors** [propriétaire] [action] **avant** [échéance].

Les seuils viennent de `kpi/02_fiches_indicateurs.md` (référence, bruit, seuil d'alerte) et de `docs/note_decision.md` (enveloppe). Les propriétaires sont des fonctions, à nommer par la direction du SDMIS.

## 1. Les règles

| # | Indicateur | Vert : on poursuit | Orange : on analyse | Rouge : on agit | Période | Propriétaire | Action prévue au rouge | Échéance |
|---|---|---|---|---|---|---|---|---|
| 1 | **J(2)** jours de renfort cumulés, tous niveaux | ≤ 23 jours | 24 à 38 jours | **> 38 jours** | saison en cours, compté chaque matin | Directeur départemental | Réexaminer l'enveloppe : prolonger au niveau 2, ou réserver la fin de saison au niveau 3 | sous 48 h (en 2026 : le 30 juillet) |
| 1 bis | **Projection en saison** : risque de franchir 38 jours (outil de projection, `kpi/prevision.py`) | < 50 % | **≥ 50 %** | — | chaque matin | Directeur départemental | Préparer la décision de réexamen avant le franchissement | avant le franchissement |
| 2 | **Enveloppe de niveau 2** consommée | jours restants | — | **épuisée** | saison en cours | Directeur départemental | Même réexamen que la règle 1 | sous 48 h |
| 3 | **C(2)** feux ≥ 1 ha couverts | ≥ 53 % | 40 à 53 % | **< 40 %** | saison terminée, si 10 feux ou plus | Responsable qualité des données, puis directeur départemental | Vérifier la mesure (définition, saisie, fenêtre) ; si elle est juste, revoir le seuil | bilan au 15 octobre ; seuil revu avant le 1er mai suivant |
| 4 | **R(2)** feux couverts par jour de renfort | ≤ 0,19 | — | **> 0,19** | saison terminée | Responsable qualité des données | Vérifier l'été (feu hors norme, saisie en lot) ; si confirmé, remonter à la direction | bilan au 15 octobre |
| 5 | **C(2) cumulée** sur trois saisons | ≥ 70 % | 60 à 70 % | **< 60 %** | 2027-2029 | Directeur départemental | Revoir la règle de déclenchement (seuil, échéance J+1 ou J+2, signal complémentaire) | avant la saison 2030 |

**D'où viennent les seuils.**
- Règle 1 bis : la projection rejouée sur 1991-2026 encadre le total réel 83 % du temps au 15 juillet ; un risque de 50 % ou plus signifie que l'alerte est plus probable qu'improbable.
- Règle 1 : 38 jours est le maximum observé dans le Rhône de 2006 à 2025 ; 23 jours est dépassé un été sur quatre (75e centile, 23,25 jours) : au-delà, l'été est chaud et l'on prépare la décision.
- Règle 3 : médiane de référence (68,6 %) moins la plus forte variation habituelle (29 points), soit 40 % ; vigilance à 53 % (médiane moins un écart-type de 16 points).
- Règle 4 : maximum observé sur 20 étés (0,194 en 2015). Pas de zone orange : la série est trop bruitée pour une alerte intermédiaire.
- Règle 5 : objectif de 70 % sur trois saisons ; le rouge à 60 % correspond à l'objectif moins deux fois l'erreur d'échantillonnage sur environ 100 feux (± 9 points).

## 2. Ce que la matrice ne déclenche pas

- **Pas de règle sur le nombre de feux ou la surface brûlée** : ils dépendent de l'été, pas de la règle. Une cible dessus pousserait à mal déclarer (Goodhart).
- **Pas de règle hors saison** : 56 % des feux ≥ 1 ha de la région tombent hors de la fenêtre du bulletin. Une règle de printemps est une étude à part, proposée pour 2028.

## 3. Garde-fous

1. La taille du feu significatif (1 ha) et la fenêtre de saison (4 juin au 1er octobre) sont figées avant l'été.
2. Chaque valeur de C est publiée avec son effectif ; sous 10 feux, elle est notée « non concluante ».
3. Un indicateur produit par un tiers accompagne C : les détections satellitaires (NASA FIRMS). Si C monte pendant que les détections montent aussi sans que les interventions suivent, on suspecte la mesure.
