# Feux de forêt – Auvergne-Rhône-Alpes

Projet MD5 · UE01.A Modélisation et pipelines de données · HETIC 2026-2027

**Région :** Auvergne-Rhône-Alpes
**Commanditaire :** direction du SDMIS 69 (Rhône et Métropole de Lyon). Commande « Saison feux 2027 », réponse attendue le 11 décembre 2026.

## Équipe et rôles

| Rôle | Responsable de | Membre |
|---|---|---|
| Cheffe de projet | Dépôt, tickets, checkpoints, journal des décisions | Melissa DJABELLA |
| Responsable sources | Inventaire, fiches d'identité, matrice questions × sources | Rayan IOUSSAIDENE |
| Responsable qualité et conformité | Règles de qualité, tests, données personnelles | Lynda LAZRI |
| Responsable pipeline et modèle | Chargement, consolidation, entrepôt | Yakoub KEBAILI |

## Où trouver quoi

- `docs/analyse/` : analyses individuelles de la commande
- `docs/glossaire.md` : glossaire du projet
- `docs/sources/` : dossier de sources v1 (fiches d'identité, inventaire, matrice questions × sources, profils de qualité, tableau de minimisation, décision face au manque)
- `docs/modele/` : [modèle cible](docs/modele/rendu-modele-cible.md) (diagramme UML, lignage, annexe des sources), [documentation technique de l'entrepôt](docs/modele/entrepot-technique.md) (couches bronze, silver et marts, consolidation multi-sources), [règles de qualité et résultats](docs/modele/regles-qualite.md), [dictionnaire](docs/modele/dictionnaire.md) et [catalogue](docs/modele/catalogue.md) des données
- `pipeline/` : script qui construit l'entrepôt à partir des silos (`python pipeline/construire_entrepot.py`)
  puis `python pipeline/sources_longues.py` : indice forêt météo reconstitué depuis 1958 (SAFRAN) et détections satellitaires FIRMS
- `kpi/` : atelier 1 du groupe G12 (notebook, note PDF, résultats) ; séance 3 : `02_fiches_indicateurs.md` (référence, bruit, seuils d'alerte), `03_attribution.md` (plan d'attribution) et `calcul_seance3.py` (`pip install -r kpi/requirements.txt` puis `python kpi/calcul_seance3.py`)
- `docs/note_decision.md` : **note de décision** pour la direction (constats des chefs de centre, position du Rhône, seuil, enveloppe de jours, retour sur investissement, lieux, demandes au SDMIS)
- `docs/matrice_decision.md` : **matrice de décision** (règles « si… alors… », propriétaire, échéance)
- `docs/soutenance/` : script de la soutenance (5 minutes, 2 orateurs, sur les trois pages du tableau de bord, avec les réponses aux questions du jury) et version de secours du tableau de bord en PDF
- `kpi/prevision.py` : prévisions (saison 2027, projection en cours de saison), partagées par le calcul et le tableau de bord
- `docs/decisions.md` (journal des décisions) et `docs/specification.md` (décision, objectif chiffré, indicateurs)
- `docs/rapport/` : rapport de projet complet (PDF)
- `dashboard/` : tableau de bord Streamlit « Saison feux 2027 » (trois pages : objectif et contexte, trois indicateurs, recommandations ; lues depuis `data/marts/` ; prévisions recalculées en direct par `kpi/prevision.py`)
- `data/` (hors Git) : silos des sources d'origine (`data/bronze/`), base DuckDB qui les regroupe (`data/entrepot/feux_de_foret.duckdb`) et tables d'analyse exportées en Parquet (`data/marts/`)

## Branches

| Branche | Usage |
|---|---|
| `main` | Version de référence des rendus. On n'y pousse pas directement : on y fusionne les branches de travail relues. |
| `feat/<sujet>` | Une branche par lot de travail (ex. `feat/dossier-sources-v1`, `feat/modele-cible-v1`), fusionnée dans `main` une fois relue par un autre membre. |
| `analyse/commande` | Analyses individuelles de la commande (déjà fusionnée). |

Convention de commit : `type(portée): message` en français (`docs`, `feat`, `fix`, `chore`).

## Lancer le tableau de bord

```bash
pip install -r dashboard/requirements.txt
python -m streamlit run dashboard/Accueil.py
```

Le tableau de bord lit les fichiers de `data/marts/`. Pour les régénérer depuis les silos : `pip install -r pipeline/requirements.txt` puis `python pipeline/construire_entrepot.py` (4 à 5 minutes).

Trois pages, pensées pour une direction : on pose l'objectif, on montre trois indicateurs, on recommande.

| Page | Contenu | Ce qu'on manipule |
|---|---|---|
| 1 · Objectif et contexte | la situation du Rhône, les deux arbitrages demandés, notre objectif chiffré, la démarche | — |
| 2 · Ce que montrent les données | le travail en bref, puis trois indicateurs : feux couverts selon le niveau, jours de renfort à financer en 2027, forêt éloignée des casernes | survol des graphiques et de la carte |
| 3 · Nos recommandations | quatre décisions (pourquoi, coût, quand et qui), simulateur d'enveloppe, calendrier et retour sur investissement, besoins au SDMIS | enveloppe de jours, coût d'une journée |

Les indicateurs sont **notre choix** pour rendre les arbitrages mesurables ; la commande ne les impose pas. Le détail des
calculs est dans `kpi/` et `docs/note_decision.md`, pas dans le tableau de bord.

## Sources

BDIFF (MASA-IGN, usage non commercial, citation obligatoire, pas de redistribution) · Météo des forêts et données climatologiques quotidiennes (Météo-France) · Statistiques des services d'incendie et de secours (DGSCGC) · BD Forêt V2 et ADMIN EXPRESS COG (IGN) · COG 2026 (Insee) · GASPAR (Géorisques) · Casernes du SDMIS (data.grandlyon.com) · chiffres 2026 relayés par la presse locale (contexte, confiance faible).
