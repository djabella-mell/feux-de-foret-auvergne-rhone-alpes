"""0 · La décision : traduire le choix du seuil en jours de renfort, en feux couverts et, si le SDMIS donne le coût
d'une journée, en euros. Aucune valeur de coût n'est supposée."""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from commun import (GRIS, MUET, NIVEAUX, SERIE_1, SERIE_2, TEXTE, TEXTE_2, aide_decision, encadre, entete, fr,
                    graphique, kpis, mise_en_forme, option, page, pct)

page("0 · La décision")
a = aide_decision()
j = a["jours"]
rh = ["69"]

# --- paramètres du décideur ------------------------------------------------------------------
sb = st.sidebar
sb.markdown("### Paramètres de la décision")
N = sb.slider("Enveloppe : jours de niveau 2 autorisés par saison (en plus des jours de niveau 3)", 0, 90, 38, 1)
cout = sb.number_input("Coût d'une journée de renfort (€)", min_value=0, value=0, step=500,
                       help="À fournir par le SDMIS (demande M-5). Laissé à 0, tout reste exprimé en jours.")
sb.markdown("### Saison en cours")
deja2 = sb.number_input("Jours de renfort déjà engagés au niveau 2", min_value=0, value=0, step=1,
                        help="À mettre à jour chaque matin pendant la saison.")
deja3 = sb.number_input("Jours de renfort déjà engagés au niveau 3", min_value=0, value=0, step=1)


def jours_rhone(env: float) -> pd.Series:
    return option(j, env, rh)["par_an"].droplevel(0)


opts = {"Seuil 3 seul": 0, "Seuil 2 sans plafond": np.inf, f"Seuil 2, enveloppe de {N} jours": N}
lignes = []
for nom, env in opts.items():
    reg, rho, ja = option(j, env), option(j, env, rh), jours_rhone(env)
    h = ja.loc[2006:2025]
    lignes.append({"Option": nom, "reg": reg["couverture"], "rh": rho["couverture"], "rh_n": rho["feux_couverts"],
                   "med": h.median(), "p90": h.quantile(.9), "max": h.max(), "j26": ja.get(2026, np.nan)})
t = pd.DataFrame(lignes).set_index("Option")
choisi = t.iloc[2]
base = t.iloc[0]
plein = t.iloc[1]

entete(
    "0 · La décision proposée",
    "Renforcer dès le niveau 2,<br>dans une enveloppe de jours fixée avant la saison.",
    f"Sur vingt saisons (2006-2025, région), renforcer seulement au niveau 3 aurait couvert "
    f"<b>{pct(base.reg)} des feux de plus d'1 ha</b> ; renforcer aussi au niveau 2 en couvre <b>{pct(plein.reg)}</b>. "
    f"Dans le Rhône, le seuil 3 n'aurait couvert que <b>{fr(base.rh_n)} feu sur {fr(option(j, 0, rh)['feux'])}</b>. "
    f"Le prix de ce gain se compte en jours : un été médian demande {fr(plein.med)} jours de renfort au seuil 2, "
    f"un été chaud {fr(plein.p90)}, et 2026 en aurait demandé {fr(plein.j26)}. L'enveloppe dit au directeur, "
    "avant la saison, combien de ces jours il accepte de payer ; les réglages à gauche montrent ce qu'elle achète.")

# --- ce que donne l'enveloppe choisie ----------------------------------------------------------
eur = (lambda x: f"{fr(x * cout / 1000, 0)} k€") if cout else None
kpis([
    ("Feux ≥ 1 ha couverts, région", pct(choisi.reg), f"contre {pct(base.reg)} au seuil 3 seul · 632 feux, 2006-2025"),
    ("Feux ≥ 1 ha couverts, Rhône", f"{fr(choisi.rh_n)} / 40", f"dont 35 en 2015 : à lire avec prudence"),
    ("Jours de renfort, Rhône", f"{fr(choisi.med)} à {fr(choisi.p90)}",
     "été médian à été chaud (9 étés sur 10)" + (f" · {eur(choisi.med)} à {eur(choisi.p90)}" if cout else "")),
    ("Jours en 2026 avec cette enveloppe", fr(choisi.j26),
     f"au lieu de {fr(plein.j26)} sans plafond" + (f" · {eur(choisi.j26)}" if cout else "")),
])
if not cout:
    st.caption("Coût en euros non affiché : le coût d'une journée de renfort n'a pas été communiqué (demande M-5). "
               "Le saisir à gauche multiplie simplement les jours par ce montant.")

