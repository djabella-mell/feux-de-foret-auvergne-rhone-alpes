"""Page 1 · Objectif et contexte : la situation, ce que la direction demande, l'objectif que nous nous fixons."""
import streamlit as st

from commun import (Q_NIVEAU, Q_OU, aide_decision, donnees, encadre, entete, fr, kpis, option, page, pct, pied, section)

page("Saison feux 2027 · SDMIS 69")
d = donnees()
dj = d["fct_danger_jour"]
dj = dj[dj.niveau_j1.notna()]
j2 = (dj.niveau_j1 >= 2).groupby([dj.code_departement, dj.annee]).sum().unstack()[2026]
sis = d["fct_sdis_feux_vegetation"]
sis = sis[sis.annee.between(2014, 2024) & sis.feux_vegetation.notna()]
inter = sis.groupby("code_departement").feux_vegetation.mean()
jr = aide_decision()["jours"]
base = option(jr, 0)

entete("SDMIS 69 · Saison feux 2027 · Page 1 sur 3 · Objectif et contexte",
       "Préparer l'été 2027<br>avec un budget qui ne permet pas de tout renforcer.",
       "Le SDMIS du Rhône attend pour 2027 <b>autant de feux de forêt qu'en 2026, voire davantage</b>. Son dispositif renforcé "
       "(patrouilles, guet, prépositionnement) ne peut pas couvrir <b>tout le département pendant tout l'été</b>, et le seuil "
       "de déclenchement actuel est contesté : des chefs de centre voient des jours de danger élevé sans feu, d'autres des feux "
       "partis les jours où l'indice était au plus bas.")

section("Le contexte")
kpis([("Jours de danger ≥ niveau 2 en 2026", fr(j2["69"]), f"Rhône · médiane française : {fr(j2.median())}"),
      ("Interventions feux de végétation par an", fr(inter["69"]), "Rhône, moyenne 2014-2024"),
      ("Forêt du département", f"{fr(d['dim_communes_rhone'].surface_foret_ha.sum())} ha", "surtout au nord-ouest"),
      ("Feux de plus d'1 ha en été", fr(base["feux"]), "région, 2006-2025")])

section("Ce que la direction nous demande", "Deux arbitrages, et savoir sur quoi s'appuyer pour les faire.")
for col, (n, q) in zip(st.columns(2), [("Arbitrage 1", Q_OU), ("Arbitrage 2", Q_NIVEAU)]):
    col.markdown(f'<div class="cmd" style="min-height:8.6rem"><span class="badge">{n}</span><div class="q">« {q} »</div></div>', unsafe_allow_html=True)

section("Notre objectif")
encadre("pourquoi",
        "<span style='font-size:1.15rem;color:#f0efec;line-height:1.5'><b>Que le renfort soit en place le jour où les feux "
        "partent, dans un nombre de jours que le budget peut payer.</b></span><br>"
        f"Si le renfort est réservé au niveau 3, il n'est en place que pour <b>{pct(base['couverture'])}</b> des feux. "
        "Cible : <b>au moins 70 %</b> sur les saisons 2027 à 2029, avec un nombre de jours de renfort voté avant le 31 mai 2027.")

section("Notre démarche")
st.markdown("""<div class="flux">
<div class="e"><div class="h">Les données</div><div class="t">12 sources publiques, 20 étés</div>
<div class="d">Météo-France, base nationale des feux, IGN, Insee, ministère de l'Intérieur, SDMIS.</div></div><div class="fl">→</div>
<div class="e"><div class="h">Les indicateurs</div><div class="t">Trois, pas plus</div>
<div class="d">Feux couverts, jours de renfort à financer, forêt loin des casernes.</div></div><div class="fl">→</div>
<div class="e"><div class="h">La décision</div><div class="t">Quatre recommandations</div>
<div class="d">Applicables avec les moyens actuels, datées, avec leur coût en jours.</div></div></div>""",
            unsafe_allow_html=True)
pied("vues/accueil.py")
