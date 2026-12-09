"""Chart 2: change in soil moisture per degree of warming, by ecosystem class.

Data: Beem-Miller et al. 2026, ESSD 18, 9205-9221, Table 2 (p. 9213), same
values in supplement Table S4. Estimated marginal mean slope of warmed-minus-
control volumetric water content (% VWC per deg C) with 95 % credible limits,
evaluated at +3.3 deg C warming, 0.31 m depth, 38 % VWC ambient moisture and
9.9 deg C ambient soil temperature. Values are the paper's published numbers;
nothing is recomputed.
"""

import plotly.graph_objects as go

# (ecosystem class, slope, lower 95 %, upper 95 %)
rows = [
    ("Boreal forest", -0.42, -0.61, -0.23),
    ("Temperate forest", -0.17, -0.71, 0.37),
    ("Subtropical forest", 0.11, -0.33, 0.56),
    ("Tropical forest", 0.08, -0.26, 0.43),
    ("Grassland", 0.43, 0.00, 0.88),
    ("Cropland", 0.13, -0.17, 0.42),
    ("Tundra", -0.02, -0.23, 0.20),
]

names = [r[0] for r in rows]
slope = [r[1] for r in rows]
minus = [r[1] - r[2] for r in rows]
plus = [r[3] - r[1] for r in rows]

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        x=slope,
        y=names,
        mode="markers",
        name="slope with 95 % credible interval",
        error_x=dict(type="data", symmetric=False, array=plus, arrayminus=minus, thickness=2.5, width=7),
        marker=dict(size=16),
    )
)
fig.add_vline(x=0, line_width=1.5, line_dash="dash", line_color="#6b7280")
fig.update_yaxes(autorange="reversed", automargin=True, ticksuffix="  ")
fig.update_xaxes(
    title_text="Soil moisture change, % VWC per °C",
    range=[-1, 1],
    dtick=0.5,
    zeroline=False,
)
fig.update_layout(showlegend=False, font_size=40)
fig.update_xaxes(tickfont_size=36, title_font_size=40, automargin=True, title_standoff=18)
fig.update_yaxes(tickfont_size=40)
