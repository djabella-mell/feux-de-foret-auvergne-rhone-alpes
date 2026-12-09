# Note de décision · Saison feux 2027

**À :** direction départementale du SDMIS 69 · **De :** groupe G12 (MD5 HETIC) · **Date :** 09/12/2026 · **Réponse attendue :** 11/12/2026

Cette note traduit les résultats du dossier en options de décision. Elle n'ajoute aucune donnée : chaque chiffre vient de `kpi/resultats/` (script `kpi/calcul_seance3.py`) ou des fiches `kpi/02_fiches_indicateurs.md` et `kpi/03_attribution.md`. Le coût est exprimé **en jours de renfort** : le coût d'une journée n'a pas été communiqué (demande M-5). La page « 0 · La décision » du tableau de bord convertit les jours en euros dès que ce montant est saisi.

---

## 1. La recommandation en une phrase

**Déclencher le dispositif renforcé dès le niveau 2 (modéré) de la Météo des forêts à J+1, dans une enveloppe de jours de niveau 2 votée avant la saison, avec un réexamen obligatoire au-delà de 38 jours de renfort.**

## 2. Pourquoi le niveau 2, et pas un autre

| Option | Feux ≥ 1 ha couverts, région (632 feux, 2006-2025) | Feux ≥ 1 ha couverts, Rhône (40 feux) | Verdict |
|---|---|---|---|
| Seuil 4 (très élevé) | 0 | 0 | **Écartée** : aucun jour de niveau 4 dans le Rhône sur 371 bulletins (2024-2026). Revient à ne jamais renforcer. |
| Seuil 3 (élevé) | 17 % (110 feux) | 1 feu | **Insuffisante** : laisse passer plus de quatre feux sur cinq. |
| **Seuil 2 (modéré)** | **71 %** (446 feux) | 25 feux | **Retenue.** |
| Seuil 1 (faible) | 100 % par construction | 40 feux | **Écartée** : renforcer tout l'été, ce que la commande exclut. |

Le prix d'un feu couvert, en jours de renfort (région, 2006-2025, niveau reconstitué) :

| Jour de niveau… | Jours | Feux ≥ 1 ha | Un feu couvert tous les… |
|---|---|---|---|
| 1 | 23 801 | 186 | **128 jours** |
| 2 (hors niveau 3) | 4 490 | 336 | **13 jours** |
| 3 | 509 | 110 | **5 jours** |

Un jour de niveau 2 est presque dix fois plus utile qu'un jour de niveau 1 ; c'est là que s'arrête le renfort raisonnable. Dans le Rhône, le même calcul donne 11 jours par feu au niveau 2 et 141 au niveau 1.

Sur les deux seules saisons de bulletins réels (2024-2025, 47 feux), le seuil 2 couvre 81 % des feux et le seuil 3, 11 %. Le chiffre de planification reste **71 %** : il repose sur vingt saisons, et la reconstitution sous-estime la couverture d'environ 10 points.

## 3. Ce que coûte le niveau 2 dans le Rhône, en jours

| Option | Été médian | Été chaud (9 étés sur 10) | Pire été 2006-2025 | Saison 2026 |
|---|---|---|---|---|
| Seuil 3 seul | 0 | 1 | 10 | 14 |
| Seuil 2 sans plafond | 10 | 37 | 38 | **84** (83 au bulletin réel) |
| Seuil 2, enveloppe de 38 jours de niveau 2 | 10 | 37 | 38 | 52 |

Jours de saison (4 juin au 1er octobre), niveau reconstitué depuis l'indice forêt météo SAFRAN (`kpi/resultats/s3_enveloppe.csv`).

**Lecture.** Jusqu'en 2025, le seuil 2 n'a jamais demandé plus de 38 jours dans le Rhône. En 2026, il en aurait demandé 84 : plus du double de tout ce qui a été observé. Le budget ne se décide donc pas sur un été moyen, mais sur le nombre de jours que la direction accepte de payer quand l'été sort de l'historique. **Budget saisonnier = jours × coût d'une journée (M-5).**