# --- tableau des options -------------------------------------------------------------------------
st.markdown("### Les options, côte à côte")
tab = pd.DataFrame({
    "Feux couverts (région)": [pct(v) for v in t.reg],
    "Feux couverts (Rhône)": [f"{fr(v)} / 40" for v in t.rh_n],
    "Jours · été médian": [fr(v) for v in t.med],
    "Jours · été chaud": [fr(v) for v in t.p90],
    "Jours · pire été": [fr(v) for v in t["max"]],
    "Jours · 2026": [fr(v) for v in t.j26],
}, index=t.index)
if cout:
    tab["Budget · été chaud"] = [f"{fr(v * cout / 1000)} k€" for v in t.p90]
    tab["Budget · 2026"] = [f"{fr(v * cout / 1000)} k€" for v in t.j26]
st.dataframe(tab, use_container_width=True)
st.caption("Jours : Rhône, été chaud = 9 étés sur 10, pire été = maximum 2006-2025. Saisons du 4 juin au 1er octobre. Jours 2006-2025 et 2026 : niveau reconstitué depuis l'indice "
           "forêt météo SAFRAN ; le bulletin réel de 2026 a compté 83 jours de niveau ≥ 2. Le niveau 4 n'a jamais "
           "été atteint dans le Rhône : l'option « seuil 4 » revient à ne jamais renforcer.")

# --- la courbe enveloppe -> couverture -----------------------------------------------------------
c1, c2 = st.columns([3, 2])
with c1:
    xs = list(range(0, 91))
    reg = [option(j, n)["couverture"] for n in xs]
    rho = [option(j, n, rh)["couverture"] for n in xs]
    fig = go.Figure()
    fig.add_scatter(x=xs, y=[100 * v for v in reg], name="Auvergne-Rhône-Alpes (632 feux)", line=dict(color=SERIE_1, width=2.5),
                    hovertemplate="%{x} jours : %{y:.0f} % des feux couverts<extra></extra>")
    fig.add_scatter(x=xs, y=[100 * v for v in rho], name="Rhône (40 feux, dont 35 en 2015)",
                    line=dict(color=SERIE_2, width=2.5, shape="hv"),
                    hovertemplate="%{x} jours : %{y:.0f} % des feux couverts<extra></extra>")
    fig.add_vline(x=N, line_color=TEXTE_2, line_dash="dot")
    fig.add_annotation(x=N, y=100, text=f"enveloppe choisie : {N} j", showarrow=False, xanchor="left", yanchor="top",
                       font=dict(color=TEXTE_2, size=12))
    mise_en_forme(fig, f"Une enveloppe de {N} jours couvre {pct(choisi.reg)} des feux dans la région ; "
                       f"au-delà de 60 jours, la courbe ne monte presque plus",
                  hauteur=400, xaxis=dict(title="jours de niveau 2 autorisés par saison"),
                  yaxis=dict(title="feux ≥ 1 ha couverts, en %", range=[0, 100]))
    graphique(fig)
with c2:
    rp = []
    for b, m in (("Niveau 1", ~j.n2 & ~j.n3), ("Niveau 2", j.n2), ("Niveau 3", j.n3)):
        x = j[m & (j.annee <= 2025)]
        rp.append((b, len(x) / x.nf.sum()))
    fig2 = go.Figure(go.Bar(x=[v for _, v in rp], y=[b for b, _ in rp], orientation="h",
                            marker_color=[NIVEAUX[1][1], NIVEAUX[2][1], NIVEAUX[3][1]],
                            text=[f"{fr(v)} jours" for _, v in rp], textposition="outside", textfont_color=TEXTE_2,
                            hovertemplate="%{y} : un feu ≥ 1 ha tous les %{x:.0f} jours de renfort<extra></extra>"))
    mise_en_forme(fig2, f"Le prix d'un feu couvert : {fr(rp[1][1])} jours de renfort au niveau 2, "
                        f"{fr(rp[0][1])} au niveau 1", hauteur=400,
                  xaxis=dict(title="jours de renfort par feu ≥ 1 ha couvert (région, 2006-2025)", range=[0, 160]),
                  yaxis=dict(autorange="reversed"))
    graphique(fig2)

