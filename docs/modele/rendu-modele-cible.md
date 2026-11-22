# Modèle cible : structure, lignage des données, sources (version d'étape, 22/11/2026)

- **Équipe :** Melissa DJABELLA, Rayan IOUSSAIDENE, Lynda LAZRI, Yakoub KEBAILI
- **Statut :** version d'étape, susceptible d'évoluer. La documentation technique complète de l'entrepôt (couches, idempotence, choix techniques) est dans [entrepot-technique.md](entrepot-technique.md) ; les règles de qualité dans [regles-qualite.md](regles-qualite.md).
- **Plan :** 1. diagramme de structure (UML, diagramme de classes) · 2. traitements et lignage des données · Annexe : sources utilisées.

---

## 1. Structure du modèle (diagramme de classes UML)

Le diagramme représente le modèle cible restitué (couche gold, schéma `marts` et Parquet `data/marts/`) et les deux entités de consolidation qui le rendent possible (table de passage des communes, intersection végétation × commune). Stéréotypes : `fait` (une ligne = un événement ou une mesure), `dimension` (référentiel), `référence` (donnée de contexte), `attendu` (prévu, source non reçue). Les clés sont naturelles (codes Insee) sauf `feu_sk`, clé de substitution.

```mermaid
classDiagram
  direction LR

  class Region {
    <<dimension>>
    +code_region : text PK
    libelle_region : text
  }
  class Departement {
    <<dimension>>
    +code_departement : text PK
    libelle_departement : text
    surface_ha : double
    surface_boisee_ha : double
    population : bigint
  }
  class Commune {
    <<dimension>>
    +code_commune : text PK  (COG 2026)
    libelle_commune : text
    code_ctcd : text  (69D / 69M)
    population : bigint
    surface_ha, surface_foret_ha, surface_lande_ha : double
    taux_boisement : double
    risque_feu_ddrm : bool
    geojson : text (WGS84, simplifié)
  }
  class PassageCommune {
    <<consolidation>>
    +code_commune_origine : text PK
    code_commune_cog2026 : text
    regle : identique | arrondissement | mouvement | ambigu | introuvable
    motif_rejet : text
  }
  class FormationVegetale {
    <<consolidation>>
    +id_formation : text PK
    code_tfv : text
    categorie : forêt | lande | formation herbacée
  }
  class FormationCommune {
    <<consolidation>>
    surface_intersectee_m2 : double
  }
  class Feu {
    <<fait>>
    +feu_sk : text PK  (md5 source|id)
    id_feu_bdiff : text
    date_alerte : date
    annee, mois : int
    surface_ha : double
    niveau_j1, niveau_j2 : int 1..4
    statut_bulletin : text
  }
  class DangerJour {
    <<fait>>
    +code_departement : text PK
    +jour : date PK  (jour cible)
    niveau_j1 : int  (référence)
    niveau_j2 : int  (sensibilité)
  }
  class BilanSIS {
    <<fait>>
    +code_departement : text PK
    +annee : int PK
    feux_vegetation, incendies : int
    feux_bdiff, feux_bdiff_1ha : int
  }
  class MeteoJour {
    <<fait>>
    +date : date PK  (Lyon-Bron 69029001)
    tmax_c, pluie_mm, pluie_10j_mm : double
    chaleur_seche, jour_tx30 : bool
    niveau_mdf_69 : int
  }
  class IfmJour {
    <<fait>>
    +point : text PK
    +date : date PK
    t_max_c, hu_midi_pct, vent_ms, pluie_mm : double
    ffmc, dmc, dc, isi, bui, ifm : double
  }
  class PointSafran {
    <<dimension>>
    +point : text PK
    commune_point : text
  }
  class SeuilIfm {
    <<référence>>
    +code_departement : text PK
    seuil_ifm_niveau2, seuil_ifm_niveau3 : double
    auc_niveau2 : double
  }
  class DetectionSatellite {
    <<fait>>
    capteur : MODIS | VIIRS
    date : date ; heure : text
    latitude, longitude : double
    confiance : text ; puissance_mw : double
  }
  class Caserne {
    <<dimension>>
    +id_site : int PK
    nom_site, cis, groupement : text
    lon, lat : double
  }
  class ChiffrePresse {
    <<référence>>
    date_reference : date
    perimetre, indicateur : text
    valeur : double ; unite : text
    media, url : text
  }
  class InterventionSDMIS {
    <<attendu>>
    +feu_sk : text PK  (md5 SDMIS|id)
    horodatage_alerte : timestamp
    nature, surface, engins, duree
  }

  Region "1" -- "1..*" Departement : regroupe
  Departement "1" -- "1..*" Commune : contient
  PassageCommune "0..*" --> "0..1" Commune : mène à (plusieurs pour un)
  Commune "1" -- "0..*" Feu : localise (via passage)
  Departement "1" -- "0..*" Feu : localise
  Departement "1" -- "0..*" DangerJour : niveau publié
  DangerJour "0..1" .. "0..*" Feu : même département et même jour
  Departement "1" -- "0..*" BilanSIS : par année
  FormationVegetale "1" -- "1..*" FormationCommune
  Commune "1" -- "0..*" FormationCommune
  Departement "1" -- "1..*" PointSafran : représenté par
  PointSafran "1" -- "0..*" IfmJour
  Departement "1" -- "0..1" SeuilIfm : calibré sur 2024-2026
  Departement "1" -- "0..*" DetectionSatellite : contient le point
  Commune "0..1" -- "0..*" Caserne : proximité (distance)
  InterventionSDMIS "0..1" .. "0..1" Feu : rapprochement prévu
```

