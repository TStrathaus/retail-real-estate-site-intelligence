"""Start tab: problem, approach, result. Meant to make visitors run the funnel once."""
from __future__ import annotations

from pathlib import Path

import streamlit as st

from utils.config import presets_only_mode

ASSETS = Path(__file__).resolve().parent.parent / "assets" / "home"


def _card(title: str, body: str, accent: str) -> str:
    return (
        f"<div style='background:#FFFFFF;border-top:4px solid {accent};"
        f"border-radius:8px;padding:18px 20px;"
        f"box-shadow:0 1px 3px rgba(0,0,0,0.10);'>"
        f"<div style='font-size:0.75rem;font-weight:700;letter-spacing:0.08em;"
        f"color:#555;margin-bottom:6px;'>{title}</div>"
        f"<div style='font-size:0.98rem;line-height:1.5;'>{body}</div></div>"
    )


def render(brand: dict) -> None:
    accent = brand["brand_colors"]["accent"]
    name = brand["brand"]

    # ---- Hero -------------------------------------------------------------
    st.markdown(
        f"<h1 style='margin-bottom:0.2rem;'>Where should the next "
        f"<span style='color:{accent}'>{name}</span> store open?</h1>"
        f"<p style='font-size:1.15rem;color:#333;margin-top:0;'>"
        f"From a street address to a scored, financed deal memo in about "
        f"five minutes. Open data only, every number traceable.</p>",
        unsafe_allow_html=True,
    )
    # ---- Problem / Approach / Result next to the hero map ---------------
    left, right = st.columns([5, 6], gap="large")
    with left:
        st.markdown(_card(
            "THE PROBLEM",
            "A premium store lease runs 10 years and costs millions. Yet the "
            "decision often rests on a site visit, gut feeling and a broker "
            "exposé. Competitors, flood risk, footfall and cannibalisation of "
            "existing stores are checked late, or not at all.",
            "#C62828",
            ), unsafe_allow_html=True)
        st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)
        st.markdown(_card(
            "THE APPROACH",
            "A 6-step analyst funnel: Location, Market, Proximity, Footfall, "
            "Score, DCF Leasehold. It combines OpenStreetMap, Swiss BFS "
            "demographics, BAFU flood maps and a brand config that knows "
            f"{name}'s competitors, partners and existing stores. "
            "<b>Glass box</b>: every score shows its breakdown, every weight "
            "is adjustable in the sidebar.",
            "#1565C0",
            ), unsafe_allow_html=True)
        st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)
        st.markdown(_card(
            "THE RESULT",
            "A Site Score from 0 to 100 with a clear verdict and a 5-year "
            "<b>leasehold DCF</b> (NPV, IRR, payback, Bear/Base/Bull) with live "
            "sensitivity sliders: would you sign this lease? "
            "Swap one JSON file and the same engine works for any retailer.",
            accent,
            ), unsafe_allow_html=True)
        st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)
    with right:
        st.image(
            str(ASSETS / "hero_map.jpg"),
            caption="Zurich Altstadt: shop density heatmap, pedestrian streets, "
            "classified POIs and the 500 m catchment, all from OpenStreetMap.",
        )

    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

    # ---- Two teaser screenshots ------------------------------------------
    i1, i2 = st.columns(2)
    with i1:
        st.markdown("##### Red flags surface in step 1")
        st.image(
            str(ASSETS / "location_flood.jpg"),
            caption="Limmatquai 28: high flood risk (BAFU) costs 15 points, and "
            "an existing store 370 m away triggers a cannibalisation check.",
        )
    with i2:
        st.markdown("##### One score, fully explained")
        st.image(
            str(ASSETS / "score.jpg"),
            caption="Raw 72, minus 15 for flood, plus 8 for sustainability: "
            "the verdict is 'needs deeper review', not a black-box number.",
        )

    # ---- Call to action --------------------------------------------------
    preset_hint = (
        "Pick one of the walk-through presets in Step 1, for example "
        "<b>Niederdorfstrasse 21</b>"
        if presets_only_mode()
        else "Enter any Swiss address or pick a preset such as "
        "<b>Niederdorfstrasse 21</b>"
    )
    st.markdown(
        f"<div style='margin-top:1.5rem;background:#1A1A1A;color:#FFF;"
        f"border-radius:10px;padding:22px 26px;'>"
        f"<div style='font-size:1.3rem;font-weight:700;color:#FFF;'>"
        f"Try it: one run takes about five minutes</div>"
        f"<div style='font-size:1rem;margin-top:6px;color:#FFF;'>"
        f"Open the <b style='color:{accent}'>🔍 New Site</b> tab above. "
        f"{preset_hint}, then click through the six steps. "
        f"Would you sign this lease?</div></div>",
        unsafe_allow_html=True,
    )
