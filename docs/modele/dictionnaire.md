# Dictionnaire de données — couche marts

Ce dictionnaire décrit, colonne par colonne, les tables de restitution que lisent le tableau de bord et les calculs d'indicateurs. Ces tables sont exportées en Parquet dans `data/marts/` (hors Git, D-06) :

- `pipeline/construire_entrepot.py` écrit les tables `fct_feux`, `fct_danger_jour`, `dim_departements`, `dim_communes_rhone`, `fct_sdis_feux_vegetation`, `fct_meteo_lyon_bron`, `dim_casernes`, `ref_presse_2026`, `_qualite_tests` et `_journal_sources` ;
- `pipeline/sources_longues.py` écrit les tables `fct_ifm_jour`, `ref_ifm_seuils`, `fct_ifm_ete`, `fct_ifm_validation`, `fct_feux_ifm`, `fct_firms_detections` et `ifm_station_lyon_bron`.

Le catalogue des jeux de données (producteur, licence, période, fichiers) est dans [catalogue.md](catalogue.md). Les couches bronze, raw, staging et intermediate sont décrites dans [entrepot-technique.md](entrepot-technique.md).

**Conventions**

- **Clé** : PK = clé primaire (identifie une ligne de façon unique) ; FK = clé étrangère (renvoie à une autre table) ; — = aucune.
- **Vide** : *oui* si la colonne peut être vide, et dans quel cas.
- **Origine** : `source.champ` d'origine, ou la règle de calcul.
- Préfixes des tables : `fct_` = faits (une ligne par événement ou par jour) ; `dim_` = dimensions (une ligne par objet de référence) ; `ref_` = tables de référence calculées ; `_` = tables techniques.

## 1. Relations entre les tables

```mermaid
erDiagram
    dim_departements ||--o{ fct_feux : "code_departement"
    dim_departements ||--o{ fct_danger_jour : "code_departement"
    dim_departements ||--o{ fct_sdis_feux_vegetation : "code_departement"
    dim_departements ||--o{ ref_ifm_seuils : "code_departement"
    dim_departements ||--o{ fct_ifm_ete : "code_departement"
    dim_departements ||--o{ fct_firms_detections : "code_departement"
    dim_communes_rhone ||--o{ fct_feux : "code_commune (69 seulement)"
    fct_danger_jour ||--o{ fct_feux : "(code_departement, jour) = (code_departement, date_alerte)"
    fct_feux ||--o| fct_feux_ifm : "feu_sk"
    ref_ifm_seuils ||--o{ fct_ifm_jour : "point"
    fct_ifm_jour ||--o{ fct_feux_ifm : "(code_departement, date) = (code_departement, date_alerte)"
    fct_danger_jour ||--o| fct_ifm_validation : "jour (69)"
    fct_danger_jour ||--o| fct_meteo_lyon_bron : "jour = date (69)"
```

| Relation | Clé côté « un » | Clé côté « plusieurs » | Cardinalité | Remarque |
|---|---|---|---|---|
| Département → feux | `dim_departements.code_departement` | `fct_feux.code_departement` | 1 à n | Code Insee à 2 caractères (`01`, `2A`, `69`). |
| Commune → feux | `dim_communes_rhone.code_commune` | `fct_feux.code_commune` | 1 à n | Seulement pour le 69. Le code d'un feu est ramené au COG 2026 par la table de passage (D-07). |
| Jour de danger → feux | `fct_danger_jour.(code_departement, jour)` | `fct_feux.(code_departement, date_alerte)` | 1 à n | Jointure sur le **jour cible** (émission + 1). Un feu hors saison n'a pas de jour de danger : `statut_bulletin` dit pourquoi. |
| Feu → feu avec IFM | `fct_feux.feu_sk` | `fct_feux_ifm.feu_sk` | 1 à 0..1 | Seuls les feux de la région d'au moins 1 ha sont dans `fct_feux_ifm`. |
| Seuils → IFM quotidien | `ref_ifm_seuils.point` | `fct_ifm_jour.point` | 1 à n | Un seuil par point départemental (`dep_xx`). Les deux points supplémentaires du Rhône n'ont pas de seuil propre. |
| IFM quotidien → feux avec IFM | `fct_ifm_jour.(code_departement, date)`, points `dep_xx` | `fct_feux_ifm.(code_departement, date_alerte)` | 1 à n | Le niveau reconstitué d'un feu est celui du point départemental, le jour de l'alerte. |
| Jour de danger (69) → validation, météo | `fct_danger_jour.jour` (69) | `fct_ifm_validation.jour`, `fct_meteo_lyon_bron.date` | 1 à 0..1 | Comparaison jour par jour, dans le Rhône seulement. |

