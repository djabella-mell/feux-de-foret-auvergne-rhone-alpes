"""Briques communes du tableau de bord : données, style, filtres, calcul des KPIs, graphiques."""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

MARTS = Path(os.environ.get("FEUX_MARTS", Path(__file__).resolve().parents[1] / "data" / "marts"))

# --- palette (validée sur le fond sombre #0a0a0b : contraste, daltonisme) -------------
FOND = "#0a0a0b"
CARTE = "#141416"
TEXTE = "#f0efec"
TEXTE_2 = "#c3c2b7"
MUET = "#898781"
GRILLE = "#26262a"
ACCENT = "#22d3ee"          # interface uniquement (surtitres, filets), jamais une série
SERIE_1 = "#3987e5"         # bleu
SERIE_2 = "#d95926"         # orange
GRIS = "#55555b"            # mise en retrait
# échelle officielle de la Météo des forêts (sémantique, toujours avec sa légende)
NIVEAUX = {1: ("Faible", "#3f9b45"), 2: ("Modéré", "#f2c919"), 3: ("Élevé", "#ef7d18"), 4: ("Très élevé", "#d62b2b")}



# --- format français ----------------------------------------------------------------------
def fr(v, dec: int = 0, suffixe: str = "") -> str:
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "—"
    s = f"{v:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s + suffixe


def pct(v, dec: int = 0) -> str:
    return fr(100 * v, dec, " %")


# --- données ------------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def donnees() -> dict[str, pd.DataFrame]:
    if not MARTS.exists():
        st.error(f"Données introuvables : {MARTS}. Lancez d'abord `python pipeline/construire_entrepot.py`.")
        st.stop()
    return {p.stem: pd.read_parquet(p) for p in MARTS.glob("*.parquet")}


