"""Prévisions pour la décision « Saison feux 2027 ».

Deux questions réelles, deux méthodes simples et vérifiables (numpy et pandas seulement, pour que le tableau de bord
recalcule tout en direct) :

1. Avant la saison : combien de jours de renfort faudra-t-il payer en 2027, et quel est le risque de dépasser
   l'enveloppe ? -> loi binomiale négative du nombre de jours de niveau ≥ 2 par saison, avec ou sans tendance
   log-linéaire, ajustée sur les saisons reconstituées (1959-2026) ; incertitude des paramètres par rééchantillonnage
   des saisons.
2. Pendant la saison : avec k jours déjà engagés à la date d, combien au total, et quand l'enveloppe sera-t-elle
   épuisée ? -> méthode des analogues : chaque saison passée prolonge la saison en cours à partir de la date d,
   pondérée par la ressemblance de son cumul à cette date.

Les deux méthodes sont validées a posteriori (« comme si on avait prédit à l'époque ») par backtest().
"""
from __future__ import annotations

import numpy as np
import pandas as pd

DEBUT, FIN = (6, 4), (10, 1)          # saison du 4 juin au 1er octobre (journal des décisions, D-10)
PREMIERE_SAISON = 1959                # 1958 ne commence qu'au 1er août


# ----------------------------------------------------------------------------------------------------------------
# Données : un jour de saison par ligne, avec son niveau reconstitué
# ----------------------------------------------------------------------------------------------------------------
def jours_saison(ifm_jour: pd.DataFrame, seuils: pd.DataFrame) -> pd.DataFrame:
    """Jours de saison 1959-2026 par département : niveau ≥ 2, niveau 3, niveau 2 seul, rang dans la saison."""
    s = seuils.set_index("code_departement")
    j = ifm_jour[ifm_jour.point.str.startswith("dep_")][["code_departement", "date", "ifm"]].copy()
    j["date"] = pd.to_datetime(j["date"])
    j["annee"] = j.date.dt.year
    md = j.date.dt.month * 100 + j.date.dt.day
    j = j[(md >= DEBUT[0] * 100 + DEBUT[1]) & (md <= FIN[0] * 100 + FIN[1]) & (j.annee >= PREMIERE_SAISON)].copy()
    j["n3"] = j.ifm >= j.code_departement.map(s.seuil_ifm_niveau3.fillna(np.inf))
    j["n2p"] = j.ifm >= j.code_departement.map(s.seuil_ifm_niveau2)          # niveau 2 ou plus
    j["n2s"] = j.n2p & ~j.n3                                                  # niveau 2 seul
    j["jour"] = (j.date - pd.to_datetime(j.annee.astype(str) + f"-{DEBUT[0]:02d}-{DEBUT[1]:02d}")).dt.days
    return j.sort_values(["code_departement", "date"]).reset_index(drop=True)


def comptes(jours: pd.DataFrame, dep: str, col: str = "n2p") -> pd.Series:
    """Nombre de jours `col` par saison pour un département."""
    return jours[jours.code_departement == dep].groupby("annee")[col].sum().astype(int)


# ----------------------------------------------------------------------------------------------------------------
# 1. Avant la saison : loi des jours de renfort en 2027
# ----------------------------------------------------------------------------------------------------------------
def _ajuste(annees: np.ndarray, y: np.ndarray, tendance: bool) -> tuple[float, float, float]:
    """Régression de Poisson (IRLS) puis dispersion par les moments -> (a, b, theta) ; mu = exp(a + b (an - 2000))."""
    x = annees - 2000.0
    if not tendance or len(y) < 8:
        mu = max(y.mean(), 0.05)
        a, b = np.log(mu), 0.0
    else:
        X = np.column_stack([np.ones_like(x), x])
        beta = np.array([np.log(max(y.mean(), 0.05)), 0.0])
        for _ in range(50):
            eta = X @ beta
            mu = np.exp(eta)
            z = eta + (y - mu) / mu
            W = mu
            nb = np.linalg.solve(X.T @ (W[:, None] * X), X.T @ (W * z))
            if np.max(np.abs(nb - beta)) < 1e-8:
                beta = nb
                break
            beta = nb
        a, b = beta
    mu = np.exp(a + b * x)
    exces = ((y - mu) ** 2 - mu).sum()
    theta = (mu ** 2).sum() / exces if exces > 0 else 1e6       # var = mu + mu² / theta
    return float(a), float(b), float(min(max(theta, 0.05), 1e6))


