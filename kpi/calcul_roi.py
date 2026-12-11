"""Dossier de ROI de l'objectif de rang 1 (O1 : déclencher le renfort dès le niveau 2).

Lancement depuis la racine du dépôt :  python kpi/calcul_roi.py
Dépendances : pandas, numpy (pyarrow seulement pour le plafond lu dans data/marts/).

Chaque paramètre porte son statut : sourcé, estimé ou hypothèse (voir kpi/05_roi.md).
Sorties : kpi/resultats/roi_*.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
SORTIES = RACINE / "kpi" / "resultats"
MARTS = RACINE / "data" / "marts"
SORTIES.mkdir(parents=True, exist_ok=True)

ANNEES = [2027, 2028, 2029]          # horizon : trois saisons (même horizon que le plan d'attribution, D-18)
MONTEE = [0.5, 1.0, 1.0]             # hypothèse : la première saison ne donne que la moitié de l'effet

# --- Coût d'une journée de renfort (hypothèse construite sur des montants sourcés) -------------------
# Indemnités horaires de base des SPV au 1er novembre 2026 (arrêté du 29/09/2026, JO du 02/10/2026) : sourcé
INDEMNITE_H = {"officier": 13.21, "sous_officier": 10.63, "caporal": 9.42, "sapeur": 8.77}
# Composition supposée : un groupe d'intervention feux de forêt (4 CCF + 1 VLHR, 18 SPV) + une patrouille (1 CCF, 4 SPV)
EQUIPE = {"officier": 1, "sous_officier": 5, "caporal": 6, "sapeur": 10}   # hypothèse
HEURES = 10                                                                  # hypothèse : 10 h de mobilisation
ENGINS, COUT_ENGIN_JOUR = 6, 60.0                                            # hypothèse : carburant et usure
COUT_JOUR = sum(INDEMNITE_H[g] * n for g, n in EQUIPE.items()) * HEURES + ENGINS * COUT_ENGIN_JOUR

# --- Paramètres : (prudent, central, optimiste), statut, origine -----------------------------------
P = pd.DataFrame([
    # nom, prudent, central, optimiste, statut, origine
    ("cout_jour", 2 * COUT_JOUR, COUT_JOUR, 0.5 * COUT_JOUR, "hypothèse",
     "indemnités SPV sourcées (arrêté du 29/09/2026) × équipe, durée et engins supposés ; prudent : deux groupes ; optimiste : patrouille seule"),
    ("part_cout_cache", 0.20, 0.10, 0.0, "hypothèse",
     "indisponibilité des équipes pour d'autres interventions, en part du coût des jours"),
    ("jours_ajoutes", 25, 25, 25, "estimé",
     "été de type 2025 : J(2) − J(3) = 29 − 4 jours dans le Rhône (bulletins Météo des forêts)"),
    ("ha_niveau2plus", 35, 35, 35, "estimé",
     "surface brûlée dans le Rhône en 2025 ≈ 240 ha ÷ 7 au 31 juillet (presse citant le SDMIS) ; saison partielle : sous-estimation"),
    ("part_niveau2_seul", 0.75, 0.75, 0.75, "estimé",
     "(C(2) − C(3)) ÷ C(2) = (70,6 − 17,4) ÷ 70,6 sur 20 étés : part des feux couverts que le seuil 3 ne couvrait pas"),
    ("effet", 0.10, 0.25, 0.50, "hypothèse",
     "part de la surface évitée par une attaque plus précoce les jours ajoutés ; aucune mesure disponible"),
    ("valeur_ha", 4275, 8550, 18550, "hypothèse",
     "central : 8 550 €/ha (ONF, cité par UFC-Que Choisir, travaux compris) ; prudent : moitié (chaumes, broussailles) ; "
     "optimiste : + 10 000 €/ha de coût d'extinction (agence forestière de Navarre, Espagne)"),
    ("cout_initial", 6000, 4000, 2000, "hypothèse",
     "écrire la règle, paramétrer le compteur J(2), informer les chefs de centre : 10 jours-agent × 400 € (central)"),
    ("cout_mesure", 3000, 2000, 1000, "hypothèse",
     "calcul quotidien du compteur, bilan d'octobre, extraction des interventions : 5 jours-agent × 400 € par an (central)"),
], columns=["parametre", "prudent", "central", "optimiste", "statut", "origine"]).set_index("parametre")


def echeancier(p: dict, jours=None, ha=None) -> pd.DataFrame:
    jours = p["jours_ajoutes"] if jours is None else jours
    ha = p["ha_niveau2plus"] if ha is None else ha
    lignes = []
    for i, (a, m) in enumerate(zip(ANNEES, MONTEE)):
        initial = p["cout_initial"] if i == 0 else 0.0
        jours_eur = jours * p["cout_jour"]
        recurrent = jours_eur + p["cout_mesure"]
        cache = p["part_cout_cache"] * jours_eur
        benefice = m * ha * p["part_niveau2_seul"] * p["effet"] * p["valeur_ha"]
        lignes.append({"annee": a, "cout_initial": initial, "cout_recurrent": recurrent, "cout_cache": cache,
                       "benefice": benefice})
    e = pd.DataFrame(lignes)
    e["cout_total"] = e.cout_initial + e.cout_recurrent + e.cout_cache
    e["flux_net"] = e.benefice - e.cout_total
    e["cumul_net"] = e.flux_net.cumsum()
    return e


def resume(e: pd.DataFrame) -> dict:
    c, b = e.cout_total.sum(), e.benefice.sum()
    retour = e.loc[e.cumul_net >= 0, "annee"]
    return {"couts": c, "benefices": b, "roi": (b - c) / c,
            "delai_retour": int(retour.iloc[0]) if len(retour) else "au-delà de 2029"}


# --- Trois scénarios ---------------------------------------------------------------------------------
ech, scen = [], []
for s in ["prudent", "central", "optimiste"]:
    e = echeancier(P[s].to_dict()).assign(scenario=s)
    ech.append(e)
    scen.append({"scenario": s, **resume(e)})
ech = pd.concat(ech)[["scenario", "annee", "cout_initial", "cout_recurrent", "cout_cache", "cout_total",
                      "benefice", "flux_net", "cumul_net"]]
scen = pd.DataFrame(scen)

# --- Sensibilité : un paramètre à la fois, depuis le central ----------------------------------------
base = P["central"].to_dict()
sens = []
for nom in ["cout_jour", "part_cout_cache", "jours_ajoutes", "ha_niveau2plus", "part_niveau2_seul", "effet",
            "valeur_ha", "cout_initial", "cout_mesure"]:
    for cote in ["prudent", "optimiste"]:
        p = dict(base, **{nom: P.loc[nom, cote]})
        sens.append({"parametre": nom, "valeur": P.loc[nom, cote], "cote": cote, **resume(echeancier(p))})
sens = pd.DataFrame(sens)

# Variation (en %) d'un seul paramètre qui amène le cumul net 2029 à zéro : la plus petite = hypothèse critique
bascule = []
for nom in ["cout_jour", "jours_ajoutes", "ha_niveau2plus", "part_niveau2_seul", "effet", "valeur_ha",
            "cout_initial", "cout_mesure", "part_cout_cache"]:
    def cumul(f, nom=nom):
        return echeancier(dict(base, **{nom: base[nom] * f})).cumul_net.iloc[-1]
    signe0 = np.sign(cumul(1.0))
    grille = np.r_[np.linspace(0.0, 1.0, 1001), np.linspace(1.0, 20.0, 19001)]
    vals = np.array([cumul(f) for f in grille])
    idx = np.where(np.sign(vals) != signe0)[0]
    if len(idx):
        f = grille[idx[np.argmin(np.abs(grille[idx] - 1.0))]]
        bascule.append({"parametre": nom, "statut": P.loc[nom, "statut"], "valeur_centrale": base[nom],
                        "valeur_de_bascule": base[nom] * f, "variation_pct": 100 * (f - 1)})
    else:
        bascule.append({"parametre": nom, "statut": P.loc[nom, "statut"], "valeur_centrale": base[nom],
                        "valeur_de_bascule": np.nan, "variation_pct": np.nan})
bascule = pd.DataFrame(bascule).assign(abs_pct=lambda d: d.variation_pct.abs()).sort_values("abs_pct")

# --- Le même calcul selon l'été (contexte, paramètres centraux) -------------------------------------
climat = []
for nom, jours, ha, statut_ha in [("été type 2024", 10, 10, "hypothèse : surface 2024 non publiée"),
                                  ("été type 2025", 25, 35, "estimé (presse, saison partielle)"),
                                  ("été type 2026", 72, 240, "estimé (presse : plus de 240 ha au 31 juillet)")]:
    climat.append({"ete": nom, "jours_ajoutes": jours, "ha_niveau2plus": ha, "statut_surface": statut_ha,
                   **resume(echeancier(base, jours=jours, ha=ha))})
climat = pd.DataFrame(climat)

# --- Effet nécessaire pour un ROI nul (lien avec l'attribution) -------------------------------------
cout3 = echeancier(base).cout_total.sum()
effet_equilibre = cout3 / (sum(MONTEE) * base["ha_niveau2plus"] * base["part_niveau2_seul"] * base["valeur_ha"])

# --- Plafond du bénéfice ------------------------------------------------------------------------------
plafond = [{"couche": "hypothèse de la presse (été type 2025)", "ha_par_saison": base["ha_niveau2plus"],
            "plafond_eur_par_saison": base["ha_niveau2plus"] * base["part_niveau2_seul"] * base["valeur_ha"],
            "statut": "estimé"}]
f = MARTS / "fct_feux_ifm.parquet"
if f.exists():
    x = pd.read_parquet(f)
    x["date_alerte"] = pd.to_datetime(x.date_alerte)
    x["annee"] = x.date_alerte.dt.year
    debut = pd.to_datetime(x.annee.astype(str) + "-06-04")
    fin = pd.to_datetime(x.annee.astype(str) + "-10-01")
    r = x[(x.code_departement == "69") & x.annee.between(2006, 2025) & x.date_alerte.between(debut, fin)]
    ha_n2 = r.loc[r.eq_niveau2 & ~r.eq_niveau3, "surface_ha"].sum() / 20   # jours de niveau 2 seul (le seuil 3 est la baseline)
    plafond.append({"couche": "data/marts/fct_feux_ifm (BDIFF, Rhône, 2006-2025, jours de niveau 2 seul)",
                    "ha_par_saison": ha_n2, "plafond_eur_par_saison": ha_n2 * base["valeur_ha"],
                    "statut": "estimé (BDIFF sous-déclarée : sous-estimation)"})
plafond = pd.DataFrame(plafond)

# --- Écriture -------------------------------------------------------------------------------------------
P.assign(cout_jour_detail=f"{COUT_JOUR:.0f} €").to_csv(SORTIES / "roi_parametres.csv")
ech.round(0).to_csv(SORTIES / "roi_echeancier.csv", index=False)
scen.round(3).to_csv(SORTIES / "roi_scenarios.csv", index=False)
sens.round(3).to_csv(SORTIES / "roi_sensibilite.csv", index=False)
bascule.drop(columns="abs_pct").round(3).to_csv(SORTIES / "roi_hypothese_critique.csv", index=False)
climat.round(3).to_csv(SORTIES / "roi_selon_ete.csv", index=False)
plafond.round(0).to_csv(SORTIES / "roi_plafond.csv", index=False)

pd.set_option("display.width", 200)
print(f"Coût d'une journée (central) : {COUT_JOUR:.0f} €")
print(ech.round(0).to_string(index=False), "\n")
print(scen.round(3).to_string(index=False), "\n")
print(bascule.drop(columns="abs_pct").round(3).to_string(index=False), "\n")
print(climat.round(3).to_string(index=False), "\n")
print(f"Effet nécessaire pour un ROI nul (central) : {effet_equilibre:.1%}")
print(plafond.round(0).to_string(index=False))