# --- style --------------------------------------------------------------------------------
CSS = f"""
<style>
.block-container {{ padding-top: 3.6rem; max-width: 1180px; }}
.surtitre {{ color: {ACCENT}; font-weight: 700; letter-spacing: .14em; font-size: .82rem; text-transform: uppercase; margin-bottom: .6rem; }}
.titre {{ font-size: 2.65rem; line-height: 1.12; font-weight: 800; color: {TEXTE}; margin: 0 0 1.2rem 0; }}
.chapo {{ background: {CARTE}; border-left: 3px solid {ACCENT}; border-radius: 8px; padding: 1.05rem 1.3rem;
          color: {TEXTE_2}; font-size: 1.06rem; line-height: 1.6; margin-bottom: 1.6rem; }}
.chapo b {{ color: {TEXTE}; }}
.kpi {{ padding: .2rem 0 .6rem 0; }}
.kpi .lib {{ color: {TEXTE_2}; font-size: .92rem; }}
.kpi .val {{ color: {TEXTE}; font-size: 2.5rem; font-weight: 700; line-height: 1.15; }}
.kpi .sous {{ color: {MUET}; font-size: .88rem; }}
.pourquoi {{ background: {CARTE}; border-radius: 8px; padding: 1rem 1.2rem; color: {TEXTE_2}; font-size: .97rem;
             line-height: 1.55; margin: .6rem 0 1.6rem 0; }}
.pourquoi b, .alerte b {{ color: {TEXTE}; }}
.pourquoi .t, .alerte .t {{ color: {TEXTE}; font-weight: 700; margin-bottom: .3rem; }}
.pourquoi ul, .lecture ul {{ margin: .2rem 0 0 0; padding-left: 1.2rem; }}
.lecture {{ border: 1px solid {GRILLE}; border-radius: 8px; padding: .9rem 1.1rem; color: {TEXTE_2}; font-size: .95rem;
            line-height: 1.55; margin: .2rem 0 1.4rem 0; }}
.lecture .t {{ color: {TEXTE}; font-weight: 700; margin-bottom: .3rem; }}
.carte {{ background: {CARTE}; border-radius: 8px; padding: 1rem 1.1rem; min-height: 9.5rem; border-top: 2px solid {GRILLE}; }}
.carte .n {{ color: {ACCENT}; font-weight: 700; font-size: .95rem; margin-bottom: .35rem; }}
.carte .q {{ color: {TEXTE_2}; font-size: .92rem; line-height: 1.45; }}
.alerte {{ border-left: 3px solid {NIVEAUX[3][1]}; background: {CARTE}; border-radius: 8px; padding: .9rem 1.1rem;
           color: {TEXTE_2}; font-size: .95rem; line-height: 1.55; margin: .4rem 0 1.2rem 0; }}
.titre-graph {{ color: {TEXTE}; font-weight: 700; font-size: 1.02rem; line-height: 1.35; margin: .4rem 0 -.2rem 0; }}
.question {{ color: {TEXTE_2}; font-size: .93rem; font-style: italic; border-left: 2px solid {GRILLE};
             padding: .1rem 0 .1rem .8rem; margin: -.4rem 0 1rem 0; }}
.question b {{ color: {TEXTE}; font-style: normal; font-weight: 600; }}
.section {{ color: {TEXTE}; font-size: 1.35rem; font-weight: 800; margin: 2.2rem 0 .2rem 0; }}
.section-sous {{ color: {MUET}; font-size: .95rem; margin-bottom: .9rem; }}
.cmd {{ background: {CARTE}; border-radius: 10px; padding: 1rem 1.1rem; height: 100%; border: 1px solid {GRILLE}; }}
.cmd .badge {{ display: inline-block; color: {FOND}; background: {ACCENT}; font-weight: 800; border-radius: 6px;
              font-size: .78rem; padding: .1rem .5rem; margin-bottom: .55rem; letter-spacing: .04em; }}
.cmd .badge.info {{ background: {TEXTE_2}; }}
.cmd .q {{ color: {TEXTE}; font-size: 1.02rem; font-weight: 600; line-height: 1.4; margin-bottom: .5rem; }}
.cmd .r {{ color: {MUET}; font-size: .88rem; line-height: 1.45; }}
.flux {{ display: flex; gap: .5rem; align-items: stretch; margin: .3rem 0 1rem 0; flex-wrap: wrap; }}
.flux .e {{ flex: 1 1 0; min-width: 150px; background: {CARTE}; border-radius: 10px; padding: .85rem 1rem; border-top: 3px solid {ACCENT}; }}
.flux .e .h {{ color: {ACCENT}; font-size: .76rem; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; }}
.flux .e .t {{ color: {TEXTE}; font-weight: 700; margin: .25rem 0 .3rem 0; }}
.flux .e .d {{ color: {TEXTE_2}; font-size: .86rem; line-height: 1.45; }}
.flux .fl {{ color: {MUET}; align-self: center; font-size: 1.4rem; }}
table.ind {{ width: 100%; border-collapse: collapse; font-size: .92rem; margin: .2rem 0 .6rem 0; }}
table.ind th {{ text-align: left; color: {MUET}; font-weight: 600; font-size: .8rem; text-transform: uppercase; letter-spacing: .06em;
               border-bottom: 1px solid {GRILLE}; padding: .5rem .6rem; }}
table.ind td {{ color: {TEXTE_2}; border-bottom: 1px solid {GRILLE}; padding: .65rem .6rem; vertical-align: top; line-height: 1.45; }}
table.ind td b {{ color: {TEXTE}; }}
table.ind td.v {{ color: {TEXTE}; font-weight: 700; white-space: nowrap; }}
h3 {{ font-size: 1.22rem !important; margin-top: 1.4rem !important; }}
</style>
"""


def page(titre_onglet: str) -> None:
    st.set_page_config(page_title=titre_onglet, page_icon="🔥", layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)


def entete(surtitre: str, titre: str, chapo: str, question: str | None = None) -> None:
    q = f'<div class="question"><b>Votre question</b> · « {question} »</div>' if question else ""
    st.markdown(f'<div class="surtitre">{surtitre}</div>{q}<div class="titre">{titre}</div>'
                f'<div class="chapo">{chapo}</div>', unsafe_allow_html=True)


def section(titre: str, sous: str = "") -> None:
    st.markdown(f'<div class="section">{titre}</div>' + (f'<div class="section-sous">{sous}</div>' if sous else ""),
                unsafe_allow_html=True)


def kpis(items: list[tuple[str, str, str]]) -> None:
    for col, (lib, val, sous) in zip(st.columns(len(items)), items):
        col.markdown(f'<div class="kpi"><div class="lib">{lib}</div><div class="val">{val}</div>'
                     f'<div class="sous">{sous}</div></div>', unsafe_allow_html=True)


