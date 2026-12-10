# Catalogue des données (vocabulaire DCAT)

Ce catalogue décrit **chaque jeu de données** du projet : les sources externes et les tables produites par le pipeline. Il suit le vocabulaire **DCAT** (Data Catalog Vocabulary, recommandation du W3C, utilisé par data.gouv.fr) :

- un **catalogue** (`dcat:Catalog`) contient des **jeux de données** (`dcat:Dataset`) ;
- chaque jeu de données a une ou plusieurs **distributions** (`dcat:Distribution`) : les fichiers concrets.

Le détail colonne par colonne est dans [dictionnaire.md](dictionnaire.md). Les forces et les faiblesses de chaque source sont dans `docs/sources/` (fiches et inventaire). Les valeurs marquées « à vérifier » n'ont pas été confirmées auprès du producteur.

## 1. Le catalogue

| Propriété DCAT | Valeur |
|---|---|
| `dct:title` | Données du projet « Saison feux 2027 », SDMIS 69 (groupe G12, HETIC MD5) |
| `dct:description` | Sources et tables produites pour décider à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé « feux de forêt » dans le Rhône |
| `dct:publisher` | Groupe G12 (M. Djabella, R. Ioussaidene, L. Lazri, Y. Kebaili) |
| `dct:language` | fr |
| `dct:spatial` | Auvergne-Rhône-Alpes (région 84), Rhône et Métropole de Lyon (69) ; France pour certaines sources |
| `dct:modified` | 2026-11-20 (dernier ajout de sources) |
| `dcat:dataset` | 12 jeux sources (partie 2), 1 jeu manquant (partie 3), 17 tables produites (partie 4) |
| Emplacement | Sources : `data/bronze/<source>/<date d'extraction>/`. Tables produites : `data/marts/`. Les deux sont hors Git (D-06) et se reconstruisent avec `pipeline/construire_entrepot.py` puis `pipeline/sources_longues.py`. |

## 2. Jeux de données sources

| Propriété DCAT | Sens |
|---|---|
| `dct:title` | Titre |
| `dct:publisher` | Producteur |
| `dcat:theme` | Thème : feux, danger, territoire, référentiel |
| `dct:temporal` | Période couverte |
| `dct:spatial` | Territoire couvert |
| Une ligne = (DCAT 3 : `dcat:spatialResolutionInMeters`, `dcat:temporalResolution`) | Ce que représente une ligne : la maille spatiale et temporelle |
| `dct:accrualPeriodicity` | Fréquence de mise à jour par le producteur |
| `dct:license` | Licence |
| `dcat:landingPage` | Page d'accès |
| `dcat:distribution` | Fichiers récupérés : nombre, format (`dct:format`), taille (`dcat:byteSize`) |

### 2.1 Feux