encadre("lecture",
        "<ul><li><b>Le seuil 3 ne suffit pas</b> : il couvre moins d'un feu sur cinq dans la région et un seul feu "
        "en vingt ans dans le Rhône.</li>"
        f"<li><b>Le seuil 1 ne se justifie pas</b> : un jour de niveau 1 couvre un feu tous les {fr(rp[0][1])} jours, "
        f"près de dix fois moins qu'un jour de niveau 2.</li>"
        "<li><b>Le niveau 2 est le bon déclencheur</b>, et sa seule variable est le nombre de jours qu'on accepte de "
        "payer. C'est une décision budgétaire, à prendre avant la saison : la courbe en donne le rendement.</li></ul>",
        "Ce que disent ces deux graphiques")

# --- compteur de saison --------------------------------------------------------------------------
st.markdown("### Pendant la saison : le compteur d'alerte")
seuil_alerte = 38
total = deja2 + deja3
etat = ("Alerte" if total > seuil_alerte else "Épuisée" if deja2 >= N else "Normal")
kpis([("Jours engagés, tous niveaux", fr(total), f"dont {fr(deja2)} au niveau 2 et {fr(deja3)} au niveau 3"),
      ("Reste dans l'enveloppe", fr(max(N - deja2, 0)), f"jours de niveau 2, sur {N}"),
      ("Seuil d'alerte J(2)", f"{seuil_alerte} jours", "maximum des étés 2006-2025, tous niveaux"),
      ("État", etat, {"Normal": "dans l'enveloppe et sous le seuil d'alerte", "Épuisée": "enveloppe de niveau 2 consommée",
                      "Alerte": "la saison sort de l'historique"}[etat])])
encadre("alerte",
        "<b>Règle d'action écrite avant la saison.</b> Au-delà de 38 jours de renfort, la saison sort de tout ce qui "
        "a été observé de 2006 à 2025 (en 2026, ce cap a été franchi le 30 juillet). Le directeur départemental "
        "réexamine alors l'enveloppe : la prolonger au niveau 2, ou réserver la fin de saison au niveau 3. "
        "Une enveloppe épuisée avant le seuil d'alerte appelle le même réexamen.")

# --- limites et confirmations --------------------------------------------------------------------
c3, c4 = st.columns(2)
with c3:
    encadre("pourquoi",
            "<ul><li><b>Le seuil appliqué aujourd'hui</b> (M-6) : si c'est déjà le niveau 2, la décision porte "
            "seulement sur l'enveloppe.</li>"
            "<li><b>Le coût d'une journée de renfort et l'enveloppe 2027</b> (M-5) : pour passer des jours aux euros.</li>"
            "<li><b>Les interventions 2015-2026</b> (M-1, M-2) : pour mesurer la couverture dans le Rhône, où la base "
            "nationale ne voit que 0,7 % des feux de végétation.</li></ul>",
            "Ce que le SDMIS doit confirmer")
with c4:
    encadre("pourquoi",
            "<ul><li>Avant 2024, le niveau d'un jour est <b>reconstitué</b> : il sous-estime la couverture d'environ "
            "10 points sur 2024-2025.</li>"
            "<li>Dans le Rhône, <b>35 des 40 feux datent de 2015</b> : la courbe orange décrit surtout cette saison.</li>"
            "<li>L'enveloppe est consommée <b>dans l'ordre d'arrivée</b> des jours de niveau 2, sans connaître la "
            "suite de la saison : c'est la règle applicable en pratique.</li></ul>",
            "Les limites de ces chiffres")