**Clé de substitution `feu_sk`.** `md5('BDIFF|' || id_feu_bdiff)` : elle reste stable d'une exécution à l'autre. Elle est prête à recevoir les interventions du SDMIS (`md5('SDMIS|' || …)`), avec l'appariement prévu : même commune, date à ±1 jour, surface à ±20 %.

## 2. Faits

### fct_feux — un feu BDIFF (France, 2006-2025)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| feu_sk | VARCHAR | PK | Identifiant stable du feu dans l'entrepôt | hachage md5 | `md5('BDIFF|' || id_feu_bdiff)` | non |
| id_feu_bdiff | VARCHAR | — | Identifiant BDIFF | `année-numéro`, ex. `2022-1234` | BDIFF `Année` + `Numéro`, dédoublonné | non |
| annee | INTEGER | — | Année de l'alerte | 2006 à 2025 | `year(date_alerte)` | non |
| mois | INTEGER | — | Mois de l'alerte | 1 à 12 | `month(date_alerte)` | non |
| date_alerte | DATE | FK (jour) | Date de première alerte | date | BDIFF `Date de première alerte`, ramenée au jour | non |
| code_departement | VARCHAR | FK | Département du feu | code Insee | BDIFF `Département` | non |
| code_region | VARCHAR | — | Région du département | code Insee (84 = Auvergne-Rhône-Alpes) | COG 2026 `REG` | non |
| code_commune | VARCHAR | FK | Commune au COG 2026 | code Insee à 5 caractères | BDIFF `Code INSEE`, passé au COG 2026 | **oui** : 12 feux de code 83999 (commune inconnue) |
| code_ctcd | VARCHAR | — | Collectivité : Rhône ou Métropole de Lyon | `69D`, `69M` ; autre code ailleurs | COG 2026 `CTCD` | oui, si la commune est inconnue |
| surface_ha | DOUBLE | — | Surface parcourue | ha, > 0 | BDIFF `Surface parcourue (m2)` ÷ 10 000 | non (règle Q-BDF-03) |
| niveau_j1 | INTEGER | — | Niveau prévu la veille pour le jour du feu | 1 à 4 | Météo des forêts `niveau_j1` | **oui** : avant 2024 ou hors saison |
| niveau_j2 | INTEGER | — | Niveau prévu l'avant-veille | 1 à 4 | Météo des forêts `niveau_j2` | oui, comme `niveau_j1` |
| statut_bulletin | VARCHAR | — | Raison de la présence ou de l'absence de niveau | `niveau disponible`, `année sans bulletin`, `hors saison du bulletin`, `département hors Météo des forêts` | règle de `int_feux__danger` | non |

### fct_danger_jour — un département × un jour cible (2024-2026)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| code_departement | VARCHAR | PK, FK | Département | code Insee | Météo des forêts `num_dep`, complété à 2 caractères | non |
| jour | DATE | PK | Jour auquel s'applique le niveau (jour cible) | date | date d'émission + 1 (J+1) ou + 2 (J+2) | non |
| code_region | VARCHAR | — | Région | code Insee | COG 2026 | non |
| annee | INTEGER | — | Année du jour cible | 2024 à 2026 | `year(jour)` | non |
| niveau_j1 | INTEGER | — | Niveau publié la veille | 1 faible, 2 modéré, 3 élevé, 4 très élevé | Météo des forêts `niveau_j1` | oui, le dernier jour de chaque saison (couvert seulement par le J+2 du dernier bulletin) |
| niveau_j2 | INTEGER | — | Niveau publié l'avant-veille | 1 à 4 | Météo des forêts `niveau_j2` | oui, le premier jour de chaque saison (pas de bulletin l'avant-veille) |

### fct_sdis_feux_vegetation — un SDIS × une année (2008-2024)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| annee | INTEGER | PK | Année | 2008 à 2024 | statistiques DGSCGC | non |
| code_departement | VARCHAR | PK, FK | Département du SDIS | code Insee | DGSCGC, code du SIS | non |
| libelle_departement | VARCHAR | — | Nom du département | texte | COG 2026 | non |
| code_region | VARCHAR | — | Région | code Insee | COG 2026 | non |
| feux_vegetation | INTEGER | — | Interventions pour feux de végétation (forêts, chaumes, talus, jardins) | interventions par an | DGSCGC « feux de végétations » | **oui** : non détaillé en 2010-2013 (Q-SIS-03) |
| incendies | INTEGER | — | Interventions pour incendie, toutes catégories | interventions par an | DGSCGC | non |
| feux_bdiff | INTEGER | — | Feux BDIFF du département la même année | feux | `count(*)` sur la BDIFF | non (0 si aucun) |
| feux_bdiff_1ha | INTEGER | — | Feux BDIFF d'au moins 1 ha | feux | idem, surface ≥ 10 000 m² | non |