def encadre(classe: str, html: str, titre: str | None = None) -> None:
    t = f'<div class="t">{titre}</div>' if titre else ""
    st.markdown(f'<div class="{classe}">{t}{html}</div>', unsafe_allow_html=True)


def mise_en_forme(fig: go.Figure, titre: str, hauteur: int = 420, **axes) -> go.Figure:
    """Le titre est rendu en HTML au-dessus du graphique (il passe à la ligne tout seul) ; Plotly n'en affiche pas."""
    legende = axes.get("showlegend", True) and sum(t.showlegend is not False for t in fig.data) >= 2
    fig.update_layout(
        meta=dict(titre=titre),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=hauteur,
        font=dict(color=TEXTE_2, size=13), margin=dict(l=10, r=20, t=36 if legende else 12, b=10),
        legend=dict(orientation="h", y=1.0, yanchor="bottom", x=0, font=dict(color=TEXTE_2)),
        hoverlabel=dict(bgcolor=CARTE, font_color=TEXTE, bordercolor=GRILLE), separators=", ")
    fig.update_xaxes(gridcolor=GRILLE, linecolor=GRILLE, zeroline=False, tickfont=dict(color=MUET))
    fig.update_yaxes(gridcolor=GRILLE, linecolor=GRILLE, zeroline=False, tickfont=dict(color=MUET))
    if axes:
        fig.update_layout(**axes)
    return fig