**Lecture des cardinalités clés**
- Un code commune d'origine (millésime de l'année du feu) mène à **au plus une** commune 2026 ; plusieurs codes peuvent mener à la même (fusions). Agréger à la commune 2026 est donc sûr.
- Un feu est relié au danger par la paire (département, jour) : le niveau n'existe qu'au département. Un feu sans bulletin reste dans le modèle (`statut_bulletin`).
- Un polygone de végétation peut être découpé entre plusieurs communes : la classe d'association `FormationCommune` porte la surface intersectée.

---

## 2. Traitements appliqués et lignage des données

Chaîne commune à toutes les données : **silo daté** (`data/bronze/<source>/<date>/`, fichier d'origine + SHA-256) → **raw** (texte tel quel + 6 colonnes de traçabilité) → **staging** (typage, renommage, normalisation, dédoublonnage, minimisation RGPD) → **intermédiaire** (alignement entre sources, règles métier) → **marts** (Parquet du tableau de bord). Scripts : `pipeline/construire_entrepot.py`, puis `pipeline/sources_longues.py` (IFM, FIRMS).

### 2.1 Tableau de lignage

| Donnée cible | Source | Transformations | Alignement (comment conclure que c'est la même chose) | Données concurrentes : version retenue et pourquoi |
|---|---|---|---|---|
| `Feu.feu_sk`, `id_feu_bdiff` | BDIFF (`Année`, `Numéro`) | Concaténation `Année-Numéro` ; `feu_sk = md5('BDIFF|' + id)` | Identifiant propre à la source ; la clé de substitution permettra d'accueillir les feux SDMIS sans collision | Doublon source (feu 2013-6664 livré 2 fois) : une ligne gardée, la plus récemment chargée (règle Q-BDF-00) |
| `Feu.date_alerte` | BDIFF (`Date de première alerte`) | Texte → timestamp → date | Fuseau non précisé par la source : hypothèse heure légale française ; comparaison avec la Météo des forêts en **date locale** Europe/Paris | Seule source jusqu'en 2025 ; le SDMIS primera pour le 69 à réception |
| `Feu.surface_ha` | BDIFF (`Surface parcourue (m2)`) | Entier m² ; ÷ 10 000 dans les marts ; 8 surfaces ventilées écartées | — | BDIFF retenue contre SDMIS : surface consolidée après la saison |
| `Feu.code_commune` | BDIFF (`Code INSEE`) + COG 2026 | Table de passage générée depuis le COG : identique, arrondissement → commune parente, sinon suivi des mouvements jusqu'à un code 2026 | **Code d'origine (millésime de l'année du feu) ↔ code 2026** : 9 478 identiques, 196 résolus par mouvements (ex. 69211 → 69019), 1 introuvable. Jamais de jointure sur un libellé | Code COG 2026 retenu (jointure complète), code d'origine conservé. Ambigu ou introuvable → table de rejet (12 feux, code 83999), jamais deviné |
| `Feu.code_departement`, `Commune.code_ctcd` | BDIFF, COG 2026 | `1` → `01` ; `code_ctcd` distingue 69D (Rhône) et 69M (Métropole) | Le « 69 » des sources nationales = 69D + 69M du COG | COG fait foi |
| `DangerJour.niveau_j1/j2` | Météo des forêts (`mdf_AAAA.csv.gz`) | Séparateur `,`/`;` détecté ; horodatage UTC → date d'émission locale ; `jour_cible = émission + 1` (J+1) et `+ 2` (J+2) | **Date d'émission ↔ jour du feu** : le niveau d'un jour est celui publié la veille (J+1) ; jointure feu × danger sur (département, jour cible) | Pour un même jour, deux valeurs : J+1 de la veille et J+2 de l'avant-veille. **J+1 retenu** (vérité à date, plus proche) ; J+2 gardé pour l'analyse de sensibilité. Pas de comblement : un jour sans J+1 reste vide |
| `Feu.statut_bulletin` | Calculé (BDIFF × Météo des forêts) | `niveau disponible` / `hors saison du bulletin` / `année sans bulletin` / `département hors Météo des forêts` | Fenêtre de saison déterminée par département à partir des bulletins | — (dérivé) |
| `Commune.libelle_commune`, `Departement.libelle_*`, `Region.*` | COG 2026 | Renommage | Libellés présents dans BDIFF, Météo des forêts, ADMIN EXPRESS (`nom_dep` / `dep_nom`) ignorés | **COG fait foi** : référentiel officiel, millésime unique |
| `Commune.population`, `Departement.population` | ADMIN EXPRESS COG 2026 | Entier ; somme par département | Jointure par code Insee (même millésime 2026 que le COG) | Seule source |
| `Commune.surface_foret_ha`, `surface_lande_ha`, `taux_boisement` ; `Departement.surface_boisee_ha` | BD Forêt V2 (polygones) × ADMIN EXPRESS (contours) | Catégorie forêt (codes FF, FO, FP), lande, formation herbacée ; **intersection géométrique** (shapely, Lambert 93) ; somme par commune | **Polygone ↔ commune** : pas de code commune dans la BD Forêt ; l'appartenance est géométrique. Contrôle Q-CONS-10 : surface des polygones = somme des morceaux (écart 0,23 % en Haute-Savoie, débord sur la Suisse) | Seule source. Dates de réalité différentes selon les départements (2007-2014), conservées dans les métadonnées |
| `Commune.risque_feu_ddrm` | GASPAR (Géorisques) | Booléen : commune citée au DDRM pour « Feu de forêt » | Jointure par code commune ; contrôle Q-GAS-01 (code absent du COG 2026) | Seule source |
| `Commune.geojson` | ADMIN EXPRESS | WKB Lambert 93 → simplifié à 50 m → WGS84 | — | — |
| `BilanSIS.feux_vegetation`, `incendies` | Statistiques des SIS (DGSCGC) | Nettoyage des nombres (espaces, notes) ; un SIS × année | **Numéro de SIS ↔ code département** : `1` → `01` ; BSPP → 75 et BMPM → 13 marqués `sis_hors_sdis` et exclus | Les feux BDIFF du même département × année sont posés à côté (`feux_bdiff`, `feux_bdiff_1ha`) **sans remplacer** : l'écart est la mesure de l'angle mort de la BDIFF |
| `MeteoJour.*` | Météo-France, données quotidiennes du Rhône | Typage ; pluie cumulée sur 10 jours ; `chaleur_seche` = TX ≥ 30 °C et < 1 mm en 10 jours complets | **Station ↔ département** : Lyon-Bron (69029001) prise comme représentative du 69 ; jointure au niveau Météo des forêts du 69 par date | Doublon (station, date) entre fichiers : le plus récent chargé (Q-MET-01) |
| `IfmJour.*` | SAFRAN (réanalyse Météo-France, API EDR GéoSAS) | Humidité de mi-journée estimée ; calcul de l'indice forêt météo (FFMC, DMC, DC, ISI, BUI, IFM) par `pipeline/ifm.py` | **Point de grille ↔ département** : un point représentatif par département (`points_safran.json`) + 2 points boisés du Rhône | Le niveau publié par la Météo des forêts reste la référence quand il existe (2024-2026) ; l'IFM reconstitué ne sert qu'avant 2024 et hors saison |
| `SeuilIfm.seuil_ifm_niveau2/3` | Calculé (IFM × Météo des forêts) | Seuil d'IFM qui reproduit, sur 2024-2026, le nombre de jours de niveau ≥ 2 (≥ 3) ; AUC et corrélation de rang publiées | Alignement par (département, jour cible) | — (dérivé, validité mesurée) |
| `DetectionSatellite.*` | NASA FIRMS (MODIS, VIIRS S-NPP) | Type 0 seulement (feu de végétation présumé) ; WGS84 → Lambert 93 | **Coordonnées ↔ département** : point dans le contour départemental (union des communes ADMIN EXPRESS) ; hors région écarté | Indice d'existence d'un feu, jamais substitué à un feu BDIFF : pas de rapprochement 1-1 tenté |
| `Caserne.*` | Casernes du SDMIS (data.grandlyon.com) | Coordonnées extraites du GeoJSON ; contrôle d'emprise (Q-CAS-01) | **Caserne ↔ commune** : par les coordonnées (distance à vol d'oiseau au centroïde de la commune), pas par le libellé `commune` de la source | Seule source |
| `ChiffrePresse.*` | Presse locale 2026 | Saisie manuelle de 5 chiffres avec date, média, URL | Alignement par périmètre et date déclarés | **Confiance faible** : n'est utilisé qu'en l'absence du fichier SDMIS (feux 2026) ; jamais mélangé aux chiffres BDIFF |
| `InterventionSDMIS` (attendu) | SDMIS 69 (demandé) | À réception : même chaîne raw → staging | **Rapprochement BDIFF ↔ SDMIS, règle fixée d'avance :** même commune 2026, date ± 1 jour, surface ± 20 % ; zone grise en revue manuelle | Pour le 69, le SDMIS primera s'il est plus complet ; seuil de fusion haut (fusionner deux feux distincts coûte plus que compter un feu deux fois) |

### 2.2 Problèmes d'alignement : synthèse

| # | Problème | Réponse retenue |
|---|---|---|
| A1 | Les codes commune changent chaque année (fusions) | Table de passage générée depuis le COG 2026, cardinalité plusieurs pour un, rejets tracés |
| A2 | Nom de commune dans une source, géométrie dans une autre | On ne joint jamais sur un libellé : code Insee quand il existe, sinon intersection ou point dans polygone (BD Forêt, FIRMS, casernes) |
| A3 | Date d'émission (UTC) contre date d'événement (locale) | Tout en date locale Europe/Paris ; niveau rattaché au jour cible |
| A4 | Grains différents (feu × commune, département × jour, polygone, station, point de grille) | Jointure au grain commun le plus fin disponible des deux côtés (département × jour ; commune) |
| A5 | « 69 » ambigu (Rhône + Métropole) | `code_ctcd` du COG |
| A6 | Même feu dans deux bases (BDIFF, SDMIS) | Règle de rapprochement probabiliste écrite avant réception, précision et rappel à mesurer |

### 2.3 Données personnelles

Les colonnes décès et bâtiments détruits de la BDIFF restent en raw (hors Git) et sont supprimées en staging. Le test bloquant Q-RGPD-01 vérifie qu'aucune colonne personnelle n'existe après raw. Détail : [minimisation.md](../sources/minimisation.md).

---

## Annexe : sources utilisées

| Source | Producteur | Accès | Licence | Extraction | Fiche |
|---|---|---|---|---|---|
| Archives de la Météo des forêts | Météo-France | https://www.data.gouv.fr/ (jeu « Météo des forêts ») | Licence Ouverte 2.0 | 18/11/2026 | [fiche-meteo-des-forets.md](../sources/fiche-meteo-des-forets.md) |
| BDIFF | MASA / IGN | https://bdiff.agriculture.gouv.fr/ | Usage non commercial, citation obligatoire, pas de redistribution | 18/11/2026 | [fiche-bdiff.md](../sources/fiche-bdiff.md) |
| Code officiel géographique 2026 | Insee | https://www.insee.fr/fr/information/2560452 | Licence Ouverte 2.0 | 18/11/2026 | [fiche-cog-insee.md](../sources/fiche-cog-insee.md) |
| BD Forêt V2 | IGN | https://geoservices.ign.fr/bdforet | Licence Ouverte 2.0 | 18/11/2026 | [fiche-bd-foret-v2.md](../sources/fiche-bd-foret-v2.md) |
| ADMIN EXPRESS COG 2026 | IGN | https://geoservices.ign.fr/adminexpress | Licence Ouverte 2.0 | 18/11/2026 | [entrepot-technique.md §2.1](entrepot-technique.md) |
| Statistiques des services d'incendie et de secours | DGSCGC | publication annuelle du ministère de l'Intérieur | Licence Ouverte 2.0 | 19/11/2026 | [entrepot-technique.md §9](entrepot-technique.md) |
| Données climatologiques quotidiennes (Rhône) | Météo-France | https://meteo.data.gouv.fr/ | Licence Ouverte 2.0 | 19/11/2026 | [entrepot-technique.md §9](entrepot-technique.md) |
| GASPAR (DDRM) | Géorisques | https://www.georisques.gouv.fr/donnees/bases-de-donnees/base-gaspar | Licence Ouverte 2.0 | 19/11/2026 | [entrepot-technique.md §9](entrepot-technique.md) |
| Casernes du SDMIS | Métropole de Lyon | https://data.grandlyon.com/ | Licence Ouverte | 19/11/2026 | [entrepot-technique.md §9](entrepot-technique.md) |
| Chiffres 2026 de la presse locale | médias locaux | articles (URL dans la table) | faits seulement | 19/11/2026 | [inventaire.md](../sources/inventaire.md) |
| SAFRAN (réanalyse quotidienne) | Météo-France, via l'API EDR GéoSAS | API | Licence Ouverte 2.0 | 20/11/2026 | `pipeline/sources_longues.py` |
| FIRMS (MODIS, VIIRS) | NASA | https://firms.modaps.eosdis.nasa.gov/ | données ouvertes NASA | 20/11/2026 | `pipeline/sources_longues.py` |
| Interventions « feux de végétation » | SDMIS 69 | demandée à la direction | interne | **non reçue** | [fiche-interventions-sdmis.md](../sources/fiche-interventions-sdmis.md) |

Inventaire complet (y compris les sources écartées) : [inventaire.md](../sources/inventaire.md) et [Inventaire_donnees_Saison_feux_2027.docx](../sources/Inventaire_donnees_Saison_feux_2027.docx).
