# Glossaire du projet (v2, 07/12/2026)

Ce glossaire fixe le sens de chaque mot **dans ce projet**. Pour chaque terme, on donne la définition retenue, sa source et ce qui reste à vérifier. Il reprend les termes inconnus des quatre analyses individuelles.

| Terme | Définition retenue dans le projet | Source / statut |
|---|---|---|
| **SDMIS 69** | Service départemental-métropolitain d'incendie et de secours. Il couvre le département du Rhône (69D) et la Métropole de Lyon (69M). Le sujet écrit « SMDIS 69 », ce qui est une coquille. | Commande. Les collectivités 69D et 69M figurent dans le COG 2026 (`v_ctcd_2026.csv`). |
| **Météo des forêts** | Bulletin public de Météo-France qui donne un niveau de danger « feux de forêt » par département, de 1 à 4, pour le lendemain (J+1) et le surlendemain (J+2). Il est émis chaque jour pendant la saison des feux. Ce n'est **pas** une prévision de départs de feu. | Fiche de jeu de données data.gouv.fr ; fichiers ouverts le 17/11 (voir la fiche source). |
| **Niveau de danger** | Valeur entière de 1 à 4 : 1 faible, 2 modéré, 3 élevé, 4 très élevé. C'est un niveau départemental, pas une valeur d'indice continue. | data.gouv.fr. Les fichiers ne contiennent que les niveaux 1 à 4. |
| **Jour cible** | Jour auquel s'applique un niveau : date d'émission + 1 pour `niveau_j1`, + 2 pour `niveau_j2`. La colonne `date` des fichiers est la date d'**émission**. | Fiche Météo des forêts. |
| **Seuil de déclenchement** | Niveau J+1 minimal à partir duquel le dispositif renforcé est activé dans un territoire. Exemple : « seuil modéré » signifie un renforcement les jours de niveau 2, 3 et 4. | Commande. Seuil actuel du SDMIS **inconnu** (question ouverte Q-02). |
| **Dispositif renforcé** | Moyens ajoutés au dispositif courant les jours de danger : patrouilles, guet, prépositionnement de groupes. | Commande. Composition et coût par jour **à obtenir** du SDMIS. |
| **Feu de forêt (BDIFF)** | Incendie enregistré dans la BDIFF, au sens du type de feu « F » de l'export. Il peut toucher la forêt, d'autres terres boisées ou des surfaces naturelles non boisées : l'export ventile la surface entre ces catégories. | Export BDIFF du 17/11 (critère « Type de feu : F »). Définitions détaillées dans `Définitions.pdf` du zip, **non vérifiées** : le fichier n'a pas encore été relu. |
| **Départ de feu** | Une ligne de la BDIFF, ou une intervention « feu de végétation » du SDMIS. La date retenue est la **date de première alerte**. | BDIFF, colonne « Date de première alerte ». |
| **Feu significatif** | Feu dont la surface parcourue atteint au moins 1 ha (définition provisoire). | Proposition du groupe, à valider avec la direction. |
| **Journée-département** | Une ligne de calendrier « département × jour cible » pendant la saison du bulletin. C'est l'unité de comptage des jours de renforcement. | Analyses individuelles. |
| **Couverture d'un seuil** | Part des feux (ou des feux significatifs, ou de la surface) survenus un jour où le niveau J+1 atteignait le seuil. | Analyses individuelles. |
| **Fausse alerte** | Journée-département où le seuil est atteint sans aucun départ de feu. Ce n'est pas une erreur de l'indice, qui mesure un danger et non une probabilité de feu. C'est un coût de renforcement « inutile » a posteriori. | Analyses individuelles. |
| **Feu non couvert** | Feu survenu un jour où le niveau J+1 était sous le seuil, ou hors de la période de publication du bulletin. | Analyses individuelles. |
| **Hors saison** | Période sans bulletin Météo des forêts. Les données montrent des émissions du 03/06 au 30/09 en 2024-2025 et du 28/05 au 05/10 en 2026. | Fichiers MdF ouverts le 17/11. |
| **Emprise** | Territoire couvert par une donnée : Rhône, région Auvergne-Rhône-Alpes (84) ou France métropolitaine (96 départements dans la Météo des forêts). | Cours S1. |
| **Grain** | Ce que représente une ligne. Exemples : « un feu » (BDIFF) ; « un département × un jour d'émission » (Météo des forêts) ; « une commune » (COG). | Cours S1. |
| **Millésime (COG)** | Année de référence du Code officiel géographique. Les fusions de communes changent les codes chaque 1er janvier. | Cours S1, piège « référentiel ». Contrôlé le 17/11 : 25 codes BDIFF absents du COG 2026. |
| **Source de vérité** | Source retenue quand deux sources se contredisent sur une même donnée. Le choix par donnée est fait dans la matrice. | Cours S1. |
| **Proxy** | Donnée de remplacement, moins exacte, utilisée quand la donnée idéale manque. Son biais est documenté. | Cours S1. |
| **Vérité à date** | Valeur telle qu'elle était connue à une date donnée. Pour la Météo des forêts, c'est le niveau publié la veille, jamais une valeur recalculée après coup. | Cours S2. |
| **Période équivalente** | Même fenêtre de l'année (ici du 4 juin au 1er octobre), dans les années précédentes. On ne compare jamais juin à août. | Cours S3. |
| **Situation de référence** | Valeur de comparaison d'un indicateur : médiane des étés équivalents de l'historique retenu. | Cours S3 ; choix dans `kpi/02_fiches_indicateurs.md`. |
| **Tendance** | Évolution de long terme d'une série. Testée par le test de Mann-Kendall ; pente estimée par Theil-Sen. Jours de danger : +13 jours-département par été (p = 0,03). | Cours S3 ; calcul du 07/12. |
| **Saisonnalité** | Motif qui se répète chaque année : peu de feux en juin, le maximum en août, un second pic de février à avril. | Cours S3. |
| **Résidu** | Ce qui reste d'une série après retrait de la tendance et de la saisonnalité. C'est le signal qui intéresse, mêlé de bruit. | Cours S3. |
| **Bruit** | Variation habituelle d'un indicateur d'un été à l'autre, observée sur l'historique retenu. Mesurée par l'écart-type et par la plus forte variation. | Cours S3. |
| **Historique retenu** | Années utilisées pour estimer le bruit : la plus ancienne année de départ sans tendance significative (Mann-Kendall p > 0,10), avec au moins dix étés. | Journal D-11. |
| **Effectif fiable** | Saison comptant au moins 10 feux ≥ 1 ha. Sous ce seuil, une couverture est notée « non concluante ». | Journal D-13. |
| **Non estimable** | Indicateur dont l'effectif est trop faible pour une valeur par été (Rhône : 15 étés sur 20 sans feu ≥ 1 ha). Publié sur 20 étés cumulés. | Journal D-13. |
| **Intervalle de Wilson** | Intervalle à 95 % d'une proportion, utilisé pour une couverture. Exemple : 38 feux sur 47, soit 81 % (67 à 90 %). | Calcul du 07/12. |
| **IFM (indice forêt météo)** | Indice canadien de danger d'incendie calculé chaque jour à partir de la température, de l'humidité, du vent et de la pluie. Recalculé depuis 1958 avec les données SAFRAN de Météo-France. | Fiche SAFRAN ; `pipeline/ifm.py`. |
| **Niveau reconstitué** | Niveau 2 ou 3 d'un jour d'avant 2024, déduit de l'IFM du jour comparé à un seuil par département calibré sur les bulletins 2024-2026. Proxy du niveau publié. | Journal D-12. |
| **Seuil d'alerte** | Valeur d'un indicateur au-delà de la plus forte variation habituelle de l'historique retenu, liée à une action écrite. Ne se confond pas avec le seuil de déclenchement (niveau du bulletin). | Cours S3 ; fiches. |
| **Cible** | Valeur à atteindre, chiffrée et datée, avec sa méthode de fixation (historique, comparative, normative ou politique). | Cours S2 et S3. |
| **Attribution** | Raisonnement qui isole la variation causée par l'action évaluée, au-delà de la variation naturelle. Une corrélation dans le temps ne la prouve pas. | Cours S3. |
| **Groupe de comparaison** | Territoires non concernés par l'action mais comparables (météo, risque, couvert, histoire des feux, manière de déclarer). Choisi avant de regarder les résultats. | `kpi/03_attribution.md` ; journal D-14. |
| **Différence de différences** | Variation du territoire traité moins variation des territoires comparables. | `kpi/03_attribution.md`. |
| **Placebo** | La même comparaison rejouée sur le passé, quand aucune action n'avait eu lieu. Sa dispersion donne le bruit de l'attribution. | `kpi/03_attribution.md`, § 5. |
| **Jour renforcé (jour traité)** | Jour où le dispositif renforcé a été effectivement déclenché. Sa trace doit être tenue par le SDMIS (demande M-13). | `kpi/03_attribution.md`. |
| **Enveloppe de jours** | Nombre de jours de renfort au niveau 2 que la direction accepte de financer par saison, fixé avant la saison. Les jours de niveau 3 restent toujours renforcés ; les jours de niveau 2 sont consommés dans l'ordre d'arrivée. | `docs/note_decision.md` ; journal D-21, D-22. |
| **Prix d'un feu couvert** | Nombre de jours de renfort d'un niveau donné pour un feu ≥ 1 ha couvert (jours ÷ feux). 128 jours au niveau 1, 13 au niveau 2, 5 au niveau 3 (région, 2006-2025). | `kpi/02_fiches_indicateurs.md`, § 7. |
| **Matrice de décision** | Tableau de règles « si [indicateur] franchit [seuil] sur [période], alors [propriétaire] [action] avant [échéance] », avec zones vert, orange, rouge. | Polycopié KPI, § 12 ; `docs/matrice_decision.md`. |
| **Seuil de rentabilité du renfort** | Coût qu'un feu couvert doit éviter pour que le renfort soit rentable : jours de renfort par feu couvert × coût d'une journée (11 jours dans le Rhône au niveau 2). | `docs/note_decision.md`, § 6. |
| **Loi binomiale négative** | Loi d'un nombre de jours (ici par saison) dont la variance dépasse la moyenne : elle décrit des étés très inégaux. Sa moyenne suit ici une tendance log-linéaire. | `kpi/prevision.py` ; journal D-29. |
| **Méthode des analogues** | Prolonger la saison en cours avec chaque saison passée, en donnant plus de poids à celles qui avaient le même cumul à la même date. | `kpi/prevision.py` ; journal D-30. |
| **Backtest (validation a posteriori)** | Rejouer une prévision sur le passé en n'utilisant que l'information disponible à l'époque, pour vérifier qu'elle tient ses promesses (par exemple : l'intervalle à 80 % contient la valeur réelle 8 fois sur 10). | `s3_backtest_annuel.csv`, `s3_backtest_saison.csv`. |
| **Intervalle de prévision à 80 %** | Fourchette dans laquelle la valeur future tombe 8 fois sur 10 si le modèle est juste. | Tableau de bord, étapes 5 et 7. |
| **Humidité du sol (SWI)** | Indice d'humidité des sols de la réanalyse SAFRAN-ISBA ; variable la plus utile du modèle de probabilité de feu. | `s3_modele_coefficients.csv`. |
