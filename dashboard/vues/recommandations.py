"""Page 3 · Nos recommandations : quatre décisions, leur effet simulé, le calendrier et ce qu'il faut au SDMIS."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from commun import (SERIE_2, TEXTE_2, aide_decision, communes_geo, encadre, entete, fr, graphique, kpis,
                    loi_2027, mise_en_forme, option, page, pct, pied, resultat, section)

page("Nos recommandations")
ss = st.session_state
jr = aide_decision()["jours"]
rp = resultat("s3_rendement_par_niveau").set_index(["perimetre", "bande"]).jours_par_feu
c, _, _ = communes_geo()
rep = c[c.reperee]
bs = resultat("s3_backtest_saison")
bs = bs[bs.jour == 41]

entete("SDMIS 69 · Saison feux 2027 · Page 3 sur 3 · Nos recommandations",
       "Quatre décisions à prendre<br>avant le 31 mai 2027.",
       "Elles répondent aux deux arbitrages de la direction, s'appliquent avec les moyens actuels et se mesurent dès "
       "l'automne 2027. Le simulateur, plus bas, montre l'effet de l'enveloppe de jours que vous choisirez.")

# --- le simulateur d'abord calculé, pour que les cartes affichent l'enveloppe choisie --------------------------------
N = int(ss.get("enveloppe", 38))
rh_n, rh_inf, rh_0 = option(jr, N, ["69"]), option(jr, np.inf, ["69"]), option(jr, 0, ["69"])
reg_0 = option(jr, 0)
an = lambda o: o["par_an"].droplevel(0)
risque = (loi_2027("69", "n2s", 1959, True) > N).mean()

RECOS = [
    ("1", "Déclencher le renfort dès le niveau 2", "Arbitrage 2 · à partir de quel niveau",
     f"Le renfort serait en place pour <b>{pct(option(jr, np.inf)['couverture'])}</b> des feux au lieu de {pct(reg_0['couverture'])} "
     "(région, 20 étés). Le niveau 1 ne se justifie pas : "
     f"{fr(rp[('region', 'niveau 1')])} jours de renfort par feu couvert, contre {fr(rp[('region', 'niveau 2 seul')])}.",
     "Aucun en soi : c'est une règle. Le coût vient du nombre de jours (recommandation 2).",
     "Vote avant le 31 mai 2027 · bulletin de la veille · direction départementale"),
    ("2", f"Plafonner à {N} jours de niveau 2 par été", "Arbitrage 2 · avec quel budget",
     f"Les jours de niveau 3 restent toujours renforcés. Dans le Rhône, ce plafond n'a jamais été atteint de 2006 à 2025 ; "
     f"en 2026, il aurait limité le renfort à <b>{fr(an(rh_n).get(2026))} jours au lieu de {fr(an(rh_inf).get(2026))}</b>. "
     f"Risque qu'il ne suffise pas en 2027 : {pct(risque)}.",
     f"{N} journées de renfort au plus, en plus des jours de niveau 3. Montant en euros dès que le coût d'une journée est connu.",
     "Vote du budget avant le 31 mai 2027 · direction et finances"),
    ("3", "Prépositionner au nord-ouest les jours de niveau 2", "Arbitrage 1 · où concentrer les moyens",
     f"{len(rep)} communes boisées à 40 % ou plus et à plus de 4 km d'une caserne portent "
     f"<b>{pct(rep.surface_foret_ha.sum() / c.surface_foret_ha.sum())} de la forêt</b> du Rhône (Haut-Beaujolais, monts de Tarare).",
     "Des moyens existants déplacés les jours de niveau 2 : pas d'engin supplémentaire.",
     "Liste à valider par l'état-major avec le schéma de couverture des risques (SDACR), avant juin 2027"),
    ("4", "Piloter la saison avec des alertes écrites d'avance", "Tenir le budget pendant l'été",
     "Au-delà de 23 jours de renfort cumulés, l'été est chaud : préparer la décision. Au-delà de 38, réexaminer l'enveloppe "
     f"sous 48 heures. L'outil de projection anticipe : au 15 juillet, il se trompe de {fr(bs.erreur_abs.mean(), 1)} jours "
     f"en moyenne, contre {fr(bs.erreur_abs_naif.mean(), 1)} pour une simple règle de trois.",
     "Un point hebdomadaire sur le nombre de jours consommés.",
     "Chaque semaine de juin à septembre · directeur départemental"),
]
for n, titre, arb, pourquoi, cout, quand in RECOS:
    st.markdown(f"""<div class="cmd" style="margin-bottom:.9rem">
