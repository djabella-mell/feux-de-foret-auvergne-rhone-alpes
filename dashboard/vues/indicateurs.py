"""Page 2 · Ce que montrent les données : le travail en bref, puis trois indicateurs, un par question."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from commun import (GRIS, NIVEAUX, SERIE_1, SERIE_2, TEXTE, TEXTE_2, aide_decision, communes_geo, encadre, entete, fr,
                    graphique, jours_prevision, loi_2027, mise_en_forme, page, pct, pied, pv, resultat, section)

page("Ce que montrent les données")
jr = aide_decision()["jours"]
h = jr[jr.annee <= 2025]
N = int(st.session_state.get("enveloppe", 38))

entete("SDMIS 69 · Saison feux 2027 · Page 2 sur 3 · Ce que montrent les données",
       "Trois indicateurs suffisent pour décider.",
       "Nous avons rassemblé et contrôlé <b>12 sources publiques</b> dans un entrepôt de données. Nous avons ensuite rejoué "
       "<b>20 étés</b> (2006-2025) jour par jour : le niveau de danger de chaque jour, et les feux de plus d'1 ha qui sont partis "
       "ce jour-là. Trois indicateurs en sortent, un par question de la direction.")
st.markdown(f"""<div class="flux">
<div class="e"><div class="h">Sources</div><div class="t">12 publiques</div></div>
<div class="e"><div class="h">Historique</div><div class="t">20 étés · {fr(h.nf.sum())} feux</div></div>
<div class="e"><div class="h">Météo</div><div class="t">68 étés reconstitués</div></div>
<div class="e"><div class="h">Qualité</div><div class="t">45 règles contrôlées</div></div></div>""", unsafe_allow_html=True)


def bloc(titre_ind: str, question: str, valeur: str, sous: str, retenir: str):
    st.markdown(f'<div class="section">{titre_ind}</div><div class="section-sous">{question}</div>', unsafe_allow_html=True)
    return valeur, sous, retenir


def colonne_droite(col, valeur, sous, retenir):
    col.markdown(f'<div class="kpi"><div class="val">{valeur}</div><div class="sous">{sous}</div></div>', unsafe_allow_html=True)
    with col:
        encadre("lecture", retenir, "À retenir")


# --- Indicateur 1 : part des feux couverts selon le niveau de déclenchement ------------------------------------
total_j, total_f = len(h), h.nf.sum()
options = [("Niveau 3 seulement", h.n3), ("Dès le niveau 2", h.n2 | h.n3), ("Tous les jours (niveau 1)", np.ones(len(h), bool))]
part_j = [m.sum() / total_j for _, m in options]
part_f = [h.nf[m].sum() / total_f for _, m in options]
rp = resultat("s3_rendement_par_niveau").set_index(["perimetre", "bande"]).jours_par_feu

v = bloc("1 · Les feux couverts selon le niveau de déclenchement",
         "Question : à partir de quel niveau déclencher ? Mesure : la part des feux de plus d'1 ha partis un jour où le renfort était en place.",
         f"{pct(part_f[0])} → {pct(part_f[1])}", "des feux couverts, en passant du niveau 3 au niveau 2",
         f"Le niveau 3 laisse passer plus de quatre feux sur cinq. Dès le niveau 2, le renfort couvre {pct(part_f[1])} des feux "
         f"pour {pct(part_j[1])} des jours de l'été. Descendre au niveau 1 coûte cher : il faut <b>{fr(rp[('region', 'niveau 1')])} "
         f"jours de renfort</b> pour couvrir un feu de plus, contre {fr(rp[('region', 'niveau 2 seul')])} au niveau 2.")
c1, c2 = st.columns([3, 2])
with c1:
    noms = [n for n, _ in options]
    fig = go.Figure()
    fig.add_bar(name="Jours de l'été renforcés", x=noms, y=[100 * x for x in part_j], marker_color=GRIS,
                text=[pct(x) for x in part_j], textposition="outside", textfont_color=TEXTE_2,
                hovertemplate="%{x} : %{y:.0f} % des jours renforcés<extra></extra>")
    fig.add_bar(name="Feux de plus d'1 ha couverts", x=noms, y=[100 * x for x in part_f], marker_color=SERIE_2,
                text=[pct(x) for x in part_f], textposition="outside", textfont_color=TEXTE,
                hovertemplate="%{x} : %{y:.0f} % des feux couverts<extra></extra>")
    mise_en_forme(fig, "Dès le niveau 2, on couvre la plupart des feux en renforçant une petite partie de l'été",
                  hauteur=380, barmode="group", bargap=.3, yaxis=dict(title="% de l'été (région, 2006-2025)", range=[0, 112]))
    graphique(fig)
colonne_droite(c2, *v)

# --- Indicateur 2 : jours de renfort à financer en 2027 --------------------------------------------------------
y = pv.comptes(jours_prevision(), "69", "n2s").loc[1959:2026]
t = loi_2027("69", "n2s", 1959, True)
q10, med, q90 = np.quantile(t, [.1, .5, .9])
risque = (t > N).mean()
v = bloc("2 · Les jours de renfort à financer en 2027",
         "Question : avec quel budget ? Mesure : le nombre de jours de niveau 2 dans le Rhône, été par été, et ce qu'il peut être en 2027.",
         pct(risque), f"de risque qu'une enveloppe de {N} jours de niveau 2 ne suffise pas en 2027 (Rhône)",
         f"Le nombre de jours varie énormément d'un été à l'autre et augmente depuis 1959 ; 2026 a battu tous les records "
         f"({fr(y.loc[2026])} jours de niveau 2). Pour 2027, 8 étés sur 10 donneraient entre {fr(q10)} et {fr(q90)} jours. "
         f"Une enveloppe de {N} jours suffit dans {pct(1 - risque)} des cas : le budget peut se fixer avant l'été, "
         "en connaissant son risque.")
c1, c2 = st.columns([3, 2])
with c1:
    fig = go.Figure()
    fig.add_bar(x=y.index, y=y.values, marker_color=[SERIE_2 if a == 2026 else GRIS for a in y.index], name="étés passés",
                hovertemplate="%{x} : %{y} jours de niveau 2<extra></extra>")
    fig.add_trace(go.Scatter(x=[2027, 2027], y=[q10, q90], mode="lines", line=dict(color=SERIE_1, width=10),
                             name="2027 : 8 étés sur 10", hovertemplate="2027 : %{y:.0f} jours<extra></extra>"))
    fig.add_trace(go.Scatter(x=[2027], y=[med], mode="markers", marker=dict(size=13, color=TEXTE, symbol="diamond"),
                             name="2027 : valeur médiane", hovertemplate="2027 : médiane %{y:.0f} jours<extra></extra>"))
    fig.add_hline(y=N, line_color=NIVEAUX[4][1], line_dash="dash")
    fig.add_annotation(x=1960, y=N, text=f"enveloppe proposée : {N} jours", showarrow=False, xanchor="left", yanchor="bottom",
                       font=dict(color=NIVEAUX[4][1], size=12))
    mise_en_forme(fig, "Jours de niveau 2 par été dans le Rhône : 68 étés reconstitués, et ce que 2027 peut donner",
                  hauteur=380, yaxis=dict(title="jours de niveau 2 (4 juin - 1er octobre)"))
    graphique(fig)
colonne_droite(c2, *v)

# --- Indicateur 3 : forêt éloignée des casernes ------------------------------------------------------------------
c, k, anneaux = communes_geo()
rep = c[c.reperee]
part = rep.surface_foret_ha.sum() / c.surface_foret_ha.sum()
v = bloc("3 · La forêt éloignée des casernes",
         "Question : où concentrer les moyens ? Mesure : la part de la forêt du Rhône située dans des communes boisées à 40 % ou "
         "plus et à plus de 4 km de la caserne la plus proche.",
         pct(part), f"de la forêt du département dans {len(rep)} communes, au nord-ouest",
         "Les feux passés du Rhône sont trop peu nombreux dans la base nationale pour désigner des communes. Nous avons donc "
         "croisé le combustible (la forêt) et l'éloignement des secours. Le risque d'un feu qui s'étend avant l'arrivée des "
         f"engins se concentre dans le <b>Haut-Beaujolais et les monts de Tarare</b> : {len(rep)} communes, à "
         f"{fr(rep.distance_cis_km.median(), 1)} km d'une caserne en médiane.")
c1, c2 = st.columns([3, 2])
with c1:
    VERTS = ["#1b241d", "#245a30", "#3f9b4c", "#a6e0ad"]
    fig = go.Figure()
    for (bas, haut), vert, nom in zip([(0, .2), (.2, .4), (.4, .6), (.6, 1.01)], VERTS,
                                      ["moins de 20 %", "20 à 40 %", "40 à 60 %", "60 % et plus"]):
        xs, ys = [], []
        for code in c[(c.taux_boisement >= bas) & (c.taux_boisement < haut)].code_commune:
            for a in anneaux[code]:
                xs += [p[0] for p in a] + [None]
                ys += [p[1] for p in a] + [None]
        fig.add_trace(go.Scatter(x=xs, y=ys, fill="toself", fillcolor=vert, mode="lines", line=dict(color="#0a0a0b", width=.6),
                                 hoverinfo="skip", name=f"boisement {nom}"))
    fig.add_trace(go.Scatter(x=k.lon, y=k.lat, mode="markers", name="caserne du SDMIS",
                             marker=dict(size=5, color=TEXTE, line=dict(width=1, color="#0a0a0b")),
                             text=k.nom_site, hovertemplate="%{text}<extra></extra>"))
    fig.add_trace(go.Scatter(x=rep.lon, y=rep.lat, mode="markers", name="commune repérée",
                             marker=dict(size=15, color="rgba(0,0,0,0)", line=dict(width=2.5, color=SERIE_1)),
                             customdata=np.stack([rep.libelle_commune, 100 * rep.taux_boisement, rep.distance_cis_km], axis=1),
                             hovertemplate="<b>%{customdata[0]}</b><br>boisement %{customdata[1]:.0f} %<br>"
                                           "caserne à %{customdata[2]:.1f} km<extra></extra>"))
    mise_en_forme(fig, f"Les {len(rep)} communes repérées sont au nord-ouest, là où les casernes sont les plus espacées", 520,
                  xaxis=dict(visible=False), yaxis=dict(visible=False, scaleanchor="x", scaleratio=1 / np.cos(np.radians(45.87))),
                  legend=dict(orientation="h", x=0, y=-0.02, yanchor="top", font=dict(color=TEXTE_2, size=11)))
    fig.update_layout(margin=dict(l=0, r=0, t=12, b=60))
    graphique(fig)
colonne_droite(c2, *v)

with st.expander("D'où viennent ces chiffres, et leurs limites"):
    st.markdown("""
- **Feux** : base nationale des incendies de forêt (BDIFF), feux de plus d'1 ha partis entre le 4 juin et le 1er octobre, 2006-2025, région Auvergne-Rhône-Alpes.
- **Niveau de danger** : indice forêt météo recalculé par Météo-France depuis 1958 (réanalyse SAFRAN), comparé aux seuils des bulletins réels 2024-2026 de chaque département. Il reproduit le bulletin réel avec un score de 0,93 dans le Rhône.
- **Prévision 2027** : 20 000 étés simulés à partir des 68 étés passés et de leur tendance ; testée sur 1991-2026, la fourchette annoncée a été juste 31 fois sur 36.
- **Forêt et casernes** : BD Forêt et contours des communes (IGN), 101 sites du SDMIS (Grand Lyon). Distance à vol d'oiseau, pas un temps de trajet.
- **Limites** : un feu « couvert » n'est pas un feu « évité » ; la base nationale ne voit qu'une petite partie des feux du Rhône (0,7 pour 100 interventions), d'où le calcul sur la région ; le coût d'une journée de renfort n'est pas public.
""")
pied("vues/indicateurs.py")