def _tirages_nb(mu: np.ndarray, theta: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Tirages d'une binomiale négative paramétrée par sa moyenne mu et sa dispersion theta (mélange gamma-Poisson)."""
    lam = rng.gamma(shape=theta, scale=mu / theta)
    return rng.poisson(lam)


def loi_saison(y: pd.Series, annee_cible: int = 2027, debut: int = PREMIERE_SAISON, tendance: bool = True,
               n_tirages: int = 20000, n_boot: int = 400, graine: int = 1) -> np.ndarray:
    """Tirages du nombre de jours de la saison `annee_cible`, à partir des saisons [debut, annee_cible - 1].
    L'incertitude sur les paramètres est prise en compte en réajustant le modèle sur des saisons rééchantillonnées."""
    h = y.loc[debut:annee_cible - 1]
    an, val = h.index.values.astype(float), h.values.astype(float)
    rng = np.random.default_rng(graine)
    mus, thetas = [], []
    for _ in range(n_boot):
        i = rng.integers(0, len(val), len(val))
        a, b, th = _ajuste(an[i], val[i], tendance)
        mus.append(np.exp(a + b * (annee_cible - 2000)))
        thetas.append(th)
    mus, thetas = np.array(mus), np.array(thetas)
    k = rng.integers(0, n_boot, n_tirages)
    tirages = _tirages_nb(mus[k], thetas[k], rng)
    return np.minimum(tirages, 120)          # une saison compte 120 jours


def resume_loi(t: np.ndarray, enveloppes=(20, 38, 60, 85)) -> dict:
    out = {"moyenne": float(t.mean()), "mediane": float(np.median(t)), "q10": float(np.quantile(t, .1)),
           "q90": float(np.quantile(t, .9)), "q95": float(np.quantile(t, .95))}
    for n in enveloppes:
        out[f"p_sup_{n}"] = float((t > n).mean())
    return out


def backtest_annuel(y: pd.Series, debut: int = PREMIERE_SAISON, tendance: bool = True, de: int = 1991, a: int = 2026,
                    seuil: int = 38) -> pd.DataFrame:
    """Chaque saison de `de` à `a` est prévue avec les seules saisons antérieures : l'intervalle à 80 % contient-il la
    valeur observée ? La probabilité annoncée de dépasser `seuil` est-elle juste (score de Brier, comparé à la simple
    fréquence passée) ?"""
    lignes = []
    for an in range(de, a + 1):
        t = loi_saison(y, an, debut, tendance, n_tirages=6000, n_boot=150, graine=an)
        hist = y.loc[debut:an - 1]
        obs = int(y.loc[an])
        p = float((t > seuil).mean())
        p_clim = float((hist > seuil).mean())
        lignes.append({"annee": an, "observe": obs, "q10": float(np.quantile(t, .1)), "mediane": float(np.median(t)),
                       "q90": float(np.quantile(t, .9)), "dans_intervalle_80": bool(np.quantile(t, .1) <= obs <= np.quantile(t, .9)),
                       "p_sup_seuil": p, "p_sup_seuil_frequence_passee": p_clim, "depasse": obs > seuil})
    return pd.DataFrame(lignes)


# ----------------------------------------------------------------------------------------------------------------
# 2. Pendant la saison : prolonger la saison en cours avec les saisons passées
# ----------------------------------------------------------------------------------------------------------------
def cumuls(jours: pd.DataFrame, dep: str) -> pd.DataFrame:
    """Matrice saison × jour de saison (0 = 4 juin) des cumuls de jours de niveau ≥ 2 et de niveau 2 seul."""
    x = jours[jours.code_departement == dep]
    c2p = x.pivot(index="annee", columns="jour", values="n2p").fillna(False).astype(int).cumsum(axis=1)
    c2s = x.pivot(index="annee", columns="jour", values="n2s").fillna(False).astype(int).cumsum(axis=1)
    return c2p, c2s


def projection(c2p: pd.DataFrame, c2s: pd.DataFrame, jour: int, k_tot: int, k_n2: int, enveloppe: int,
               seuil_alerte: int = 38, annees=None, exclure=None) -> dict:
    """Prolonge la saison en cours (k_tot jours de niveau ≥ 2, dont k_n2 de niveau 2 seul, au jour `jour`) avec chaque
    saison passée, pondérée par la ressemblance de son cumul au même jour (noyau gaussien)."""
    A = c2p.index if annees is None else [a for a in c2p.index if a in set(annees)]
    if exclure is not None:
        A = [a for a in A if a != exclure]
    A = list(A)
    fin = c2p.columns.max()
    au_jour = c2p.loc[A, jour].values
    total = c2p.loc[A, fin].values
    reste = total - au_jour
    h = max(2.0, 0.3 * k_tot)
    w = np.exp(-0.5 * ((au_jour - k_tot) / h) ** 2) + 1e-6
    w = w / w.sum()
    proj_total = k_tot + reste

    def premier_jour(c: pd.DataFrame, k: int, cible: int) -> np.ndarray:
        """Jour où la saison en cours atteindrait `cible`, si elle évoluait comme chaque saison passée après `jour`."""
        if k >= cible:
            return np.full(len(A), jour, dtype=float)
        apres = c.loc[A, jour:].sub(c.loc[A, jour], axis=0) + k
        atteint = apres.ge(cible)
        r = np.where(atteint.any(axis=1), atteint.idxmax(axis=1).astype(float), np.nan)
        return r

    j_alerte = premier_jour(c2p, k_tot, seuil_alerte + 1)
    j_env = premier_jour(c2s, k_n2, enveloppe + 1)

    def qp(v, q):
        o = np.argsort(v)
        cw = np.cumsum(w[o])
        return float(v[o][np.searchsorted(cw, q)])

    def prob(m):
        return float(w[m].sum())

    def jour_median(jj):
        ok = ~np.isnan(jj)
        if prob(ok) < 0.5:
            return None
        v = np.where(ok, jj, 1e9)
        return qp(v, 0.5)

    poids = pd.Series(w, index=A).sort_values(ascending=False)
    return {"total_q10": qp(proj_total, .1), "total_mediane": qp(proj_total, .5), "total_q90": qp(proj_total, .9),
            "p_alerte": prob(~np.isnan(j_alerte)), "p_epuisement": prob(~np.isnan(j_env)),
            "jour_alerte_median": jour_median(j_alerte), "jour_epuisement_median": jour_median(j_env),
            "analogues": poids.head(5), "totaux": pd.Series(proj_total, index=A), "poids": pd.Series(w, index=A)}


def backtest_saison(c2p: pd.DataFrame, c2s: pd.DataFrame, jours_test=(27, 41, 58), de: int = 1991, a: int = 2026) -> pd.DataFrame:
    """Pour chaque saison passée et chaque date de test (1er juillet, 15 juillet, 1er août), prévision faite avec les
    autres saisons : le total final tombe-t-il dans l'intervalle à 80 % ? Erreur de la médiane, comparée à la simple
    règle « cumul actuel + reste médian des saisons passées »."""
    fin = c2p.columns.max()
    lignes = []
    for an in range(de, a + 1):
        for jt in jours_test:
            k = int(c2p.loc[an, jt])
            p = projection(c2p, c2s, jt, k, int(c2s.loc[an, jt]), 38, exclure=an)
            obs = int(c2p.loc[an, fin])
            autres = [x for x in c2p.index if x != an]
            naif = k + float(np.median(c2p.loc[autres, fin] - c2p.loc[autres, jt]))
            lignes.append({"annee": an, "jour": jt, "cumul": k, "observe": obs, "q10": p["total_q10"], "mediane": p["total_mediane"],
                           "q90": p["total_q90"], "dans_intervalle_80": p["total_q10"] <= obs <= p["total_q90"],
                           "erreur_abs": abs(p["total_mediane"] - obs), "erreur_abs_naif": abs(naif - obs)})
    return pd.DataFrame(lignes)


def date_du_jour(jour: int, annee: int = 2027) -> pd.Timestamp:
    return pd.Timestamp(annee, DEBUT[0], DEBUT[1]) + pd.Timedelta(days=int(jour))