Les SIS qui ne sont pas des SDIS départementaux (bataillons, brigades) sont exclus (`sis_hors_sdis`).

### fct_meteo_lyon_bron — un jour à la station de Lyon-Bron (depuis 1991)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| date | DATE | PK | Jour d'observation | date | Météo-France, station 69029001 | non |
| annee, mois | INTEGER | — | Année, mois | — | calculés | non |
| tmax_c | DOUBLE | — | Température maximale | °C | Météo-France `TX` | oui (moins de 2 % par an, Q-MET-02) |
| pluie_mm | DOUBLE | — | Cumul de pluie | mm | Météo-France `RR` | oui |
| pluie_10j_mm | DOUBLE | — | Cumul de pluie sur 10 jours glissants | mm | somme glissante | oui, en début de série |
| chaleur_seche | BOOLEAN | — | Jour d'au moins 30 °C après 10 jours avec moins de 1 mm de pluie | vrai, faux | règle écrite | non |
| jour_tx30 | BOOLEAN | — | Température maximale d'au moins 30 °C | vrai, faux | `tmax_c ≥ 30` | non |
| niveau_mdf_69 | INTEGER | FK (jour) | Niveau J+1 du Rhône ce jour-là | 1 à 4 | `fct_danger_jour` | oui, hors saison et avant 2024 |

### fct_ifm_jour — un point SAFRAN × un jour (1958-2026)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| point | VARCHAR | PK, FK | Point de la réanalyse | `dep_xx` (un par département), `69_claveisolles`, `69_saint_martin_en_haut` | `pipeline/points_safran.json` | non |
| code_departement | VARCHAR | FK | Département du point | code Insee | idem | non |
| commune_point | VARCHAR | — | Commune du point | texte | idem | non |
| date | DATE | PK | Jour | depuis le 01/08/1958 | SAFRAN, axe `t` | non |
| t_moy_c, t_max_c, t_min_c | DOUBLE | — | Températures moyenne, maximale, minimale | °C | SAFRAN `T_Q`, `TSUP_H_Q`, `TINF_H_Q` | non |
| hu_moy_pct | DOUBLE | — | Humidité relative moyenne | % | SAFRAN `HU_Q` | non |
| hu_midi_pct | DOUBLE | — | Humidité de midi estimée (entrée de l'IFM) | % | estimée à partir de `HU_Q`, `T_Q`, `TSUP_H_Q` (`ifm.humidite_midi`) | non |
| vent_ms | DOUBLE | — | Vent moyen | m/s | SAFRAN `FF_Q` | non |
| pluie_mm, neige_mm | DOUBLE | — | Précipitations liquides, solides | mm | SAFRAN `PRELIQ_Q`, `PRENEI_Q` | non |
| swi_pct | DOUBLE | — | Indice d'humidité des sols | % | SAFRAN `SWI_Q` | non |
| ffmc, dmc, dc | DOUBLE | — | Codes d'humidité des combustibles fins, de l'humus, de sécheresse | sans unité | méthode de Van Wagner (1987), `pipeline/ifm.py` | non |
| isi, bui | DOUBLE | — | Indices de propagation initiale et de combustible disponible | sans unité | idem | non |
| ifm | DOUBLE | — | Indice forêt météo reconstitué | sans unité, ≥ 0 | idem | non |
| _fichier_source | VARCHAR | — | Fichier d'origine (traçabilité) | chemin sous `data/bronze/` | — | non |

### fct_feux_ifm — un feu de la région d'au moins 1 ha, avec le danger reconstitué

Mêmes colonnes que `fct_feux`, sauf `date`, restreintes à `code_region = '84'` et `surface_ha ≥ 1`, plus :

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| ifm | DOUBLE | — | IFM reconstitué du point départemental le jour de l'alerte | sans unité | `fct_ifm_jour` | non |
| eq_niveau2 | BOOLEAN | — | Le jour aurait été de niveau 2 ou plus | vrai, faux | `ifm ≥ ref_ifm_seuils.seuil_ifm_niveau2` | non |
| eq_niveau3 | BOOLEAN | — | Le jour aurait été de niveau 3 ou plus | vrai, faux | `ifm ≥ ref_ifm_seuils.seuil_ifm_niveau3` | non |

### fct_ifm_ete — un été × un point départemental

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| annee | INTEGER | PK | Été | 1959 à 2026 | — | non |
| code_departement | VARCHAR | PK, FK | Département | code Insee | — | non |
| jours | INTEGER | — | Jours de l'été comptés | 1er juin au 30 septembre (D-28 : ce n'est pas la fenêtre des indicateurs) | — | non |
| jours_eq_niveau2, jours_eq_niveau3 | INTEGER | — | Jours d'IFM au-dessus du seuil équivalent | jours | `fct_ifm_jour` × `ref_ifm_seuils` | non |
| ifm_moyen | DOUBLE | — | IFM moyen de l'été | sans unité | moyenne | non |

