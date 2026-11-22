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

## Où trouver quoi (rendu du 22/11/2026)

| Pièce demandée | Document |
|---|---|
| Analyses de la commande et questions analytiques | [docs/analyse/](docs/analyse/) (une analyse par membre) ; questions communes Q1 à Q4 en tête de [docs/sources/matrice.md](docs/sources/matrice.md) |
| Glossaire | [docs/glossaire.md](docs/glossaire.md) |
| Matrice questions × sources, source de vérité par donnée | [docs/sources/matrice.md](docs/sources/matrice.md) |
| Description des sources (fiches d'identité) | [docs/sources/fiche-*.md](docs/sources/) : Météo des forêts, BDIFF, COG, BD Forêt V2, interventions SDMIS |
| Inventaire des sources | [docs/sources/inventaire.md](docs/sources/inventaire.md) (v1) et [Inventaire_donnees_Saison_feux_2027.docx](docs/sources/Inventaire_donnees_Saison_feux_2027.docx) (v2) |
| Profils de qualité, minimisation RGPD, décision face au manque | [profils-qualite.md](docs/sources/profils-qualite.md), [minimisation.md](docs/sources/minimisation.md), [decision-manque.md](docs/sources/decision-manque.md) |
| **Modèle cible (3 parties : diagramme UML, lignage, annexe des sources)** | [docs/modele/rendu-modele-cible.md](docs/modele/rendu-modele-cible.md) |
| Documentation technique de l'entrepôt (couches, consolidation, choix techniques) | [docs/modele/entrepot-technique.md](docs/modele/entrepot-technique.md) |
| Règles de qualité et résultats | [docs/modele/regles-qualite.md](docs/modele/regles-qualite.md) |
| Pipeline | [pipeline/](pipeline/) : `construire_entrepot.py` (bronze → silver → marts), puis `sources_longues.py` (IFM depuis 1958, détections FIRMS) |
| Tableau de bord | [dashboard/](dashboard/) (Streamlit, lit `data/marts/`) |

`data/` est hors Git (licence BDIFF, volume) : silos d'origine (`data/bronze/`), base DuckDB (`data/entrepot/feux_de_foret.duckdb`), Parquet (`data/marts/`).

## Branches

| Branche | Usage |
|---|---|
| `main` | Version de référence des rendus. On n'y pousse pas directement : on y fusionne les branches de travail relues. |
| `feat/<sujet>` | Une branche par lot de travail (ex. `feat/dossier-sources-v1`, `feat/modele-cible-v1`), fusionnée dans `main` une fois relue par un autre membre. |
| `analyse/commande` | Analyses individuelles de la commande (déjà fusionnée). |

Convention de commit : `type(portée): message` en français (`docs`, `feat`, `fix`, `chore`).

## État du travail au 22/11/2026

- **Fait :** analyses individuelles, questions analytiques communes (Q1 à Q4), glossaire, cinq fiches sources, inventaire, matrice, profils de qualité, minimisation, décision face au manque. Entrepôt DuckDB construit (bronze, silver, marts) à partir de 12 sources, 38 règles de qualité exécutées (aucune règle bloquante en échec), tableau de bord en cinq pages.
- **Modèle cible :** diagramme de classes, lignage et alignements documentés dans [rendu-modele-cible.md](docs/modele/rendu-modele-cible.md).
- **En attente :** fichier des interventions du SDMIS (feux 2026, Rhône sous-représenté dans la BDIFF) ; seuil actuel et coût du dispositif renforcé (questions transmises à la direction).
- **Suite :** historisation et couche gold en étoile (S4-S5) ; fiches à compléter pour les sources ajoutées le 19-20/11 ; BD Forêt hors région pour la comparaison nationale (Q4).

## Lancer le tableau de bord

```bash
pip install -r dashboard/requirements.txt
streamlit run dashboard/Accueil.py
```

Le tableau de bord lit les fichiers de `data/marts/`. Pour les régénérer depuis les silos : `pip install -r pipeline/requirements.txt` puis `python pipeline/construire_entrepot.py` (4 à 5 minutes).

| Page | Question | Graphiques |
|---|---|---|
| Accueil | Quel seuil, à quel coût ? | couverture et jours mobilisés par seuil |
| 1 · Le seuil | Que gagne-t-on à passer du seuil 3 au seuil 2 ? | barres groupées, haltères sur six variantes, rapport de rendement |
| 2 · Le coût dépend de l'été | 2026 est-il une exception ? | calendrier des niveaux 2024-2026, chaleur sèche à Lyon-Bron depuis 1991 |
| 3 · L'angle mort de la BDIFF | La base nationale suffit-elle pour le Rhône ? | interventions SDMIS et feux BDIFF par an, comparaison des départements |
| 4 · Où renforcer | Quelles communes prépositionner ? | carte du boisement et des casernes, règle de repérage réglable |
| 5 · Sources et méthode | D'où viennent les chiffres ? | sources, licences, règles qualité de la dernière exécution |

## Sources

BDIFF (MASA-IGN, usage non commercial, citation obligatoire, pas de redistribution) · Météo des forêts et données climatologiques quotidiennes (Météo-France) · Statistiques des services d'incendie et de secours (DGSCGC) · BD Forêt V2 et ADMIN EXPRESS COG (IGN) · COG 2026 (Insee) · GASPAR (Géorisques) · Casernes du SDMIS (data.grandlyon.com) · chiffres 2026 relayés par la presse locale (contexte, confiance faible).