<span class="badge">Recommandation {n}</span> <span style="color:#898781;font-size:.85rem;margin-left:.4rem">{arb}</span>
<div class="q" style="font-size:1.25rem;margin:.2rem 0 .7rem 0">{titre}</div>
<div style="display:grid;grid-template-columns:2.2fr 1.3fr 1.3fr;gap:1.2rem">
<div><div class="r" style="text-transform:uppercase;letter-spacing:.06em;font-size:.74rem">Pourquoi</div><div style="color:#c3c2b7;line-height:1.5">{pourquoi}</div></div>
<div><div class="r" style="text-transform:uppercase;letter-spacing:.06em;font-size:.74rem">Coût</div><div style="color:#c3c2b7;line-height:1.5">{cout}</div></div>
<div><div class="r" style="text-transform:uppercase;letter-spacing:.06em;font-size:.74rem">Quand, qui</div><div style="color:#c3c2b7;line-height:1.5">{quand}</div></div>
</div></div>""", unsafe_allow_html=True)

# --- simulateur ------------------------------------------------------------------------------------------------------
section("Simuler l'enveloppe de jours", "Déplacez le curseur : les recommandations ci-dessus et les chiffres ci-dessous suivent.")
c1, c2 = st.columns([1, 2])
with c1:
    st.slider("Jours de niveau 2 financés par été", 0, 90, N, 1, key="enveloppe")
    cout = st.number_input("Coût d'une journée de renfort (€, à fournir par le SDMIS)", 0, value=int(ss.get("cout", 0)),
                           step=500, key="cout")
eur = (lambda j: f" · {fr(j * cout / 1000)} k€") if cout else (lambda j: "")
with c2:
    kpis([("Feux couverts, Rhône", f"{fr(rh_n['feux_couverts'])} / {fr(rh_n['feux'])}", f"contre {fr(rh_0['feux_couverts'])} au niveau 3 seul (2006-2025)"),
          ("Jours de renfort en 2026", fr(an(rh_n).get(2026)), f"au lieu de {fr(an(rh_inf).get(2026))} sans plafond" + eur(an(rh_n).get(2026))),
          ("Risque de dépasser en 2027", pct(risque), "Rhône, 20 000 étés simulés")])
xs = list(range(0, 91))
fig = go.Figure()
fig.add_scatter(x=xs, y=[100 * (loi_2027("69", "n2s", 1959, True) > x).mean() for x in xs], name="risque de dépasser l'enveloppe en 2027",
                line=dict(color=SERIE_2, width=3), hovertemplate="%{x} jours : %{y:.0f} % de risque<extra></extra>")
fig.add_vline(x=N, line_color=TEXTE_2, line_dash="dot")
fig.add_annotation(x=N, y=100 * risque, text=f"  {N} jours : {pct(risque)} de risque", showarrow=False, xanchor="left",
                   yanchor="bottom", font=dict(color=TEXTE_2, size=12))
mise_en_forme(fig, "Chaque jour ajouté réduit le risque de dépasser l'enveloppe en 2027 ; au-delà d'une quarantaine de jours, le gain devient faible",
              hauteur=320, xaxis=dict(title="jours de niveau 2 financés par été"),
              yaxis=dict(title="risque de dépassement en 2027 (Rhône), en %", range=[0, 100]), showlegend=False)
graphique(fig)

# --- calendrier, retour sur investissement, besoins ------------------------------------------------------------------
section("Calendrier et retour sur investissement",
        f"Le renfort est rentable si un feu couvert évite plus que le coût de {fr(rp[('rhone', 'niveau 2 seul')])} journées de renfort : "
        f"c'est ce que « coûte » un feu couvert au niveau 2 dans le Rhône. Ce seuil se chiffre en euros dès que le coût d'une journée est connu.")
kpis([("Règle et budget votés", "31 mai 2027", "avant les premiers bulletins"),
      ("Premier bilan", "15 oct. 2027", "jours consommés, feux couverts"),
      ("Effet mesuré", "2029", "trois étés, comparés à l'Allier, la Loire et le Puy-de-Dôme"),
      ("Cible", "≥ 70 %", f"des feux couverts en 2027-2029 · référence : {pct(option(jr, np.inf)['couverture'])} au niveau 2 sur 20 étés")])
encadre("alerte", "<b>Votre seuil actuel</b> (s'il est déjà au niveau 2, seules les recommandations 2 à 4 changent) · "
                  "<b>le coût d'une journée de renfort</b> · <b>vos interventions depuis 2015</b> (la base nationale n'en voit qu'une "
                  "petite partie) · <b>le journal des jours renforcés en 2027</b>, pour le bilan.", "Ce dont nous avons besoin du SDMIS")
st.markdown("<h2 style='color:#f0efec;margin-top:1.5rem'>Merci. Vos questions ?</h2>", unsafe_allow_html=True)
pied("vues/recommandations.py")
