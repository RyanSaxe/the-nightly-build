"""Charpy V-notch energy of the ruptured A212 Grade B shell versus temperature.

Data: IFT report to FERC (15 December 2026), Tables 13-16, pp. 127-129:
91 standard specimens from penstock Sections 1 and 5, T-L and T-S notch
orientations. Markers: assumed steel temperature 40 F (pp. 129-130); the
report's fitted value of about 4 ft-lb at 45 F (p. 125); the 2024
specification for new pipe steel, 25 ft-lb average at 20 F or lower (p. 58).
"""

import plotly.graph_objects as go

# (temperature F, [absorbed energy ft-lb, ...]) per table
SERIES = {
    "Section 5 T-L": [
        (68, [4, 5, 5, 5, 4]),
        (100, [10, 11, 8, 11, 9]),
        (125, [14, 16, 14, 16, 14]),
        (150, [24, 21, 27, 20, 22]),
        (212, [46, 46, 53, 53, 52]),
        (300, [68, 65, 67, 66, 66]),
    ],
    "Section 5 T-S": [
        (68, [5, 4, 4, 5, 5]),
        (100, [12, 12, 10, 10, 10]),
        (125, [19, 14, 17, 15, 16]),
        (150, [25, 22, 23, 25, 23]),
        (212, [52, 58, 59, 58, 61]),
        (300, [77, 74, 77, 86, 76]),
    ],
    "Section 1 T-L": [
        (65, [6]),
        (75, [8, 7, 8]),
        (125, [17, 14, 19]),
        (175, [36, 31, 36]),
        (212, [46, 50, 51]),
        (300, [67, 67, 67]),
    ],
    "Section 1 T-S": [
        (75, [8, 9, 9]),
        (125, [17, 17, 16]),
        (175, [36, 37, 33]),
        (212, [50, 58, 52]),
        (300, [94, 79, 81]),
    ],
}

xs, ys = [], []
for rows in SERIES.values():
    for temp, energies in rows:
        xs.extend([temp] * len(energies))
        ys.extend(energies)
assert len(xs) == 91

fig = go.Figure()
fig.add_vrect(x0=0, x1=65, fillcolor="rgba(120,120,120,0.10)", line_width=0)
fig.add_annotation(
    x=33, y=91, text="no tests<br>below 65°F", showarrow=False, font_size=24
)
fig.add_trace(
    go.Scatter(
        name="Measured, 91 specimens",
        x=xs,
        y=ys,
        mode="markers",
        marker=dict(size=12, opacity=0.75),
    )
)
fig.add_trace(
    go.Scatter(
        name="Report's fit, ~4 ft-lb at 45°F",
        x=[45],
        y=[4],
        mode="markers",
        marker=dict(size=18, symbol="circle-open", line_width=3),
    )
)
fig.add_trace(
    go.Scatter(
        name="2024 spec for new pipe steel",
        x=[20],
        y=[25],
        mode="markers",
        marker=dict(size=18, symbol="diamond"),
    )
)
fig.add_shape(type="line", x0=40, x1=40, y0=0, y1=80, line=dict(dash="dash", width=1.5, color="#333"))
fig.add_annotation(
    x=40, y=55, text="steel at<br>about 40°F", showarrow=False, xanchor="left",
    xshift=6, font_size=24,
)
fig.update_layout(
    xaxis_title="Test temperature (°F)",
    yaxis_title="Charpy absorbed energy (ft-lb)",
    xaxis=dict(range=[0, 320], dtick=40),
    yaxis=dict(range=[0, 100]),
    legend=dict(orientation="v", x=0.99, y=0.03, xanchor="right", yanchor="bottom", font_size=22,
                bgcolor="rgba(255,255,255,0.85)"),
    xaxis_title_font_size=24,
    yaxis_title_font_size=24,
    xaxis_tickfont_size=22,
    yaxis_tickfont_size=22,
    margin=dict(t=20),
)
