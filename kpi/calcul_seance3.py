
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
MARTS = RACINE / "data" / "marts"
SORTIE = Path(__file__).resolve().parent / "resultats"
SORTIE.mkdir(exist_ok=True)

# ----------------------------------------------------------------------------------------------
# RÈGLES FIXÉES AVANT LE CALCUL
# ----------------------------------------------------------------------------------------------
DEBUT_SAISON, FIN_SAISON = (6, 4), (10, 1)        # jours cibles du bulletin 2024-2025 : 4 juin au 1er octobre
ANNEES = range(2006, 2026)                         # 20 étés couverts par la BDIFF
SEUIL_FEU_HA = 1.0                                 # « feu significatif » : D-08 du journal des décisions
MIN_SAISONS = 10                                   # historique minimal pour estimer un bruit
P_STABLE = 0.10                                    # historique « stable » : test de Mann-Kendall non significatif à 10 %
# Critères de comparabilité d'un département avec le Rhône (section 3 de 03_attribution.md).
# Ils portent sur le climat, le couvert et l'histoire des feux, jamais sur un résultat de 2027.
CRIT_CORR_METEO = 0.70       # corrélation annuelle des jours de niveau 2 (mêmes étés chauds)
CRIT_RATIO_IFM = (0.75, 1.33)  # IFM moyen d'été rapporté à celui du Rhône
CRIT_BOISEMENT = (0.5, 2.0)  # taux de boisement rapporté à celui du Rhône
CRIT_CORR_FEUX = 0.30        # corrélation de rang des feux ≥ 1 ha par an (hors Rhône)
# Ajouté après un premier passage sur les quatre critères ci-dessus, avant tout résultat d'effet : la part des
# interventions « feux de végétation » (DGSCGC) déclarée à la BDIFF mesure la façon dont chaque SDIS remplit
# la base. Si elle diffère beaucoup du Rhône, « même mesure » n'est pas respecté (voir journal, D-14).
CRIT_DECLARATION = (0.5, 2.0)  # taux de déclaration BDIFF rapporté à celui du Rhône
MIN_FEUX_FIABLE = 10           # une couverture sur moins de 10 feux n'est pas retenue pour estimer le bruit
GRAINE = 2027
rng = np.random.default_rng(GRAINE)

COULEUR = {"serie": "#4C9BE8", "accent": "#F28E2B", "gris": "#8A94A6", "texte": "#E6EAF2", "fond": "#0F1724",
           "alerte": "#E15759", "ok": "#59A14F"}


# ----------------------------------------------------------------------------------------------
# Outils statistiques (écrits à la main pour ne dépendre que de numpy)
# ----------------------------------------------------------------------------------------------
def mann_kendall(y: np.ndarray) -> tuple[float, float]:
    """Test de tendance de Mann-Kendall (sans correction d'ex æquo). Renvoie (tau, p bilatérale)."""
    y = np.asarray(y, float)
    n = len(y)
    s = sum(np.sign(y[j] - y[i]) for i in range(n - 1) for j in range(i + 1, n))
    var = n * (n - 1) * (2 * n + 5) / 18
    z = 0.0 if s == 0 else (s - np.sign(s)) / math.sqrt(var)
    p = math.erfc(abs(z) / math.sqrt(2))
    return float(s / (n * (n - 1) / 2)), float(p)


def theil_sen(x: np.ndarray, y: np.ndarray) -> float:
    pentes = [(y[j] - y[i]) / (x[j] - x[i]) for i in range(len(x) - 1) for j in range(i + 1, len(x))]
    return float(np.median(pentes))


