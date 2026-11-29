"""Regional contributions to the 2024-2025 rise in UNAIDS's global imputed shares.

Data: UNAIDS Global AIDS Update 2026 methods annex, Table A1.3 (printed p.14),
imputed share of each region's values in 2024 and 2025. Weights: UNAIDS 2026
global HIV fact sheet, regional people living with HIV in 2025 (p.5) and
regional ART coverage in 2025 (p.6). The decomposition is The Nightly Build's
own arithmetic; UNAIDS does not publish it. The same 2025 weights are used for
both years. Contribution of region r, in percentage points of the global share:
    w_r * (share_r,2025 - share_r,2024) / sum(w)
The reconstructed global shares (3.8% -> 9.8% and 6.9% -> 11.2%) match the
printed 4% -> 10% and 7% -> 11%.
"""

import plotly.graph_objects as go

regions = [
    "Asia and the Pacific",
    "Caribbean",
    "Eastern and southern Africa",
    "Eastern Europe and central Asia",
    "Latin America",
    "Middle East and North Africa",
    "Western and central Africa",
    "Western and central Europe and North America",
]
# People living with HIV, 2025, millions (fact sheet p.5)
plhiv = [7.1, 0.34, 21.1, 2.0, 2.6, 0.24, 5.2, 2.4]
# ART coverage, all ages, 2025 (fact sheet p.6)
art_cov = [0.72, 0.73, 0.85, 0.56, 0.71, 0.53, 0.74, 0.80]
# Table A1.3, percent imputed
kos_2024 = [0, 0, 5, 2, 0, 6, 0, 19]
kos_2025 = [1, 0, 6, 2, 13, 4, 2, 92]
vls_2024 = [4, 0, 1, 1, 10, 43, 25, 33]
vls_2025 = [4, 0, 2, 1, 21, 14, 20, 97]

on_art = [p * c for p, c in zip(plhiv, art_cov)]


def contributions(weights, before, after):
    total = sum(weights)
    return [w * (b - a) / total for w, a, b in zip(weights, before, after)]


def label(v):
    return "" if abs(v) < 0.05 else f"{v:+.1f}"


kos = contributions(plhiv, kos_2024, kos_2025)
vls = contributions(on_art, vls_2024, vls_2025)

order = sorted(range(len(regions)), key=lambda i: kos[i] + vls[i])
labels = [regions[i] for i in order]
short = {
    "Asia and the Pacific": "Asia and<br>the Pacific",
    "Eastern and southern Africa": "Eastern and<br>southern Africa",
    "Eastern Europe and central Asia": "Eastern Europe<br>and central Asia",
    "Middle East and North Africa": "Middle East and<br>North Africa",
    "Western and central Africa": "Western and<br>central Africa",
    "Western and central Europe and North America": "W. and C. Europe<br>and N. America",
}
labels = [short.get(s, s) for s in labels]

fig = go.Figure()
fig.add_trace(
    go.Bar(
        name="Knowledge of status (global 4% → 10%)",
        y=labels,
        x=[kos[i] for i in order],
        orientation="h",
        text=[label(kos[i]) for i in order],
        textposition="outside",
    )
)
fig.add_trace(
    go.Bar(
        name="Viral suppression (global 7% → 11%)",
        y=labels,
        x=[vls[i] for i in order],
        orientation="h",
        text=[label(vls[i]) for i in order],
        textposition="outside",
    )
)
fig.update_layout(
    barmode="group",
    margin=dict(l=10, r=40, t=10, b=100),
    bargap=0.12,
    font=dict(size=30),
    legend=dict(
        orientation="v", x=0.99, y=0.45, xanchor="right", yanchor="middle", traceorder="reversed",
        font=dict(size=27),
    ),
    xaxis=dict(
        title="Points added to the global imputed share, 2024–2025",
        range=[-1.2, 5.0],
        title_standoff=12,
        zeroline=True,
        tickfont=dict(size=30),
        title_font=dict(size=30),
    ),
    yaxis=dict(automargin=True, tickfont=dict(size=27)),
)