| | BDIFF | Statistiques des SIS | Détections FIRMS | Presse 2026 |
|---|---|---|---|---|
| `dct:title` | Base de données sur les incendies de forêt en France | Statistiques des services d'incendie et de secours | Fire Information for Resource Management System | Chiffres de la saison 2026 publiés dans la presse |
| `dct:publisher` | Ministère de l'Agriculture (MASA), IGN | DGSCGC, ministère de l'Intérieur | NASA | Lyon Capitale, info.fr (citant le SDMIS ou la préfecture) |
| `dcat:theme` | feux | feux | feux | feux |
| `dct:temporal` | 2006-2025 | 2008-2024 | 2000-2025 | juin-juillet 2026 |
| `dct:spatial` | France ; extrait : région 84 et France | France, par SIS | France ; gardé : région 84 | Rhône |
| Une ligne = | un feu × une commune | un SIS × une année | une détection satellitaire | un chiffre publié |
| `dct:accrualPeriodicity` | annuelle (année N publiée en N+1) | annuelle | quotidienne | sans objet |
| `dct:license` | usage non commercial, citation de la source, pas de redistribution | Licence Ouverte 2.0 | conditions NASA (utilisation libre avec citation, à vérifier) | citation seulement (droit d'auteur) |
| `dcat:landingPage` | https://bdiff.agriculture.gouv.fr/incendies | https://www.data.gouv.fr (statistiques des SIS) | https://firms.modaps.eosdis.nasa.gov | articles cités dans `ref_presse_2026.url` |
| `dcat:distribution` | 18 fichiers CSV zippés (export par région), 11,7 Mo, 52 813 lignes | 17 fichiers annuels, 0,4 Mo, 1 677 lignes | 2 fichiers CSV (MODIS, VIIRS S-NPP), 18,4 Mo, 238 418 lignes | 1 fichier CSV saisi par le groupe, moins de 0,1 Mo, 5 lignes |
| Date d'extraction | 18/11/2026 | 19/11/2026 (à vérifier) | 20/11/2026 (à vérifier) | 17/11/2026 (à vérifier) |

### 2.2 Danger météorologique

| | Météo des forêts | SAFRAN-ISBA (SIM2) | Stations Météo-France |
|---|---|---|---|
| `dct:title` | Archives de la Météo des forêts | Réanalyse SAFRAN-ISBA, données quotidiennes | Données climatologiques quotidiennes |
| `dct:publisher` | Météo-France | Météo-France ; diffusion par API EDR : GéoSAS (INRAE, Institut Agro) | Météo-France |
| `dcat:theme` | danger | danger | danger |
| `dct:temporal` | saisons 2024, 2025, 2026 (03/06/2024 au 07/10/2026) | 01/08/1958 au 19/11/2026 | 1950-2026 selon la station |
| `dct:spatial` | France métropolitaine (96 départements) | France ; extrait : 15 points (un par département de la région, plus deux dans le Rhône) | départements ; extrait : Rhône (station 69029001 Lyon-Bron) |
| Une ligne = | un département × un bulletin (niveaux J+1 et J+2) | un point de grille (8 km) × un jour | une station × un jour |
| `dct:accrualPeriodicity` | quotidienne en saison | quotidienne | quotidienne |
| `dct:license` | Licence Ouverte 2.0 | Licence Ouverte 2.0 | Licence Ouverte 2.0 |
| `dcat:landingPage` | https://www.data.gouv.fr/datasets/692f01d38fef6c5815d9262a/ | https://api.geosas.fr/edr/collections/safran-isba | https://meteo.data.gouv.fr |
| `dcat:distribution` | 4 fichiers CSV compressés (`mdf_2024` à `mdf_2026`), 2,9 Mo, 35 712 lignes | 15 fichiers CoverageJSON, 50,8 Mo, 374 220 lignes | 4 fichiers CSV compressés, 18,2 Mo, 1 877 068 lignes |
| Remarque | Le séparateur change en 2026 ; le champ `date` est la date d'**émission** | Reconstitution, pas une mesure | Sert au contrôle indépendant de l'IFM |

### 2.3 Territoire et référentiels

| | BD Forêt V2 | GASPAR | Casernes du SDMIS | COG 2026 | ADMIN EXPRESS COG |
|---|---|---|---|---|---|
| `dct:title` | BD Forêt version 2 | Gestion assistée des procédures administratives relatives aux risques | Casernes et sites du SDMIS | Code officiel géographique au 1er janvier 2026 | ADMIN EXPRESS COG 2026 |
| `dct:publisher` | IGN | Ministère de la Transition écologique (Géorisques) | Métropole de Lyon (data.grandlyon.com) | Insee | IGN |
| `dcat:theme` | territoire | territoire | territoire | référentiel | référentiel |
| `dct:temporal` | prises de vue 2007-2014 selon le département | état 2026 | fiches 2019-2024 | 01/01/2026, avec la table des mouvements | 01/01/2026 |
| `dct:spatial` | les 12 départements de la région | France | Rhône | France | France métropolitaine |
| Une ligne = | un polygone de formation végétale (≥ 0,5 ha) | une commune × un risque | un site | une commune (et un département, une région) | un contour de commune |
| `dct:accrualPeriodicity` | ponctuelle (millésime par département) | continue (à vérifier) | non précisée | annuelle | annuelle |
| `dct:license` | Licence Ouverte 2.0 | Licence Ouverte 2.0 | **non précisée, à vérifier** | Licence Ouverte 2.0 | Licence Ouverte 2.0 |
| `dcat:landingPage` | https://geoservices.ign.fr/bdforet | https://www.georisques.gouv.fr | https://data.grandlyon.com | https://www.insee.fr/fr/information/8740222 | https://geoservices.ign.fr/adminexpress |
| `dcat:distribution` | 12 archives 7z (Shapefile, Lambert 93), 582,0 Mo, 230 139 lignes | 1 fichier, 8,1 Mo, 176 152 lignes | 1 fichier (géométrie GeoJSON), 0,1 Mo, 108 lignes | 1 archive ZIP de CSV, 2,0 Mo, 98 627 lignes | 1 archive 7z (GeoPackage, Lambert 93), 238,5 Mo, 34 900 lignes |

## 3. Jeu de données manquant

| Propriété DCAT | Interventions « feux de végétation » du SDMIS |
|---|---|
| `dct:publisher` | SDMIS 69 |
| `dct:temporal` | 2015-2026 (attendu) |
| Une ligne = | une intervention |
| Champs demandés | date et heure, commune, surface, engins, durée ; ni nom, ni adresse, ni coordonnées d'un particulier (minimisation, RGPD article 5.1.c) |
| `dct:license` | données internes, usage limité au projet |
| `dcat:distribution` | aucune : demande M-1 transmise à la direction |
| Statut | **manquant** |

## 4. Jeux de données produits par le pipeline

Tous ont pour éditeur (`dct:publisher`) le groupe G12. Leur distribution est un fichier **Parquet** dans `data/marts/`, régénéré à chaque exécution du pipeline. Leur licence suit celle de la source la plus restrictive qu'ils contiennent. Leur provenance (`dct:provenance` / `prov:wasDerivedFrom`) est indiquée dans la colonne « Dérivé de ».

| Jeu de données (`dct:title`) | Une ligne = | `dct:temporal` | Dérivé de | Licence héritée | Produit par |
|---|---|---|---|---|---|
| `fct_feux` | un feu | 2006-2025 | BDIFF, Météo des forêts, COG 2026 | BDIFF (non commerciale, pas de redistribution) | `construire_entrepot.py` |
| `fct_danger_jour` | un département × un jour cible | 2024-2026 | Météo des forêts, COG 2026 | Licence Ouverte 2.0 | idem |
| `dim_departements` | un département | 2026 | COG 2026, BD Forêt V2, ADMIN EXPRESS | Licence Ouverte 2.0 | idem |
| `dim_communes_rhone` | une commune du 69 | 2026 | COG, BD Forêt, ADMIN EXPRESS, GASPAR, BDIFF | BDIFF | idem |
| `fct_sdis_feux_vegetation` | un SDIS × une année | 2008-2024 | statistiques des SIS, BDIFF | BDIFF | idem |
| `fct_meteo_lyon_bron` | un jour | depuis 1991 | stations Météo-France, Météo des forêts | Licence Ouverte 2.0 | idem |
| `dim_casernes` | un site | 2019-2024 | casernes du SDMIS | non précisée | idem |
| `ref_presse_2026` | un chiffre publié | 2026 | presse | citation seulement | idem |
| `fct_ifm_jour` | un point × un jour | 1958-2026 | SAFRAN-ISBA | Licence Ouverte 2.0 | `sources_longues.py` |
| `ref_ifm_seuils` | un département | calé sur 2024-2026 | `fct_ifm_jour`, `fct_danger_jour` | Licence Ouverte 2.0 | idem |
| `fct_ifm_ete` | un été × un département | 1959-2026 | `fct_ifm_jour`, `ref_ifm_seuils` | Licence Ouverte 2.0 | idem |
| `fct_ifm_validation` | un jour (69) | 2024-2026 | `fct_ifm_jour`, `fct_danger_jour` | Licence Ouverte 2.0 | idem |
| `fct_feux_ifm` | un feu ≥ 1 ha de la région | 2006-2025 | `fct_feux`, `fct_ifm_jour`, `ref_ifm_seuils` | BDIFF | idem |
| `fct_firms_detections` | une détection | 2000-2025 | FIRMS, ADMIN EXPRESS | conditions NASA | idem |
| `ifm_station_lyon_bron` | un jour | depuis 1981 | stations Météo-France | Licence Ouverte 2.0 | idem |
| `_qualite_tests` | une règle de qualité | dernière exécution | toutes les couches | — | `construire_entrepot.py` |
| `_journal_sources` | une source | dernier chargement | journal de chargement | — | idem |

**Conséquence de la licence BDIFF.** Les tables qui contiennent des feux BDIFF ne sont pas publiées dans le dépôt public. Seuls des résultats agrégés le sont (D-06).