### fct_ifm_validation — un jour de saison dans le Rhône (2024-2026)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| jour | DATE | PK, FK | Jour cible | date | `fct_danger_jour` | non |
| niveau_j1, niveau_j2 | INTEGER | — | Niveaux publiés | 1 à 4 | Météo des forêts | non |
| ifm | DOUBLE | — | IFM reconstitué moyen des trois points du Rhône | sans unité | `fct_ifm_jour` | non |

### fct_firms_detections — une détection satellitaire de végétation (région, 2000-2025)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| capteur | VARCHAR | — | Satellite | `MODIS`, `VIIRS S-NPP` | nom du fichier | non |
| date | DATE | — | Jour d'acquisition | date | FIRMS `acq_date` | non |
| heure | VARCHAR | — | Heure d'acquisition (UTC) | `HHMM` | FIRMS `acq_time` | non |
| latitude, longitude | DOUBLE | — | Position | degrés WGS84 | FIRMS | non |
| code_departement | VARCHAR | FK | Département qui contient le point | code Insee | jointure spatiale avec ADMIN EXPRESS | non |
| confiance | VARCHAR | — | Confiance de la détection | MODIS : 0 à 100 ; VIIRS : `l`, `n`, `h` | FIRMS `confidence` | non |
| puissance_mw | DOUBLE | — | Puissance radiative du feu | MW | FIRMS `frp` | non |
| jour_nuit | VARCHAR | — | Passage de jour ou de nuit | `D`, `N` | FIRMS `daynight` | non |
| _fichier_source | VARCHAR | — | Fichier d'origine | chemin | — | non |

Seules les détections de type 0 (feu de végétation présumé) sont gardées. Une détection n'est pas un feu (glossaire).

### ifm_station_lyon_bron — contrôle indépendant de la reconstitution (depuis 1981)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| date | DATE | PK | Jour | date | Météo-France, station 69029001 | non |
| tmax_c, pluie_mm, vent_moyen_ms | DOUBLE | — | Température maximale, pluie, vent moyen | °C, mm, m/s | Météo-France | oui |
| hu_min_pct | DOUBLE | — | Humidité minimale observée | % | Météo-France `UN` | oui |
| ifm_station | DOUBLE | — | IFM calculé avec l'humidité mesurée | sans unité | `pipeline/ifm.py` | oui, si une entrée manque |

## 3. Dimensions et références

### dim_departements — un département

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| code_departement | VARCHAR | PK | Département | code Insee | COG 2026 `DEP` | non |
| libelle_departement | VARCHAR | — | Nom | texte | COG 2026 `LIBELLE` | non |
| code_region, libelle_region | VARCHAR | — | Région | code Insee, texte | COG 2026 | non |
| surface_boisee_ha | DOUBLE | — | Surface de forêt (postes FF, FO, FP) | ha | BD Forêt V2 × ADMIN EXPRESS | **oui** : hors des 12 départements de la région (BD Forêt non chargée) |
| surface_ha | DOUBLE | — | Surface du département | ha | ADMIN EXPRESS COG | oui, comme ci-dessus |
| population | INTEGER | — | Population municipale | habitants | ADMIN EXPRESS COG | non |

