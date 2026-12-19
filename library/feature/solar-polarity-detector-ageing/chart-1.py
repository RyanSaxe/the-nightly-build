"""AIA 304 and 1700 Angstrom effective area relative to 1 May 2010.

Computed from the AIA instrument team's V10 time-dependent response table
(aia_V10_20201119_190000_response_table.txt, rows 304_THIN and 1700) as
EA(t) = EFF_AREA * (1 + EFFA_P1 * days since T_START), divided by the
1 May 2010 value (304: 0.09640 cm^2, 1700: 0.03445 cm^2). Sampled every half
year. From 18 June 2018 the 304 slope is 0 by construction (a modelled
constant, not a measurement).
"""

import plotly.graph_objects as go
import plotly.io as pio

colorway = list(pio.templates[pio.templates.default].layout.colorway or []) or [None, None]

dates = [
    "2010-05-01", "2010-07-01", "2011-01-01", "2011-07-01", "2012-01-01",
    "2012-07-01", "2013-01-01", "2013-07-01", "2014-01-01", "2014-07-01",
    "2015-01-01", "2015-07-01", "2016-01-01", "2016-07-01", "2017-01-01",
    "2017-07-01", "2018-01-01", "2018-07-01", "2019-01-01", "2019-07-01",
    "2020-01-01", "2020-07-01", "2021-01-01", "2021-07-01", "2022-01-01",
    "2022-07-01", "2023-01-01", "2023-07-01", "2024-01-01", "2024-07-01",
]
a304 = [
    1.000, 0.898, 0.592, 0.428, 0.329, 0.363, 0.391, 0.346, 0.288, 0.228,
    0.159, 0.110, 0.102, 0.093, 0.084, 0.076, 0.067, 0.059, 0.059, 0.059,
    0.059, 0.059, 0.059, 0.059, 0.059, 0.059, 0.059, 0.059, 0.059, 0.059,
]
a1700 = [
    1.000, 1.002, 1.010, 0.980, 0.925, 0.830, 0.810, 0.778, 0.850, 0.879,
    0.878, 0.876, 0.874, 0.870, 0.869, 0.867, 0.865, 0.849, 0.825, 0.802,
    0.778, 0.771, 0.771, 0.771, 0.771, 0.771, 0.771, 0.771, 0.771, 0.771,
]

# 304 is tabulated with zero slope from 2018-06-18 (area 0.005686 cm^2).
FLAT_FROM = "2018-06-18"
k = dates.index("2018-07-01")
d304_meas = dates[:k] + [FLAT_FROM]
v304_meas = a304[:k] + [0.059]
d304_flat = [FLAT_FROM] + dates[k:] + ["2024-12-31"]
v304_flat = [0.059] + a304[k:] + [0.059]

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        name="1700 Å (UV)",
        x=dates + ["2024-12-31"],
        y=a1700 + [0.771],
        mode="lines",
        line=dict(width=3),
    )
)
fig.add_trace(
    go.Scatter(
        name="304 Å (EUV)",
        x=d304_meas,
        y=v304_meas,
        mode="lines",
        line=dict(width=3, dash="dash", color=colorway[1]),
    )
)
fig.add_trace(
    go.Scatter(
        name="304 Å, slope set to 0 in the table",
        x=d304_flat,
        y=v304_flat,
        mode="lines",
        line=dict(width=3, dash="dot", color=colorway[1]),
    )
)

for x0, x1 in (("2016-01-01", "2016-12-31"), ("2024-01-01", "2024-12-31")):
    fig.add_vrect(x0=x0, x1=x1, fillcolor="#888888", opacity=0.18, line_width=0)
fig.add_annotation(x="2016-07-01", y=1.04, text="2016<br>test", showarrow=False)
fig.add_annotation(x="2024-07-01", y=1.04, text="2024<br>test", showarrow=False)

fig.add_vline(x="2019-12-01", line_width=1.5, line_dash="dash", line_color="#555555")
fig.add_annotation(
    x="2019-12-01",
    y=0.45,
    text="cycle 25 begins<br>Dec 2019",
    showarrow=False,
    xanchor="left",
    xshift=6,
)

fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Effective area vs 1 May 2010",
    yaxis=dict(range=[0, 1.14], tickformat=".0%", tickfont=dict(size=22), title_font=dict(size=22), title_standoff=18, automargin=True),
    xaxis=dict(tickfont=dict(size=22), title_font=dict(size=22)),
    legend=dict(orientation="h", yanchor="top", y=-0.16, x=0, font=dict(size=21)),
    width=900,
    height=700,
    margin=dict(l=150, t=30),
    font=dict(size=22),
)
