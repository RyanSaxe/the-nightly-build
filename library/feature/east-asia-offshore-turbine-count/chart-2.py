"""Mainland China offshore wind: EA-OWT turbines priced at their listed ratings
against the National Energy Administration's cumulative grid-connected capacity.

EA-OWT: cumulative Cap_MW of mainland turbines in each annual layer of figshare
v7 (Taiwan split out by coordinates: Country "China", Latitude < 25.0,
Longitude >= 119.5). The 2025 layer covers January to September imagery.

NEA, grid-connected capacity:
  end-2021 26.39 GW (Q1 2022 press conference)
  end-2022 30.38 GW, derived: 30.89 at end-March 2023 minus 0.51 added in Q1
  end-2023 37.34 GW, derived: 38.17 at end-June 2024 minus 0.83 added in H1
  end-2024 41.27 GW (NEA news item, 14 Nov 2025)
  end-Sep 2025 44.61 GW (NEA release, 31 Oct 2025)
"""

import plotly.graph_objects as go

labels = ["2019", "2020", "2021", "2022", "2023", "2024", "Sep 2025"]
# Numeric positions (years; September 2025 at 2024.75), labelled below.
ea_dates = [2019, 2020, 2021, 2022, 2023, 2024, 2024.75]
ea_mw = [6561.9, 10416.0, 24559.1, 31233.6, 38409.5, 42892.8, 45746.6]
ea_gw = [mw / 1000 for mw in ea_mw]

nea_stated_dates = [2021, 2024, 2024.75]
nea_stated_gw = [26.39, 41.27, 44.61]
nea_derived_dates = [2022, 2023]
nea_derived_gw = [30.89 - 0.51, 38.17 - 0.83]

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        name="EA-OWT turbines × rating",
        x=ea_dates,
        y=ea_gw,
        mode="lines+markers",
        line=dict(width=4),
        marker=dict(size=10),
    )
)
fig.add_trace(
    go.Scatter(
        name="NEA, stated",
        x=nea_stated_dates,
        y=nea_stated_gw,
        mode="markers",
        marker=dict(size=22, symbol="diamond"),
    )
)
fig.add_trace(
    go.Scatter(
        name="NEA, derived",
        x=nea_derived_dates,
        y=nea_derived_gw,
        mode="markers",
        marker=dict(size=22, symbol="diamond-open", line=dict(width=3)),
    )
)

ea_by_date = dict(zip(ea_dates, ea_gw))
for d, nea in zip(
    nea_stated_dates + nea_derived_dates, nea_stated_gw + nea_derived_gw
):
    gap = (ea_by_date[d] - nea) / nea * 100
    fig.add_annotation(
        x=d,
        y=min(ea_by_date[d], nea),
        text=f"{gap:+.1f}%",
        showarrow=False,
        yshift=-36,
        font=dict(size=26),
    )

fig.update_layout(
    xaxis=dict(
        tickmode="array",
        tickvals=ea_dates,
        ticktext=labels,
        tickfont=dict(size=24),
        title=dict(text="End of year", font=dict(size=26)),
    ),
    yaxis=dict(
        range=[0, 50],
        tickfont=dict(size=24),
        title=dict(text="Cumulative capacity, GW", font=dict(size=26)),
    ),
    font=dict(size=24),
    legend=dict(orientation="h", yanchor="top", y=-0.2, x=0, font=dict(size=24)),
    margin=dict(l=110, b=150),
    width=900,
    height=560,
)