def graphique(fig: go.Figure) -> None:
    titre = (fig.layout.meta or {}).get("titre") if isinstance(fig.layout.meta, dict) else None
    if titre:
        st.markdown(f'<div class="titre-graph">{titre}</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, width="stretch", config={"displaylogo": False, "locale": "fr"})


# --- aide à la décision : enveloppe de jours (même logique que kpi/calcul_seance3.py, § 4) ------------
DEBUT_SAISON, FIN_SAISON = 604, 1001      # 4 juin au 1er octobre (journal des décisions, D-10)


@st.cache_data(show_spinner=False)
def aide_decision() -> dict:
    """Niveau reconstitué de chaque jour de saison 2006-2026 (IFM SAFRAN comparé au seuil calé sur les bulletins)
    et feux ≥ 1 ha de saison 2006-2025, par département de la région. Rien n'est supposé sur le coût."""
    d = donnees()
    seuils = d["ref_ifm_seuils"].set_index("code_departement")
    j = d["fct_ifm_jour"]
    j = j[j.point.str.startswith("dep_")][["code_departement", "date", "ifm"]].copy()
    j["date"] = pd.to_datetime(j["date"])
    j["annee"] = j.date.dt.year
    md = j.date.dt.month * 100 + j.date.dt.day
    j = j[(md >= DEBUT_SAISON) & (md <= FIN_SAISON) & j.annee.between(2006, 2026)]
    j["n3"] = j.ifm >= j.code_departement.map(seuils.seuil_ifm_niveau3.fillna(np.inf))
    j["n2"] = (j.ifm >= j.code_departement.map(seuils.seuil_ifm_niveau2)) & ~j.n3   # niveau 2 seul
    j = j.sort_values(["code_departement", "date"])
    j["rang2"] = j.n2.groupby([j.code_departement, j.annee]).cumsum()
    f = d["fct_feux"].copy()
    f["date"] = pd.to_datetime(f.date_alerte)
    mdf = f.date.dt.month * 100 + f.date.dt.day
    f = f[f.code_departement.isin(seuils.index) & f.annee.between(2006, 2025) & (mdf >= DEBUT_SAISON)
          & (mdf <= FIN_SAISON) & (f.surface_ha >= 1)]
    j = j.merge(f.groupby(["code_departement", "date"]).size().rename("nf").reset_index(),
                on=["code_departement", "date"], how="left").fillna({"nf": 0})
    return {"jours": j, "feux_rhone_par_an": f[f.code_departement == "69"].groupby("annee").size()}


def option(jours: pd.DataFrame, enveloppe: float, deps: list[str] | None = None) -> dict:
    """Règle « niveau 3 toujours, niveau 2 dans l'ordre d'arrivée jusqu'à `enveloppe` jours par saison ».
    enveloppe = 0 : seuil 3 seul ; enveloppe = inf : seuil 2 sans plafond."""
    x = jours if deps is None else jours[jours.code_departement.isin(deps)]
    mob = x.n3 | (x.n2 & (x.rang2 <= enveloppe))
    hist = x.annee <= 2025
    feux = x.nf[hist].sum()
    par_an = mob.groupby([x.code_departement, x.annee]).sum()
    return {"couverture": x.nf[mob & hist].sum() / feux if feux else np.nan, "feux_couverts": int(x.nf[mob & hist].sum()),
            "feux": int(feux), "par_an": par_an}


# --- prévisions (module kpi/prevision.py, partagé avec le calcul de la séance 3) --------------------------
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kpi"))
import prevision as pv  # noqa: E402

RESULTATS = Path(__file__).resolve().parents[1] / "kpi" / "resultats"
NOMS_DEP = {"01": "Ain", "03": "Allier", "07": "Ardèche", "15": "Cantal", "26": "Drôme", "38": "Isère", "42": "Loire",
            "43": "Haute-Loire", "63": "Puy-de-Dôme", "69": "Rhône", "73": "Savoie", "74": "Haute-Savoie"}


@st.cache_data(show_spinner=False)
def jours_prevision() -> pd.DataFrame:
    d = donnees()
    return pv.jours_saison(d["fct_ifm_jour"], d["ref_ifm_seuils"])


@st.cache_data(show_spinner="Calcul de 20 000 saisons possibles…")
def loi_2027(dep: str, col: str, debut: int, tendance: bool) -> np.ndarray:
    return pv.loi_saison(pv.comptes(jours_prevision(), dep, col), 2027, debut, tendance)


@st.cache_data(show_spinner=False)
def resultat(nom: str) -> pd.DataFrame:
    return pd.read_csv(RESULTATS / f"{nom}.csv", dtype={"code_departement": str})


def etape(numero: int, total: int, suivante: tuple[str, str] | None) -> None:
    """Pied de page du mode présentation : où l'on en est, et le bouton vers l'étape suivante."""
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns([2, 1])
    c1.progress(numero / total, text=f"Page {numero} sur {total}")
    if suivante:
        c2.page_link(suivante[0], label=f"Page suivante : {suivante[1]}", icon=":material/arrow_forward:")


# Le parcours : l'objectif et le contexte, les trois indicateurs, les recommandations.
Q_NIVEAU = ("À partir de quel niveau de la Météo des forêts devons-nous déclencher le dispositif renforcé ? "
            "Le seuil actuel ne nous convient pas.")
Q_OU = "Où faut-il concentrer nos moyens, humains comme financiers, pour lutter au mieux contre les départs de feu ?"

PARCOURS = [("vues/accueil.py", "Objectif et contexte", "Le cadrage"),
            ("vues/indicateurs.py", "Ce que montrent les données", "Trois indicateurs"),
            ("vues/recommandations.py", "Nos recommandations", "La décision")]


def pied(fichier: str) -> None:
    i = [p for p, _, _ in PARCOURS].index(fichier)
    suivante = PARCOURS[i + 1][:2] if i + 1 < len(PARCOURS) else None
    etape(i + 1, len(PARCOURS), suivante)


@st.cache_data(show_spinner=False)
def communes_geo(bois: float = 0.4, km: float = 4.0):
    """Communes du Rhône : contours, taux de boisement, distance à la caserne la plus proche, repérage."""
    import json
    from shapely.geometry import shape
    d = donnees()
    c = d["dim_communes_rhone"].copy()
    k = d["dim_casernes"]
    k = k[k.cis != "Hors CIS"].reset_index(drop=True)
    geoms = [shape(json.loads(g)) for g in c.geojson]
    pts = [g.representative_point() for g in geoms]
    c["lon"], c["lat"] = [p.x for p in pts], [p.y for p in pts]
    la1, lo1 = np.radians(c.lat.values)[:, None], np.radians(c.lon.values)[:, None]
    la2, lo2 = np.radians(k.lat.values)[None], np.radians(k.lon.values)[None]
    h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    dist = 2 * 6371 * np.arcsin(np.sqrt(h))
    c["distance_cis_km"] = dist.min(axis=1)
    c["cis_proche"] = k.nom_site.values[dist.argmin(axis=1)]
    c["reperee"] = (c.taux_boisement >= bois) & (c.distance_cis_km >= km)
    anneaux = {code: [list(p.exterior.coords) for p in ([g] if g.geom_type == "Polygon" else list(g.geoms))]
               for code, g in zip(c.code_commune, geoms)}
    return c.drop(columns="geojson"), k, anneaux
