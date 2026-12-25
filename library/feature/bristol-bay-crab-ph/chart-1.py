"""Modelled annual mean bottom pH in Bristol Bay, 1970-2023, against the levels
it is compared with, each labelled by kind.

Data: column "Bristol Bay mean" of data/pH_annual_values_2023.csv in the
Litzow et al. 2025 data and code archive (Zenodo, doi:10.5281/zenodo.14278330).
Monthly minima: the two lowest yearly minima in data/pH_monthly_values.csv of
the same archive (October 2018, 7.8205; September 2021, 7.8261). Model: Bering10K BESTNPZ hindcast,
total pH scale (Pilcher et al. 2025). Forcing changes from CORE to CFSR in 1995
(Pilcher et al. 2025). Statistical onset near pH 7.98: Litzow et al. 2025,
Fig. 2b. Lab treatment pH 7.80, free scale: Long et al. 2013.
"""

import plotly.graph_objects as go

annual = {
    1970: 7.9859, 1971: 7.9979, 1972: 7.9790, 1973: 8.0279, 1974: 8.0224,
    1975: 8.0351, 1976: 8.0342, 1977: 8.0421, 1978: 8.0215, 1979: 8.0214,
    1980: 8.0270, 1981: 8.0055, 1982: 8.0293, 1983: 8.0156, 1984: 8.0207,
    1985: 8.0250, 1986: 7.9991, 1987: 8.0096, 1988: 8.0213, 1989: 8.0170,
    1990: 8.0105, 1991: 8.0057, 1992: 8.0049, 1993: 7.9908, 1994: 8.0027,
    1995: 8.0013, 1996: 7.9783, 1997: 7.9981, 1998: 7.9837, 1999: 7.9812,
    2000: 7.9734, 2001: 7.9794, 2002: 7.9709, 2003: 7.9591, 2004: 7.9704,
    2005: 7.9663, 2006: 7.9589, 2007: 7.9423, 2008: 7.9383, 2009: 7.9407,
    2010: 7.9379, 2011: 7.9505, 2012: 7.9431, 2013: 7.9088, 2014: 7.9018,
    2015: 7.9373, 2016: 7.9371, 2017: 7.9543, 2018: 7.9080, 2019: 7.9071,
    2020: 7.9211, 2021: 7.9119, 2022: 7.8979, 2023: 7.8823,
}
monthly_minima = {2018.79: 7.821, 2021.71: 7.826}  # lowest month of 2018 and of 2021

INK = "#161d28"
SOFT = "#4e5866"
LINE = "#1c5cab"
ONSET = "#008a74"
LAB = "#a8332e"

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        x=list(annual),
        y=list(annual.values()),
        mode="lines+markers",
        line=dict(color=LINE, width=2.5),
        marker=dict(size=4, color=LINE, symbol="circle"),
        name="Model annual mean",
        showlegend=False,
    )
)
fig.add_trace(
    go.Scatter(
        x=list(monthly_minima),
        y=list(monthly_minima.values()),
        mode="markers",
        marker=dict(
            size=10, symbol="circle-open", color=LINE, line=dict(width=2.2)
        ),
        name="Model monthly minimum",
        showlegend=False,
    )
)

fig.add_hline(y=7.98, line=dict(color=ONSET, width=2, dash="dash"))
fig.add_hline(y=7.80, line=dict(color=LAB, width=2, dash="dot"))
fig.add_vline(x=1995, line=dict(color=SOFT, width=1.2, dash="dot"))

labels = [
    (1970.5, 7.974, "Statistical onset of crab effect, ~7.98", ONSET, "top"),
    (1970.5, 7.803, "Lab treatment, 7.80 (free scale)", LAB, "bottom"),
    (1997, 7.938, "Model annual mean", LINE, "top"),
    (2024.2, 7.836, "Model monthly<br>minima", LINE, "bottom"),
    (1995.6, 8.066, "Model forcing changes, 1995", SOFT, "top"),
]
for x, y, text, color, yanchor in labels:
    xanchor = "right" if x > 2020 else "left"
    fig.add_annotation(
        x=x, y=y, text=text, showarrow=False, xanchor=xanchor, yanchor=yanchor,
        font=dict(size=22, color=color), align=xanchor,
    )

fig.update_layout(
    width=900,
    height=600,
    margin=dict(l=90, r=25, t=20, b=75),
    xaxis=dict(title=dict(text="Year", font=dict(size=21)), range=[1969, 2024.5], dtick=10, tickfont=dict(size=20)),
    yaxis=dict(title=dict(text="Bottom pH", font=dict(size=21)), range=[7.77, 8.07], dtick=0.05, tickformat=".2f", tickfont=dict(size=20)),
    font=dict(size=21, color=INK),
)