### dim_communes_rhone — une commune du 69 (266 communes)

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| code_commune | VARCHAR | PK | Commune | code Insee | COG 2026 | non |
| libelle_commune | VARCHAR | — | Nom | texte | COG 2026 | non |
| code_ctcd | VARCHAR | — | Rhône (208 communes) ou Métropole (58) | `69D`, `69M` | COG 2026 `CTCD` | non |
| population | INTEGER | — | Population municipale | habitants | ADMIN EXPRESS COG | non |
| surface_ha, surface_foret_ha, surface_lande_ha | DOUBLE | — | Surfaces de la commune, de forêt, de lande | ha | BD Forêt V2 × ADMIN EXPRESS (contrôle à 0,1 %, Q-CONS-10) | non |
| taux_boisement | DOUBLE | — | Part de forêt | 0 à 1 | `surface_foret ÷ surface_commune` | non |
| risque_feu_ddrm | BOOLEAN | — | Commune classée « feu de forêt » dans GASPAR | vrai, faux | GASPAR | non |
| geojson | VARCHAR | — | Contour simplifié à 50 m, pour la carte | GeoJSON WGS84 | ADMIN EXPRESS COG | non |
| feux_bdiff_2006_2025 | INTEGER | — | Feux BDIFF de la commune | feux | `fct_feux` | non (0 si aucun) |
| surface_brulee_ha_2006_2025 | DOUBLE | — | Surface BDIFF brûlée | ha | `fct_feux` | non (0) |

### dim_casernes — un site du SDMIS

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| id_site | INTEGER | PK | Identifiant du site | entier | data.grandlyon.com `numero_identification` | non |
| nom_site | VARCHAR | — | Nom officiel | texte | `nom_officiel_site` | non |
| cis | VARCHAR | — | Centre d'incendie et de secours | texte | `cis` | oui |
| groupement | VARCHAR | — | Groupement territorial | texte | `groupement` | oui |
| commune | VARCHAR | — | Commune du site (libellé, pas de code) | texte | `commune` | non |
| territoire | VARCHAR | — | Référencement territorial | texte | `referencement` | oui |
| lon, lat | DOUBLE | — | Position | degrés WGS84 | `geometrie_geojson` | non (contrôle d'emprise Q-CAS-01) |

La commune est un libellé : la jointure vers `dim_communes_rhone` n'est pas faite par code. C'est une limite connue.

### ref_ifm_seuils — un département de la région

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| code_departement | VARCHAR | PK, FK | Département | code Insee | — | non |
| point | VARCHAR | FK | Point départemental | `dep_xx` | — | non |
| jours_bulletin | INTEGER | — | Jours de bulletin comparés (2024-2026) | jours | `fct_danger_jour` × `fct_ifm_jour` | non |
| jours_niveau2, jours_niveau3 | INTEGER | — | Jours annoncés de niveau 2 ou plus, de niveau 3 ou plus | jours | Météo des forêts | non |
| seuil_ifm_niveau2, seuil_ifm_niveau3 | DOUBLE | — | IFM qui reproduit le même nombre de jours | sans unité ; Rhône : 19,5 et 35,6 | calage (D-12) | oui, si aucun jour de ce niveau |
| auc_niveau2 | DOUBLE | — | Qualité du classement des jours par l'IFM | 0,5 (hasard) à 1 | `roc_auc_score` | oui, comme ci-dessus |
| correlation_rang | DOUBLE | — | Corrélation de Spearman IFM × niveau | −1 à 1 | — | non |

### ref_presse_2026 — un chiffre publié dans la presse

| Colonne | Type | Clé | Description | Unité ou valeurs | Origine | Vide |
|---|---|---|---|---|---|---|
| date_publication | DATE | — | Date de l'article | date | relevé manuel | non |
| date_reference | DATE | — | Date à laquelle le chiffre s'applique | date | idem | non |
| perimetre | VARCHAR | — | Territoire du chiffre | texte | idem | non |
| indicateur | VARCHAR | — | Ce qui est compté | texte | idem | non |
| valeur | DOUBLE | — | Valeur | nombre | idem | non |
| unite | VARCHAR | — | Unité | texte | idem | non |
| source_citee | VARCHAR | — | Source citée par l'article (SDMIS, préfecture) | texte | idem | non |
| media, url | VARCHAR | — | Journal, lien | texte | idem | non |

## 4. Tables techniques

| Table | Une ligne = | Colonnes |
|---|---|---|
| `_qualite_tests` | une règle de qualité, à la dernière exécution | `couche`, `id_regle`, `dimension` (ISO/IEC 25012), `enonce`, `decision` (bloquer, alerter, tolérer), `nb_en_faute`, `statut` |
| `_journal_sources` | une source, au dernier chargement réussi | `source`, `fichiers`, `octets`, `lignes`, `rejets`, `charge_le` |

Le détail des règles est dans [regles-qualite.md](regles-qualite.md).