def wilson(k: float, n: float, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    d = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return (c - h, c + h)


def rang(x: pd.Series) -> pd.Series:
    return x.rank(method="average")


# ----------------------------------------------------------------------------------------------
# 1. Séries annuelles : jours de renforcement, feux couverts, couverture, rendement
# ----------------------------------------------------------------------------------------------
def charger() -> dict[str, pd.DataFrame]:
    return {n: pd.read_parquet(MARTS / f"{n}.parquet") for n in
            ("fct_ifm_jour", "ref_ifm_seuils", "fct_feux", "dim_departements", "fct_danger_jour", "fct_sdis_feux_vegetation")}


def dans_saison(dates: pd.Series) -> pd.Series:
    md = dates.dt.month * 100 + dates.dt.day
    return (md >= DEBUT_SAISON[0] * 100 + DEBUT_SAISON[1]) & (md <= FIN_SAISON[0] * 100 + FIN_SAISON[1])


def series_annuelles(d: dict) -> pd.DataFrame:
    """Une ligne par (année, département) : J2, J3, F, F2, F3.
    Niveau reconstitué = IFM du jour ≥ seuil équivalent du département (calibré sur les bulletins 2024-2026)."""
    seuils = d["ref_ifm_seuils"].set_index("code_departement")
    s2 = seuils.seuil_ifm_niveau2
    s3 = seuils.seuil_ifm_niveau3.fillna(np.inf)  # Savoie et Haute-Savoie : aucun jour de niveau 3 observé
    ifm = d["fct_ifm_jour"]
    ifm = ifm[ifm.point.str.startswith("dep_")].copy()           # un point par département
    ifm["date"] = pd.to_datetime(ifm["date"])
    ifm["annee"] = ifm.date.dt.year
    ifm["n2"] = ifm.ifm >= ifm.code_departement.map(s2)
    ifm["n3"] = ifm.ifm >= ifm.code_departement.map(s3)
    saison = ifm[dans_saison(ifm.date) & ifm.annee.between(2006, 2026)]
    j = saison.groupby(["annee", "code_departement"]).agg(J2=("n2", "sum"), J3=("n3", "sum"),
                                                          jours=("n2", "size"), ifm_moyen=("ifm", "mean"))
    feux = d["fct_feux"].copy()
    feux["date_alerte"] = pd.to_datetime(feux.date_alerte)
    feux = feux[feux.code_departement.isin(seuils.index) & feux.annee.isin(ANNEES) & dans_saison(feux.date_alerte)
                & (feux.surface_ha >= SEUIL_FEU_HA)]
    feux = feux.merge(saison[["code_departement", "date", "n2", "n3"]], left_on=["code_departement", "date_alerte"],
                      right_on=["code_departement", "date"], how="left")
    f = feux.groupby(["annee", "code_departement"]).agg(F=("n2", "size"), F2=("n2", "sum"), F3=("n3", "sum"))
    t = j.join(f, how="left").fillna({"F": 0, "F2": 0, "F3": 0})
    return t


def agreger(t: pd.DataFrame, deps: list[str] | None = None) -> pd.DataFrame:
    x = t if deps is None else t[t.index.get_level_values(1).isin(deps)]
    a = x.groupby(level=0)[["J2", "J3", "jours", "F", "F2", "F3"]].sum()
    a["C2"] = a.F2 / a.F.replace(0, np.nan)
    a["C3"] = a.F3 / a.F.replace(0, np.nan)
    a["R2"] = a.F2 / a.J2.replace(0, np.nan)
    a["P2"] = np.nan
    return a


# ----------------------------------------------------------------------------------------------
# 2. Référence, tendance, bruit, seuil d'alerte
# ----------------------------------------------------------------------------------------------
def historique_stable(serie: pd.Series) -> tuple[int, float, float]:
    """Plus ancienne année de départ (≤ 2015) pour laquelle la série [départ, 2025] n'a pas de tendance
    significative (Mann-Kendall p > P_STABLE) et compte au moins MIN_SAISONS saisons."""
    for debut in range(2006, 2016):
        s = serie.loc[debut:2025].dropna()
        if len(s) < MIN_SAISONS:
            continue
        tau, p = mann_kendall(s.values)
        if p > P_STABLE:
            return debut, tau, p
    s = serie.loc[2016:2025].dropna()
    tau, p = mann_kendall(s.values)
    return 2016, tau, p


def bruit(serie: pd.Series, debut: int, annee_test: int = 2025) -> dict:
    """Bruit de la série à saison équivalente, sur l'historique [debut, annee_test - 1] puis valeur de l'année test."""
    h = serie.loc[debut:annee_test - 1].dropna()
    d_abs = h.diff().dropna()
    d_rel = (h.pct_change().replace([np.inf, -np.inf], np.nan)).dropna()
    ref = serie.loc[annee_test - 5:annee_test - 1].median()        # médiane des 5 saisons équivalentes précédentes
    ref_h = h.median()
    val = serie.get(annee_test, np.nan)
    return {"n_saisons": len(h), "mediane_historique": ref_h, "reference_5_ans": ref, "min": h.min(), "max": h.max(),
            "ecart_type": h.std(ddof=1), "var_abs_max": d_abs.abs().max(), "var_abs_p90": d_abs.abs().quantile(.9),
            "var_rel_max": d_rel.abs().max(), "var_rel_mediane": d_rel.abs().median(),
            "valeur_test": val, "ecart_a_la_reference": val - ref,
            "ecart_en_ecarts_types": (val - ref) / h.std(ddof=1) if h.std(ddof=1) else np.nan}


def variations_fiables(c2: pd.Series, f: pd.Series, debut: int) -> pd.Series:
    """Variations de C(2) entre deux étés consécutifs dont chacun compte au moins MIN_FEUX_FIABLE feux."""
    h = c2.loc[debut:2024]
    ok = f.loc[debut:2025] >= MIN_FEUX_FIABLE
    out = {}
    for y in range(debut + 1, 2025):
        if ok.get(y) and ok.get(y - 1):
            out[y] = c2[y] - c2[y - 1]
    return pd.Series(out)


def sensibilite_seuil_ha(d: dict) -> pd.DataFrame:
    """Que change la taille retenue pour « feu significatif » ? Région, 20 étés reconstitués."""
    regions = sorted(d["ref_ifm_seuils"].code_departement)
    seuils = d["ref_ifm_seuils"].set_index("code_departement")
    ifm = d["fct_ifm_jour"]
    ifm = ifm[ifm.point.str.startswith("dep_")].copy()
    ifm["date"] = pd.to_datetime(ifm["date"])
    ifm["n2"] = ifm.ifm >= ifm.code_departement.map(seuils.seuil_ifm_niveau2)
    ifm["n3"] = ifm.ifm >= ifm.code_departement.map(seuils.seuil_ifm_niveau3.fillna(np.inf))
    w = ifm[dans_saison(ifm.date) & ifm.date.dt.year.between(2006, 2025)]
    J2, J3 = int(w.n2.sum()), int(w.n3.sum())
    feux = d["fct_feux"].copy()
    feux["date_alerte"] = pd.to_datetime(feux.date_alerte)
    feux = feux[feux.code_departement.isin(regions) & feux.annee.isin(ANNEES) & dans_saison(feux.date_alerte)]
    feux = feux.merge(w[["code_departement", "date", "n2", "n3"]], left_on=["code_departement", "date_alerte"],
                      right_on=["code_departement", "date"], how="left")
    lignes = []
    for ha in (0.0, 0.1, 0.5, 1.0, 5.0, 10.0):
        x = feux[feux.surface_ha >= ha] if ha else feux
        F, F2, F3 = len(x), int(x.n2.sum()), int(x.n3.sum())
        lignes.append({"seuil_ha": ha, "feux": F, "C2": F2 / F, "C3": F3 / F, "R2": F2 / J2, "R3": F3 / J3,
                       "R3_sur_R2": (F3 / J3) / (F2 / J2)})
    return pd.DataFrame(lignes).set_index("seuil_ha")


def rendement_relatif(ara: pd.DataFrame) -> dict:
    """R(3)/R(2) sur 20 étés : valeur poolée, intervalle par rééchantillonnage des étés, sans chaque été."""
    def rapport(x):
        return (x.F3.sum() / x.J3.sum()) / (x.F2.sum() / x.J2.sum())
    pool = rapport(ara)
    boot = [rapport(ara.sample(len(ara), replace=True, random_state=int(s))) for s in rng.integers(0, 10**6, 2000)]
    loo = {int(y): rapport(ara.drop(y)) for y in ara.index}
    return {"R3_sur_R2_pool": pool, "ic95_bas": float(np.quantile(boot, .025)), "ic95_haut": float(np.quantile(boot, .975)),
            "sans_un_ete_min": min(loo.values()), "sans_un_ete_max": max(loo.values()),
            "sans_2022": loo[2022], "sans_2015": loo[2015], "R2_pool": ara.F2.sum() / ara.J2.sum(),
            "R3_pool": ara.F3.sum() / ara.J3.sum()}


def profil_saison(d: dict, t: pd.DataFrame) -> pd.DataFrame:
    """Répartition par mois, dans la fenêtre de saison, des feux ≥ 1 ha (région) et des jours de niveau ≥ 2 (Rhône)."""
    regions = sorted(d["ref_ifm_seuils"].code_departement)
    seuils = d["ref_ifm_seuils"].set_index("code_departement")
    feux = d["fct_feux"].copy()
    feux["date_alerte"] = pd.to_datetime(feux.date_alerte)
    feux = feux[feux.code_departement.isin(regions) & feux.annee.isin(ANNEES) & dans_saison(feux.date_alerte)
                & (feux.surface_ha >= SEUIL_FEU_HA)]
    ifm = d["fct_ifm_jour"]
    ifm = ifm[ifm.point == "dep_69"].copy()
    ifm["date"] = pd.to_datetime(ifm["date"])
    ifm = ifm[dans_saison(ifm.date) & ifm.date.dt.year.between(2006, 2025)]
    ifm["n2"] = ifm.ifm >= seuils.loc["69", "seuil_ifm_niveau2"]
    return pd.DataFrame({"feux_ge_1ha_region": feux.groupby(feux.date_alerte.dt.month).size(),
                         "jours_n2_rhone": ifm.groupby(ifm.date.dt.month).n2.sum()}).fillna(0).astype(int)


def puissance_hypothetique(n_interventions_par_saison: float, part_jours_danger: float, saisons: int = 3) -> pd.DataFrame:
    """Plus petite différence de proportions détectable (test bilatéral 5 %, puissance 80 %), entre le Rhône et un groupe
    de même taille, pour un résultat binaire de proportion de base p0, sur les seuls jours de niveau ≥ 2.
    Exemple de lecture : p0 = 20 % des feux dépassant la taille S, effectif n par bras. Hypothèse : les interventions
    se répartissent comme les jours (borne basse : elles se concentrent en réalité sur les jours de danger)."""
    n = n_interventions_par_saison * part_jours_danger * saisons
    lignes = []
    for p0 in (0.05, 0.10, 0.20, 0.30):
        emd = 2.8 * math.sqrt(2 * p0 * (1 - p0) / n)
        lignes.append({"p0": p0, "n_par_bras": round(n), "difference_detectable_points": emd,
                       "en_relatif": emd / p0})
    return pd.DataFrame(lignes).set_index("p0")


def indicateurs_contexte(d: dict, t: pd.DataFrame) -> pd.DataFrame:
    """Indicateurs 9 et 10 de l'atelier 1 : part des feux ≥ 1 ha hors saison du bulletin ; feux ≥ 1 ha en saison
    pour 100 000 ha boisés (région et Rhône)."""
    regions = sorted(d["ref_ifm_seuils"].code_departement)
    dep = d["dim_departements"].set_index("code_departement")
    feux = d["fct_feux"].copy()
    feux["date_alerte"] = pd.to_datetime(feux.date_alerte)
    f = feux[feux.code_departement.isin(regions) & feux.annee.isin(ANNEES) & (feux.surface_ha >= SEUIL_FEU_HA)]
    f = f.assign(en_saison=dans_saison(f.date_alerte))
    g = f.groupby("annee").en_saison.agg(["size", "sum"])
    out = pd.DataFrame({"feux_total": g["size"], "feux_en_saison": g["sum"]})
    out["part_hors_saison"] = 1 - out.feux_en_saison / out.feux_total
    ha_reg = dep.loc[regions, "surface_boisee_ha"].sum()
    out["densite_region_pour_100000_ha"] = out.feux_en_saison / ha_reg * 1e5
    f69 = t.xs("69", level=1).F
    out["densite_rhone_pour_100000_ha"] = f69.reindex(out.index) / dep.loc["69", "surface_boisee_ha"] * 1e5
    return out


def decomposition_mensuelle(d: dict) -> pd.DataFrame:
    """Décomposition additive classique (tendance = moyenne mobile centrée 12 mois, saisonnalité = moyenne
    mensuelle de l'écart à la tendance, résidu = reste). Nombre de feux BDIFF par mois, région, 2006-2025."""
    feux = d["fct_feux"].copy()
    feux["date_alerte"] = pd.to_datetime(feux.date_alerte)
    seuils = d["ref_ifm_seuils"].code_departement
    f = feux[feux.code_departement.isin(seuils) & feux.annee.isin(ANNEES)]
    m = f.groupby(f.date_alerte.dt.to_period("M")).size()
    m = m.reindex(pd.period_range("2006-01", "2025-12", freq="M"), fill_value=0).astype(float)
    tend = m.rolling(12, center=True).apply(lambda v: (0.5 * v[0] + v[1:-1].sum() + 0.5 * v[-1]) / 12, raw=True)
    ecart = m - tend
    saison = ecart.groupby(ecart.index.month).mean()
    saison -= saison.mean()
    sais = pd.Series([saison[p.month] for p in m.index], index=m.index)
    res = m - tend - sais
    return pd.DataFrame({"observe": m, "tendance": tend, "saisonnalite": sais, "residu": res})


def profil_semaine(d: dict) -> pd.DataFrame:
    feux = d["fct_feux"].copy()
    feux["date_alerte"] = pd.to_datetime(feux.date_alerte)
    seuils = d["ref_ifm_seuils"].code_departement
    f = feux[feux.code_departement.isin(seuils) & feux.annee.isin(ANNEES)]
    f = f.assign(jour=f.date_alerte.dt.dayofweek)
    out = {}
    for nom, x in {"tous les feux": f, "feux d'été": f[dans_saison(f.date_alerte)],
                   "feux d'été ≥ 1 ha": f[dans_saison(f.date_alerte) & (f.surface_ha >= SEUIL_FEU_HA)]}.items():
        c = x.jour.value_counts().reindex(range(7), fill_value=0)
        n, we = c.sum(), c[5] + c[6]
        lo, hi = wilson(we, n)
        out[nom] = {"feux": n, "part_week_end": we / n, "ic_bas": lo, "ic_haut": hi, "attendu_si_neutre": 2 / 7}
    return pd.DataFrame(out).T


# ----------------------------------------------------------------------------------------------
# 3. Comparabilité et bruit d'attribution
# ----------------------------------------------------------------------------------------------
def taux_declaration(d: dict) -> pd.Series:
    """Part des interventions « feux de végétation » (DGSCGC) retrouvée dans la BDIFF, 2014-2024, par département."""
    s = d["fct_sdis_feux_vegetation"]
    s = s[s.annee.between(2014, 2024) & s.feux_vegetation.notna()]
    g = s.groupby("code_departement")[["feux_vegetation", "feux_bdiff"]].sum()
    return g.feux_bdiff / g.feux_vegetation


def comparabilite(t: pd.DataFrame, dep: pd.DataFrame, decl: pd.Series) -> pd.DataFrame:
    deps = sorted(t.index.get_level_values(1).unique())
    j2 = t.J2.unstack().loc[2006:2025]
    f1 = t.F.unstack().loc[2006:2025]
    f2 = t.F2.unstack().loc[2006:2025]
    ifm = t.ifm_moyen.unstack().loc[2006:2025]
    dep = dep.set_index("code_departement")
    boisement = dep.surface_boisee_ha / dep.surface_ha
    lignes = []
    for c in deps:
        lignes.append({
            "departement": c, "nom": dep.libelle_departement.get(c, c),
            "corr_meteo": j2["69"].corr(j2[c]) if c != "69" else 1.0,
            "ratio_ifm": ifm[c].mean() / ifm["69"].mean(),
            "ratio_boisement": boisement[c] / boisement["69"],
            "corr_feux": rang(f1["69"]).corr(rang(f1[c])) if c != "69" else 1.0,
            "feux_ge1ha_par_an": f1[c].mean(),
            "boisement": boisement[c],
            "ha_boises": dep.surface_boisee_ha.get(c, np.nan),
            "jours_n2_par_an": j2[c].mean(),
            "taux_declaration": decl.get(c, np.nan),
            "ratio_declaration": decl.get(c, np.nan) / decl.get("69"),
        })
    r = pd.DataFrame(lignes).set_index("departement")
    r["comparable"] = (
        (r.corr_meteo >= CRIT_CORR_METEO) & r.ratio_ifm.between(*CRIT_RATIO_IFM)
        & r.ratio_boisement.between(*CRIT_BOISEMENT) & (r.corr_feux >= CRIT_CORR_FEUX)
        & r.ratio_declaration.between(*CRIT_DECLARATION))
    r.loc["69", "comparable"] = False
    return r


def placebo(t: pd.DataFrame, groupe: list[str], traite: str = "69") -> pd.DataFrame:
    """Différence de différences « placebo » : pour chaque année t de l'historique, on mesure l'écart entre la
    variation du Rhône et celle du groupe, alors qu'aucune action n'a eu lieu. Sa dispersion est le bruit
    d'attribution : un effet de 2027 doit la dépasser pour être attribué.
    Résultat Y = feux ≥ 1 ha par jour de niveau ≥ 2, sur la période de 2 saisons (t-1, t) contre (t-3, t-2)."""
    f2 = t.F2.unstack(); j2 = t.J2.unstack(); f = t.F.unstack()

    def y(deps, annees):
        return f2.loc[annees, deps].sum().sum() / max(j2.loc[annees, deps].sum().sum(), 1)

    lignes = []
    for an in range(2009, 2026):
        av, ap = [an - 3, an - 2], [an - 1, an]
        dr = y([traite], ap) - y([traite], av)
        dg = y(groupe, ap) - y(groupe, av)
        lignes.append({"annee": an, "delta_traite": dr, "delta_groupe": dg, "did": dr - dg,
                       "feux_traite_periode": f.loc[ap, traite].sum(), "jours_traite_periode": j2.loc[ap, traite].sum()})
    return pd.DataFrame(lignes).set_index("annee")


def effet_minimal_detectable(p: pd.DataFrame, reference: float) -> dict:
    s = p.did.std(ddof=1)
    seuil95 = p.did.abs().quantile(0.95)
    return {"ecart_type_did": s, "max_abs_did": p.did.abs().max(), "p95_abs_did": seuil95,
            "reference_Y": reference, "emd_relatif_max": p.did.abs().max() / reference if reference else np.nan}


# ----------------------------------------------------------------------------------------------
# Figures
# ----------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------------
# 4. Aide à la décision : ce que rapporte chaque jour, et ce que donne une enveloppe de jours
# ----------------------------------------------------------------------------------------------
ENVELOPPES = range(0, 91)   # jours de niveau 2 (hors niveau 3) qu'un département s'autorise par saison


def jours_et_feux(d: dict) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Jours de saison 2006-2026 (un point par département, niveau reconstitué) et feux ≥ 1 ha 2006-2025."""
    seuils = d["ref_ifm_seuils"].set_index("code_departement")
    ifm = d["fct_ifm_jour"]
    ifm = ifm[ifm.point.str.startswith("dep_")].copy()
    ifm["date"] = pd.to_datetime(ifm["date"])
    ifm["annee"] = ifm.date.dt.year
    ifm["n2"] = ifm.ifm >= ifm.code_departement.map(seuils.seuil_ifm_niveau2)
    ifm["n3"] = ifm.ifm >= ifm.code_departement.map(seuils.seuil_ifm_niveau3.fillna(np.inf))
    jours = ifm[dans_saison(ifm.date) & ifm.annee.between(2006, 2026)].sort_values(["code_departement", "date"])
    feux = d["fct_feux"].copy()
    feux["date"] = pd.to_datetime(feux.date_alerte)
    feux = feux[feux.code_departement.isin(seuils.index) & feux.annee.isin(ANNEES) & dans_saison(feux.date)
                & (feux.surface_ha >= SEUIL_FEU_HA)]
    return jours[["code_departement", "annee", "date", "n2", "n3"]], feux[["code_departement", "annee", "date"]]


def rendement_par_niveau(jours: pd.DataFrame, feux: pd.DataFrame) -> pd.DataFrame:
    """Feux ≥ 1 ha par jour selon le niveau du jour : c'est le prix, en jours, d'un feu de plus couvert."""
    j = jours[jours.annee.isin(ANNEES)].copy()
    j["bande"] = np.where(j.n3, "niveau 3", np.where(j.n2, "niveau 2 seul", "niveau 1"))
    f = feux.merge(j[["code_departement", "date", "bande"]], on=["code_departement", "date"], how="left")
    lignes = []
    for perim, deps in (("region", None), ("rhone", ["69"])):
        jj = j if deps is None else j[j.code_departement.isin(deps)]
        ff = f if deps is None else f[f.code_departement.isin(deps)]
        for b in ("niveau 1", "niveau 2 seul", "niveau 3"):
            nj, nf = int((jj.bande == b).sum()), int((ff.bande == b).sum())
            lignes.append({"perimetre": perim, "bande": b, "jours": nj, "feux": nf,
                           "feux_pour_100_jours": 100 * nf / nj if nj else np.nan,
                           "jours_par_feu": nj / nf if nf else np.nan})
    return pd.DataFrame(lignes)


def enveloppe(jours: pd.DataFrame, feux: pd.DataFrame) -> pd.DataFrame:
    """Règle réaliste (sans connaître la suite de la saison) : on renforce tous les jours de niveau 3, et les jours
    de niveau 2 dans l'ordre où ils arrivent, jusqu'à épuisement de l'enveloppe N. Pour chaque N : couverture,
    jours mobilisés par saison, part des saisons où l'enveloppe est épuisée."""
    j = jours[jours.annee.isin(ANNEES)].copy()
    j["rang2"] = (j.n2 & ~j.n3).groupby([j.code_departement, j.annee]).cumsum()
    j = j.merge(feux.groupby(["code_departement", "date"]).size().rename("nf").reset_index(),
                on=["code_departement", "date"], how="left").fillna({"nf": 0})
    total2 = (j.n2 & ~j.n3).groupby([j.code_departement, j.annee]).sum()
    lignes = []
    for perim, deps in (("region", None), ("rhone", ["69"])):
        jj = j if deps is None else j[j.code_departement.isin(deps)]
        t2 = total2 if deps is None else total2[total2.index.get_level_values(0).isin(deps)]
        ftot = jj.nf.sum()
        for n in ENVELOPPES:
            mob = jj.n3 | (jj.n2 & ~jj.n3 & (jj.rang2 <= n))
            par_saison = mob.groupby([jj.code_departement, jj.annee]).sum()
            lignes.append({"perimetre": perim, "enveloppe": n, "feux_couverts": int(jj.nf[mob].sum()),
                           "feux_saison": int(ftot), "couverture": jj.nf[mob].sum() / ftot,
                           "jours_moyens": par_saison.mean(), "jours_p90": par_saison.quantile(.9),
                           "jours_max": int(par_saison.max()), "part_saisons_epuisees": float((t2 > n).mean())})
    return pd.DataFrame(lignes)


def repere_jours_rhone(jours: pd.DataFrame) -> dict:
    """Jours de niveau ≥ 2 (reconstitués) par saison dans le Rhône : médiane, été chaud, maximum, 2026."""
    r = jours[jours.code_departement == "69"].groupby("annee").n2.sum()
    h = r.loc[2006:2025]
    return {"mediane_2006_2025": float(h.median()), "p75": float(h.quantile(.75)), "p90": float(h.quantile(.9)),
            "max_2006_2025": int(h.max()), "saison_2026": int(r.get(2026, np.nan)),
            "saisons_sup_20_jours": int((h > 20).sum())}


def fig_enveloppe(env: pd.DataFrame, rep: dict):
    style()
    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    for perim, coul, lib in (("region", COULEUR["serie"], "Auvergne-Rhône-Alpes (632 feux)"),
                             ("rhone", COULEUR["accent"], "Rhône (40 feux)")):
        e = env[env.perimetre == perim]
        ax.plot(e.enveloppe, 100 * e.couverture, color=coul, lw=2, label=lib)
    for x, lib in ((rep["mediane_2006_2025"], "Rhône : été médian"), (rep["max_2006_2025"], "Rhône : maximum 2006-2025")):
        ax.axvline(x, color=COULEUR["gris"], lw=.8, ls="--")
        ax.text(x + 1, 4, lib, color=COULEUR["gris"], fontsize=8)
    ax.set_xlabel("enveloppe : jours de niveau 2 autorisés par saison, en plus des jours de niveau 3")
    ax.set_ylabel("feux ≥ 1 ha couverts, en %")
    ax.set_ylim(0, 100); ax.set_xlim(0, 90)
    ax.legend(frameon=False, loc="lower right")
    ax.set_title("Ce que chaque enveloppe de jours de niveau 2 aurait couvert, saisons 2006-2025",
                 loc="left", fontsize=10.5, color=COULEUR["texte"])
    fig.text(0.01, 0.01, "Saisons 2006-2025, niveau reconstitué ; niveau 3 toujours renforcé, niveau 2 dans l'ordre d'arrivée.",
             fontsize=7.5, color=COULEUR["gris"])
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(SORTIE / "s3_enveloppe.png", dpi=150)
    plt.close(fig)


# ----------------------------------------------------------------------------------------------
# 5. Les questions de la commande : les deux plaintes des chefs de centre, le Rhône face aux autres
# ----------------------------------------------------------------------------------------------
def plaintes(jours: pd.DataFrame, feux: pd.DataFrame) -> pd.DataFrame:
    """« L'indice annonce un danger élevé sans feu » et « des feux partent quand l'indice est au plus bas »."""
    j = jours[jours.annee.isin(ANNEES)].merge(feux.groupby(["code_departement", "date"]).size().rename("nf").reset_index(),
                                             on=["code_departement", "date"], how="left").fillna({"nf": 0})
    lignes = []
    for nom, m in (("niveau ≥ 2", j.n2), ("niveau ≥ 3", j.n3)):
        x = j[m]
        lignes.append({"mesure": f"jours {nom} sans feu ≥ 1 ha", "valeur": float((x.nf == 0).mean()),
                       "numerateur": int((x.nf == 0).sum()), "denominateur": int(len(x))})
    lignes.append({"mesure": "feux ≥ 1 ha de saison partis un jour de niveau 1", "valeur": float(j.nf[~j.n2].sum() / j.nf.sum()),
                   "numerateur": int(j.nf[~j.n2].sum()), "denominateur": int(j.nf.sum())})
    return pd.DataFrame(lignes)


def departements(jours: pd.DataFrame, feux: pd.DataFrame, d: dict, decl: pd.Series) -> pd.DataFrame:
    """Comportement de l'indice dans chaque département de la région, 20 saisons (niveau reconstitué)."""
    j = jours[jours.annee.isin(ANNEES)].merge(feux.groupby(["code_departement", "date"]).size().rename("nf").reset_index(),
                                             on=["code_departement", "date"], how="left").fillna({"nf": 0})
    noms = d["dim_departements"].set_index("code_departement").libelle_departement
    lignes = []
    for dep, x in j.groupby("code_departement"):
        f = x.nf.sum()
        lignes.append({"code_departement": dep, "departement": noms.get(dep, dep), "feux_ge_1ha": int(f),
                       "couverture_seuil2": x.nf[x.n2].sum() / f if f else np.nan,
                       "couverture_seuil3": x.nf[x.n3].sum() / f if f else np.nan,
                       "jours_niveau2_par_ete": x.n2.sum() / len(ANNEES),
                       "jours_niveau2_sans_feu": float((x[x.n2].nf == 0).mean()),
                       "feux_bdiff_pour_100_interventions": float(100 * decl.get(dep, np.nan))})
    return pd.DataFrame(lignes).set_index("code_departement")


def national(d: dict) -> pd.DataFrame:
    """Le Rhône face à la France : bulletins réels (96 départements) et statistiques des SIS (2014-2024)."""
    dj = d["fct_danger_jour"]
    dj = dj[dj.niveau_j1.notna()]
    j2 = (dj.niveau_j1 >= 2).groupby([dj.code_departement, dj.annee]).sum().unstack()
    sis = d["fct_sdis_feux_vegetation"]
    sis = sis[sis.annee.between(2014, 2024) & sis.feux_vegetation.notna()]
    g = sis.groupby("code_departement")[["feux_bdiff", "feux_vegetation"]].sum()
    taux = 100 * g.feux_bdiff / g.feux_vegetation
    inter = sis.groupby("code_departement").feux_vegetation.mean()
    lignes = []
    for an in j2.columns:
        lignes.append({"mesure": f"jours de niveau ≥ 2 en {an}", "rhone": float(j2.loc["69", an]),
                       "mediane_france": float(j2[an].median()), "rang_rhone": int(j2[an].rank(ascending=False, method="min")["69"]),
                       "nb_departements": int(j2[an].notna().sum())})
    lignes.append({"mesure": "interventions feux de végétation par an (2014-2024)", "rhone": float(inter["69"]),
                   "mediane_france": float(inter.median()), "rang_rhone": int(inter.rank(ascending=False, method="min")["69"]),
                   "nb_departements": int(len(inter))})
    lignes.append({"mesure": "feux BDIFF pour 100 interventions (2014-2024)", "rhone": float(taux["69"]),
                   "mediane_france": float(taux.median()), "rang_rhone": int(taux.rank(ascending=False, method="min")["69"]),
                   "nb_departements": int(len(taux))})
    # couverture et part des jours selon le seuil, bulletins réels 2024-2025
    fe = d["fct_feux"]
    fe = fe[fe.annee.isin([2024, 2025]) & (fe.surface_ha >= SEUIL_FEU_HA) & fe.niveau_j1.notna()]
    dj2 = dj[dj.annee.isin([2024, 2025])]
    regions = set(d["ref_ifm_seuils"].code_departement)
    for nom, deps in (("France", None), ("région", regions), ("Rhône", {"69"})):
        f = fe if deps is None else fe[fe.code_departement.isin(deps)]
        x = dj2 if deps is None else dj2[dj2.code_departement.isin(deps)]
        for s_ in (2, 3):
            lignes.append({"mesure": f"bulletins 2024-2025, {nom}, seuil {s_} : feux couverts",
                           "rhone": float((f.niveau_j1 >= s_).mean()) if len(f) else np.nan, "mediane_france": np.nan,
                           "rang_rhone": np.nan, "nb_departements": int(len(f))})
            lignes.append({"mesure": f"bulletins 2024-2025, {nom}, seuil {s_} : part des jours", "rhone": float((x.niveau_j1 >= s_).mean()),
                           "mediane_france": np.nan, "rang_rhone": np.nan, "nb_departements": int(len(x))})
    return pd.DataFrame(lignes).set_index("mesure")


# ----------------------------------------------------------------------------------------------
# 6. Prévoir : la saison 2027 avant qu'elle commence, la fin de saison pendant qu'elle se déroule,
#    et un modèle de probabilité de feu comparé au niveau de la Météo des forêts
# ----------------------------------------------------------------------------------------------
def previsions(d: dict) -> dict:
    import prevision as pv
    jr = pv.jours_saison(d["fct_ifm_jour"], d["ref_ifm_seuils"])
    out = {}
    lignes = []
    for dep in sorted(jr.code_departement.unique()):
        for col, nom in (("n2p", "jours de niveau ≥ 2"), ("n2s", "jours de niveau 2 seul")):
            y = pv.comptes(jr, dep, col)
            for debut, tend in ((1959, True), (1959, False), (1991, False)):
                r = pv.resume_loi(pv.loi_saison(y, 2027, debut, tend))
                lignes.append({"code_departement": dep, "serie": nom, "reference": f"{debut}-2026", "tendance": tend, **r})
    out["prevision_2027"] = pd.DataFrame(lignes)
    y69 = pv.comptes(jr, "69")
    out["backtest_annuel"] = pv.backtest_annuel(y69, 1959, True)
    c2p, c2s = pv.cumuls(jr, "69")
    out["backtest_saison"] = pv.backtest_saison(c2p, c2s)
    out["modele"] = modele_feu(d, jr)
    out["serie_rhone"] = y69
    return out


def modele_feu(d: dict, jr: pd.DataFrame) -> dict:
    """Régression logistique : probabilité qu'un feu ≥ 1 ha parte un jour donné dans un département, à partir des
    seules variables météo de la réanalyse. Entraînée sur 2006-2019, testée sur 2020-2025. On la compare au niveau
    reconstitué à nombre de jours de renfort égal dans chaque département."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score
    from sklearn.preprocessing import StandardScaler
    VAR = ["ifm", "ffmc", "dmc", "dc", "isi", "bui", "t_max_c", "hu_moy_pct", "vent_ms", "pluie_mm", "swi_pct"]
    j = jr[jr.annee.isin(ANNEES)]
    m = d["fct_ifm_jour"]
    m = m[m.point.str.startswith("dep_")].copy()
    m["date"] = pd.to_datetime(m["date"])
    j = j.merge(m[["code_departement", "date"] + [v for v in VAR if v != "ifm"]], on=["code_departement", "date"])
    f = d["fct_feux"]
    f = f[f.surface_ha >= SEUIL_FEU_HA].assign(date=lambda x: pd.to_datetime(x.date_alerte))
    j = j.merge(f.groupby(["code_departement", "date"]).size().rename("nf").reset_index(), on=["code_departement", "date"],
                how="left").fillna({"nf": 0})
    j["y"] = (j.nf > 0).astype(int)
    tr, te = j.annee <= 2019, j.annee >= 2020
    sc = StandardScaler().fit(j.loc[tr, VAR])
    lr = LogisticRegression(max_iter=3000, C=0.5).fit(sc.transform(j.loc[tr, VAR]), j.y[tr])
    t = j[te].copy()
    t["p_modele"] = lr.predict_proba(sc.transform(t[VAR]))[:, 1]
    t["ratio_ifm"] = t.ifm / t.code_departement.map(d["ref_ifm_seuils"].set_index("code_departement").seuil_ifm_niveau2)
    courbe = []
    q0 = t.n2p.mean()                     # part des jours de niveau ≥ 2 sur la période de test
    for q in np.round(np.arange(0, 0.61, 0.01), 2):
        ligne = {"part_jours": q}
        for sc_ in ("ratio_ifm", "p_modele"):
            cov = 0
            for _, g in t.groupby("code_departement"):
                # chaque département garde sa part propre de jours de danger, mise à l'échelle de q
                k = min(len(g), int(round(q / q0 * g.n2p.sum())))
                cov += g.nf.values[np.argsort(-g[sc_].values)[:k]].sum()
            ligne[sc_] = cov / t.nf.sum()
        courbe.append(ligne)
    cov_mod = 0
    for _, g in t.groupby("code_departement"):
        cov_mod += g.nf.values[np.argsort(-g.p_modele.values)[:int(g.n2p.sum())]].sum()
    o = t.sort_values("p_modele", ascending=False)
    jours_meme = int(np.searchsorted(o.nf.cumsum().values, t.nf[t.n2p].sum())) + 1
    resume = {"feux_test": int(t.nf.sum()), "jours_niveau2_test": int(t.n2p.sum()), "couverts_niveau2": int(t.nf[t.n2p].sum()),
              "couverts_modele_memes_jours": int(cov_mod), "jours_modele_meme_couverture": jours_meme,
              "auc_ifm": float(roc_auc_score(t.y, t.ifm)), "auc_ratio_ifm": float(roc_auc_score(t.y, t.ratio_ifm)),
              "auc_modele": float(roc_auc_score(t.y, t.p_modele))}
    coef = pd.DataFrame({"variable": VAR, "coefficient_standardise": lr.coef_[0]}).sort_values("coefficient_standardise", key=abs, ascending=False)
    return {"courbe": pd.DataFrame(courbe), "resume": resume, "coefficients": coef}


def fig_prevision(prev: pd.DataFrame, y: pd.Series):
    import prevision as pv
    style()
    t = pv.loi_saison(y, 2027, 1959, True)
    fig, ax = plt.subplots(figsize=(8.6, 4.0))
    bins = np.arange(0, 101, 5)
    ax.hist(np.minimum(t, 100), bins=bins, weights=np.full(len(t), 100 / len(t)), color=COULEUR["serie"], rwidth=.9)
    for x, lib in ((38, "enveloppe 38 j"),):
        ax.axvline(x, color=COULEUR["alerte"], lw=1.2, ls="--")
        ax.text(x + 1, ax.get_ylim()[1] * .9, f"{lib} : {100 * (t > x).mean():.0f} % de risque de dépassement", color=COULEUR["alerte"], fontsize=8.5)
    ax.set_xlabel("jours de niveau ≥ 2 dans le Rhône en 2027 (saison du 4 juin au 1er octobre)")
    ax.set_ylabel("probabilité, en %")
    ax.set_title("Saison 2027 : médiane %d jours, 8 étés sur 10 entre %d et %d" % (np.median(t), np.quantile(t, .1), np.quantile(t, .9)),
                 loc="left", fontsize=10.5, color=COULEUR["texte"])
    fig.text(0.01, 0.01, "Loi binomiale négative avec tendance, ajustée sur 1959-2026 (niveau reconstitué).", fontsize=7.5, color=COULEUR["gris"])
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(SORTIE / "s3_prevision_2027.png", dpi=150)
    plt.close(fig)


def style():
    plt.rcParams.update({"figure.facecolor": COULEUR["fond"], "axes.facecolor": COULEUR["fond"],
                         "savefig.facecolor": COULEUR["fond"], "axes.edgecolor": "#3A465B",
                         "axes.labelcolor": COULEUR["texte"], "xtick.color": COULEUR["texte"],
                         "ytick.color": COULEUR["texte"], "text.color": COULEUR["texte"], "font.size": 11,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                         "grid.color": "#25314A", "grid.linewidth": .6, "font.family": "DejaVu Sans"})


def fig_tendance(ara: pd.DataFrame, blocs: pd.DataFrame):
    style()
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    for a, (col, tit) in zip(ax, [("F", "Feux ≥ 1 ha de saison"), ("J2", "Jours-département de niveau ≥ 2"),
                                  ("C2", "Couverture C(2)")]):
        a.bar(ara.index, ara[col], color=COULEUR["gris"], width=.75)
        for i, (deb, fin) in enumerate([(2006, 2010), (2011, 2015), (2016, 2020), (2021, 2025)]):
            m = ara.loc[deb:fin, col].mean()
            a.hlines(m, deb - .4, fin + .4, color=COULEUR["accent"], lw=2.4)
        a.set_title(tit, loc="left", fontsize=12, color=COULEUR["texte"])
        a.set_xticks([2006, 2010, 2015, 2020, 2025])
    ax[2].set_ylim(0, 1.05)
    fig.tight_layout(rect=(0, .07, 1, 1))
    fig.text(0.01, 0.015, "Gris : chaque été · orange : moyenne de chaque bloc de cinq étés · Auvergne-Rhône-Alpes",
             ha="left", fontsize=10, color="#9AA5B8")
    fig.savefig(SORTIE / "s3_tendance_blocs.png", dpi=150)
    plt.close(fig)


def fig_decomposition(dec: pd.DataFrame):
    style()
    fig, ax = plt.subplots(4, 1, figsize=(11, 8.2), sharex=True)
    x = dec.index.to_timestamp()
    for a, (c, t, col) in zip(ax, [("observe", "Feux par mois (observé)", COULEUR["gris"]),
                                   ("tendance", "Tendance (moyenne mobile 12 mois)", COULEUR["serie"]),
                                   ("saisonnalite", "Saisonnalité (profil mensuel moyen)", COULEUR["accent"]),
                                   ("residu", "Résidu : ce qui reste, le « bruit »", COULEUR["alerte"])]):
        a.plot(x, dec[c], color=col, lw=1.4)
        a.set_title(t, loc="left", fontsize=11)
    fig.tight_layout()
    fig.savefig(SORTIE / "s3_decomposition_mensuelle.png", dpi=150)
    plt.close(fig)


def fig_bruit(rh: pd.DataFrame, ara: pd.DataFrame, bj: dict, bc: dict):  # bc : variation fiable max dans var_abs_max
    style()
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
    a = ax[0]
    s = rh.J2
    a.bar(s.index, s.values, color=[COULEUR["accent"] if y == 2026 else COULEUR["gris"] for y in s.index], width=.75)
    a.axhline(bj["max"], color=COULEUR["alerte"], lw=1.8, ls="--")
    a.set_xticks([2006, 2010, 2015, 2020, 2025])
    a.text(2006, bj["max"] + 3, f"seuil d'alerte : {bj['max']:.0f} jours (maximum observé)", color=COULEUR["alerte"], fontsize=10)
    a.set_title("Rhône · jours de niveau ≥ 2 par été (2026 en orange)", loc="left", fontsize=12)
    b = ax[1]
    c = ara.C2 * 100
    b.plot(c.index, c.values, color=COULEUR["gris"], marker="o", ms=4, lw=1.2)
    b.axhline(bc["mediane_historique"] * 100, color=COULEUR["serie"], lw=1.6)
    b.axhspan((bc["mediane_historique"] - bc["var_abs_max"]) * 100, (bc["mediane_historique"] + bc["var_abs_max"]) * 100,
              color=COULEUR["serie"], alpha=.12)
    b.set_ylim(0, 105)
    b.set_xticks([2006, 2010, 2015, 2020, 2025])
    b.axhline((bc["mediane_historique"] - bc["var_abs_max"]) * 100, color=COULEUR["alerte"], lw=1.6, ls="--")
    b.text(2012.4, (bc["mediane_historique"] - bc["var_abs_max"]) * 100 - 6.5, "seuil d'alerte : 40 %", color=COULEUR["alerte"], fontsize=10)
    b.axhline(17.4, color=COULEUR["gris"], lw=1.4, ls=":")
    b.text(2006.2, 20, "a : couverture au seuil 3, 17 %", color="#9AA5B8", fontsize=10)
    b.set_title("Région · couverture C(2) par été, en %", loc="left", fontsize=12)
    b.text(2012.4, 4, "bande : médiane ± plus forte variation fiable", fontsize=9.5, color="#9AA5B8")
    fig.tight_layout()
    fig.savefig(SORTIE / "s3_bruit.png", dpi=150)
    plt.close(fig)


def fig_placebo(p: pd.DataFrame, ref: float):
    style()
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    ax.bar(p.index, p.did, color=COULEUR["gris"], width=.75)
    ax.axhline(0, color=COULEUR["texte"], lw=.8)
    ax.set_title("Écart placebo Rhône − groupe : variation de R(2) entre deux périodes de deux étés", loc="left", fontsize=11.5)
    ax.set_ylabel("variation de R(2), en feux par jour")
    ax.axhline(ref, color=COULEUR["accent"], lw=1.4, ls="--")
    ax.text(2017.2, ref + .03, "niveau de R(2) dans le Rhône", color=COULEUR["accent"], fontsize=9.5)
    ax.set_xlabel("année de fin de la période « après » (aucune action n'a eu lieu)")
    fig.tight_layout()
    fig.savefig(SORTIE / "s3_placebo.png", dpi=150)
    plt.close(fig)


# ----------------------------------------------------------------------------------------------
def principal():
    d = charger()
    t = series_annuelles(d)
    t.to_csv(SORTIE / "s3_series_departements.csv")
    regions = sorted(d["ref_ifm_seuils"].code_departement)
    ara = agreger(t.loc[t.index.get_level_values(0) <= 2025], regions)
    rh = agreger(t, ["69"])
    ara.to_csv(SORTIE / "s3_serie_region.csv")
    rh.to_csv(SORTIE / "s3_serie_rhone.csv")

    # contrôle : reconstitution contre bulletin réel sur 2024-2025 (région)
    dj = d["fct_danger_jour"]
    dj = dj[dj.code_departement.isin(regions) & dj.annee.isin([2024, 2025]) & dj.niveau_j1.notna()]
    reel = {"J2_bulletin": int((dj.niveau_j1 >= 2).sum()), "J3_bulletin": int((dj.niveau_j1 >= 3).sum())}
    fe = d["fct_feux"]
    fe = fe[fe.code_departement.isin(regions) & fe.annee.isin([2024, 2025]) & (fe.surface_ha >= SEUIL_FEU_HA)
            & fe.niveau_j1.notna()]
    reel.update({"F_bulletin": int(len(fe)), "F2_bulletin": int((fe.niveau_j1 >= 2).sum()),
                 "F3_bulletin": int((fe.niveau_j1 >= 3).sum())})
    rec = ara.loc[[2024, 2025], ["J2", "J3", "F", "F2", "F3"]].sum()
    controle = pd.DataFrame({"bulletin_reel": reel, "reconstitue": {
        "J2_bulletin": rec.J2, "J3_bulletin": rec.J3, "F_bulletin": rec.F, "F2_bulletin": rec.F2, "F3_bulletin": rec.F3}})
    controle.to_csv(SORTIE / "s3_controle_reconstitution.csv")

    # tendance par blocs de cinq étés
    blocs = []
    for col in ("F", "J2", "C2", "R2"):
        ligne = {"indicateur": col}
        for deb, fin in [(2006, 2010), (2011, 2015), (2016, 2020), (2021, 2025)]:
            ligne[f"{deb}-{fin}"] = ara.loc[deb:fin, col].mean()
        tau, p = mann_kendall(ara[col].values)
        ligne.update({"tau_kendall": tau, "p_mann_kendall": p, "pente_theil_sen_par_an": theil_sen(ara.index.values.astype(float), ara[col].values)})
        blocs.append(ligne)
    blocs = pd.DataFrame(blocs).set_index("indicateur")
    blocs.to_csv(SORTIE / "s3_tendance.csv")

    # historique retenu et bruit
    lignes = []
    series = {"J2 région": ara.J2, "F région": ara.F, "C2 région": ara.C2, "R2 région": ara.R2, "J2 Rhône": rh.J2}
    retenus = {}
    for nom, s in series.items():
        debut, tau, p = historique_stable(s.loc[:2025])
        retenus[nom] = debut
        b = bruit(s.loc[:2025], debut)
        lignes.append({"serie": nom, "debut_historique": debut, "tau": tau, "p_mk": p, **b})
    bruits = pd.DataFrame(lignes).set_index("serie")
    bruits.to_csv(SORTIE / "s3_bruit_seuils.csv")

    # J2 du Rhône : 2026 contre l'historique (saison 2026 complète dans l'IFM reconstitué)
    j26 = float(rh.J2.get(2026, np.nan))
    hist = rh.J2.loc[retenus["J2 Rhône"]:2025]

    # incertitude d'échantillonnage de C2, et Rhône « non estimable » par été
    c_ara = wilson(ara.F2.loc[2021:2025].sum(), ara.F.loc[2021:2025].sum())
    c_rh = wilson(rh.F2.loc[:2025].sum(), rh.F.loc[:2025].sum())
    etats = {
        "C2_region_2021_2025": [ara.F2.loc[2021:2025].sum() / ara.F.loc[2021:2025].sum(), *c_ara,
                                int(ara.F.loc[2021:2025].sum())],
        "C2_region_2006_2025": [ara.F2.sum() / ara.F.sum(), *wilson(ara.F2.sum(), ara.F.sum()), int(ara.F.sum())],
        "C3_region_2006_2025": [ara.F3.sum() / ara.F.sum(), *wilson(ara.F3.sum(), ara.F.sum()), int(ara.F.sum())],
        "C2_rhone_2006_2025": [rh.F2.loc[:2025].sum() / rh.F.loc[:2025].sum(), *c_rh, int(rh.F.loc[:2025].sum())],
        "saisons_rhone_sans_feu": [int((rh.F.loc[:2025] == 0).sum()), np.nan, np.nan, 20],
    }
    pd.DataFrame(etats, index=["valeur", "ic95_bas", "ic95_haut", "effectif"]).T.to_csv(SORTIE / "s3_intervalles.csv")

    # variations fiables de C(2) et zones
    vf = variations_fiables(ara.C2, ara.F, retenus["C2 région"])
    fiable = ara[(ara.F >= MIN_FEUX_FIABLE)].C2.loc[retenus["C2 région"]:2024]
    zones = {"mediane_C2": float(ara.C2.loc[retenus["C2 région"]:2024].median()),
             "plus_forte_baisse_fiable": float(vf.min()), "plus_forte_hausse_fiable": float(vf.max()),
             "variation_abs_max_fiable": float(vf.abs().max()),
             "n_variations_fiables": int(len(vf)), "saisons_fiables": int(len(fiable)),
             "p10_saisons_fiables": float(fiable.quantile(.10)), "min_saisons_fiables": float(fiable.min()),
             "seuil_alerte_C2": float(ara.C2.loc[retenus["C2 région"]:2024].median() - vf.abs().max())}
    pd.Series(zones).to_csv(SORTIE / "s3_zones_C2.csv", header=["valeur"])
    vf.to_csv(SORTIE / "s3_variations_fiables_C2.csv", header=["delta_C2"])
    sens = sensibilite_seuil_ha(d); sens.to_csv(SORTIE / "s3_sensibilite_taille_feu.csv")
    rr = rendement_relatif(ara); pd.Series(rr).to_csv(SORTIE / "s3_rendement_relatif.csv", header=["valeur"])
    prof = profil_saison(d, t); prof.to_csv(SORTIE / "s3_profil_saison.csv")
    sdis = d["fct_sdis_feux_vegetation"]
    n69 = sdis[(sdis.code_departement == "69") & sdis.annee.between(2014, 2024)].feux_vegetation.mean()
    pw = puissance_hypothetique(n69, 14 / 120)
    pw.to_csv(SORTIE / "s3_puissance_hypothetique.csv")

    ctx = indicateurs_contexte(d, t.loc[t.index.get_level_values(0) <= 2025]); ctx.to_csv(SORTIE / "s3_contexte.csv")
    lc = []
    for nom in ("part_hors_saison", "densite_region_pour_100000_ha", "densite_rhone_pour_100000_ha"):
        deb, tau, p = historique_stable(ctx[nom])
        lc.append({"serie": nom, "debut_historique": deb, "p_mk": p, **bruit(ctx[nom], deb)})
    pd.DataFrame(lc).set_index("serie").to_csv(SORTIE / "s3_bruit_contexte.csv")

    # écart visé contre bruit
    objectif = {
        "C_option_depart_seuil3_20_etes": float(ara.F3.sum() / ara.F.sum()),
        "C_option_depart_seuil3_bulletins_2024_2025": 5 / 47,
        "C_cible_seuil2_20_etes": float(ara.F2.sum() / ara.F.sum()),
        "C_cible_seuil2_bulletins_2024_2025": 38 / 47,
        "ecart_vise_20_etes_points": float((ara.F2.sum() - ara.F3.sum()) / ara.F.sum()),
        "bruit_variation_fiable_max": zones["variation_abs_max_fiable"],
        "bruit_ecart_type_C2": float(bruits.loc["C2 région", "ecart_type"]),
        "J_rhone_moyenne_seuil2": float(rh.J2.loc[:2025].mean()), "J_rhone_moyenne_seuil3": float(rh.J3.loc[:2025].mean()),
        "J_rhone_mediane_seuil2": float(rh.J2.loc[:2025].median()),
        "J_rhone_ecart_vise": float(rh.J2.loc[:2025].mean() - rh.J3.loc[:2025].mean()),
        "J_rhone_bruit_variation_max": float(bruits.loc["J2 Rhône", "var_abs_max"]),
        "J_rhone_2026": j26,
    }
    pd.Series(objectif).to_csv(SORTIE / "s3_objectif_mesure.csv", header=["valeur"])

    # J2 région : plus forte variation, bandeau
    dec = decomposition_mensuelle(d)
    dec.to_csv(SORTIE / "s3_decomposition_mensuelle.csv")
    sem = profil_semaine(d)
    sem.to_csv(SORTIE / "s3_profil_semaine.csv")
    mois = d["fct_feux"].copy()
    mois["date_alerte"] = pd.to_datetime(mois.date_alerte)
    mois = mois[mois.code_departement.isin(regions) & mois.annee.isin(ANNEES) & (mois.surface_ha >= SEUIL_FEU_HA)]
    mois.groupby(mois.date_alerte.dt.month).size().rename("feux_ge_1ha").to_csv(SORTIE / "s3_profil_mensuel.csv")

    # comparabilité et placebo
    comp = comparabilite(t.loc[t.index.get_level_values(0) <= 2025], d["dim_departements"], taux_declaration(d))
    comp.to_csv(SORTIE / "s3_comparabilite.csv")
    groupe = list(comp.index[comp.comparable])
    pl = placebo(t.loc[t.index.get_level_values(0) <= 2025], groupe) if groupe else pd.DataFrame()
    refY = rh.F2.loc[:2025].sum() / rh.J2.loc[:2025].sum()
    emd = effet_minimal_detectable(pl, refY) if len(pl) else {}
    pl.to_csv(SORTIE / "s3_placebo.csv")
    # même exercice pour tout le groupe poolé contre un groupe de contrôle : puissance si le traitement était régional
    pd.Series(emd).to_csv(SORTIE / "s3_emd.csv", header=["valeur"])

    # figures
    fig_tendance(ara, blocs)
    fig_decomposition(dec)
    bc = bruits.loc["C2 région"].copy()
    bc["var_abs_max"] = zones["variation_abs_max_fiable"]
    fig_bruit(rh, ara, bruits.loc["J2 Rhône"], bc)
    if len(pl):
        fig_placebo(pl, refY)

    # aide à la décision : rendement par niveau, enveloppe de jours
    jj, ff = jours_et_feux(d)
    rpn = rendement_par_niveau(jj, ff); rpn.to_csv(SORTIE / "s3_rendement_par_niveau.csv", index=False)
    env = enveloppe(jj, ff); env.to_csv(SORTIE / "s3_enveloppe.csv", index=False)
    rep = repere_jours_rhone(jj)
    pr = previsions(d)
    pr["prevision_2027"].to_csv(SORTIE / "s3_prevision_2027.csv", index=False)
    pr["backtest_annuel"].to_csv(SORTIE / "s3_backtest_annuel.csv", index=False)
    pr["backtest_saison"].to_csv(SORTIE / "s3_backtest_saison.csv", index=False)
    pr["modele"]["courbe"].to_csv(SORTIE / "s3_modele_courbe.csv", index=False)
    pr["modele"]["coefficients"].to_csv(SORTIE / "s3_modele_coefficients.csv", index=False)
    pd.Series(pr["modele"]["resume"]).to_csv(SORTIE / "s3_modele_resume.csv", header=["valeur"])
    fig_prevision(pr["prevision_2027"], pr["serie_rhone"])
    pl = plaintes(jj, ff); pl.to_csv(SORTIE / "s3_plaintes.csv", index=False)
    dep = departements(jj, ff, d, taux_declaration(d)); dep.to_csv(SORTIE / "s3_departements.csv")
    nat = national(d); nat.to_csv(SORTIE / "s3_national.csv")
    fig_enveloppe(env, rep)

    resume = {"retenus": retenus, "groupe_comparaison": groupe, "j2_rhone_2026": j26,
              "j2_rhone_historique": [int(hist.min()), int(hist.max())],
              "reperes_jours_rhone": rep}
    (SORTIE / "s3_resume.json").write_text(json.dumps(resume, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resume, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    principal()