## 4. Ce que chaque enveloppe achète

L'enveloppe est consommée dans l'ordre d'arrivée des jours de niveau 2, sans connaître la suite de la saison ; les jours de niveau 3 sont toujours renforcés.

| Enveloppe (jours de niveau 2 par saison) | 0 | 10 | 20 | 30 | 38 | 60 | sans plafond |
|---|---|---|---|---|---|---|---|
| Feux couverts, région | 17 % | 30 % | 42 % | 52 % | 57 % | 69 % | 71 % |
| Feux couverts, Rhône (sur 40) | 1 | 12 | 22 | 23 | 25 | 25 | 25 |
| Saisons où l'enveloppe est épuisée, Rhône | 90 % | 45 % | 30 % | 15 % | 0 % | 0 % | 0 % |

Dans la région, l'enveloppe s'applique à chaque département. Dans le Rhône, 35 des 40 feux datent de 2015 : la ligne du Rhône décrit surtout cette saison-là et ne doit être lue que comme un ordre de grandeur.

**Proposition.** Une enveloppe de **38 jours de niveau 2** aurait suffi à chaque saison de 2006 à 2025, sans perte de couverture. Elle a deux mérites : elle se finance à l'avance sur un été chaud connu, et elle oblige à une décision explicite si l'été ressemble à 2026. L'enveloppe exacte est un choix budgétaire de la direction : le tableau ci-dessus en donne le rendement.

## 5. Pendant la saison : la règle d'action

| Signal | Seuil | Action |
|---|---|---|
| Jours de renfort cumulés (tous niveaux), compté chaque matin | plus de **38 jours** | Le directeur départemental réexamine l'enveloppe : prolonger au niveau 2 ou réserver la fin de saison au niveau 3. En 2026, ce cap aurait été franchi le **30 juillet**. |
| Enveloppe de niveau 2 épuisée avant ce seuil | — | Même réexamen. |
| Couverture de la saison (feux de 10 ou plus) | sous **40 %** (vigilance sous 53 %) | Vérifier d'abord la mesure, puis revoir le seuil avant la saison suivante. |

## 6. Où renforcer en priorité

20 communes du Rhône sont boisées à 40 % ou plus **et** à plus de 4 km de la caserne la plus proche (à vol d'oiseau). Elles portent 20 % de la forêt du département, au nord-ouest (Claveisolles, Cenves, Joux, Marchampt, Ranchal, Propières, Chamelet, Saint-Didier-sur-Beaujeu, Rivolet, Vaux-en-Beaujolais…). Ce sont les candidates au prépositionnement les jours de niveau 2. **Limite :** ce repérage repose sur la forêt et la distance, pas sur des feux observés (la base nationale n'en voit presque aucun dans le Rhône) ; il doit être confirmé avec les interventions du SDMIS et des temps de trajet réels.

## 7. Ce que cette recommandation ne couvre pas

- **Les feux hors saison.** 56 % des feux ≥ 1 ha de la région (2006-2025) surviennent hors de la fenêtre du bulletin, dont 684 de février à avril. Le dispositif d'été ne les voit pas : une règle de printemps reste à étudier.
- **L'effet du renfort.** Couvrir un feu ne veut pas dire l'éviter. L'effet ne sera mesurable qu'avec le plan d'attribution (`kpi/03_attribution.md`), sur 2027-2029.

## 8. Ce que le SDMIS doit confirmer

| N° | Question | Ce qu'elle change |
|---|---|---|
| M-6 | Quel seuil appliquez-vous aujourd'hui ? | S'il s'agit déjà du niveau 2, la décision porte seulement sur l'enveloppe. |
| M-5 | Coût d'une journée de renfort, enveloppe 2027 ? | Traduit les jours en euros (saisie directe dans le tableau de bord). |
| M-1, M-2 | Interventions « feux de végétation » 2015-2026 ? | Mesure la couverture dans le Rhône, où la base nationale ne voit que 0,7 % des feux de végétation. |
| M-13 | Journal des jours renforcés en 2027 ? | Condition du bilan de saison et de l'attribution. |
