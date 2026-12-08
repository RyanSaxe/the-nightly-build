"""New turbines by First_Year and sea area, with mean rating of new mainland turbines.

Data: EA-OWT figshare v7 (doi:10.6084/m9.figshare.31742200.v7), EA-OWT_2025.csv,
counted by First_Year. Taiwan is split from the file's "China" label by
coordinates (Country "China", Latitude < 25.0, Longitude >= 119.5). "Jiangsu" is
mainland turbines between 31.0 and 35.2 degrees N, a latitude-band proxy for the
province. The 2019 bar is the stock visible in the 2019 composite, not 2019
additions. 2025 covers January to September imagery.
"""

import plotly.graph_objects as go

labels = ["by 2019", "2020", "2021", "2022", "2023", "2024", "2025*"]
years = list(range(len(labels)))  # numeric positions, labelled below

mainland = [1658, 772, 2523, 972, 697, 450, 287]
jiangsu = [1182, 467, 1101, 25, 1, 0, 4]
taiwan = [22, 2, 28, 77, 149, 93, 79]
korea = [32, 0, 0, 0, 6, 14, 8]
japan = [2, 0, 0, 32, 9, 6, 1]

# Summed Cap_MW of new mainland turbines; two 2019 mainland records lack Cap_MW.
mainland_mw = [6561.9, 3854.0, 14143.1, 6674.5, 7175.9, 4483.3, 2853.8]
mainland_rated = [1656, 772, 2523, 972, 697, 450, 287]

rest_of_mainland = [m - j for m, j in zip(mainland, jiangsu)]
korea_japan = [k + p for k, p in zip(korea, japan)]
totals = [m + t + kj for m, t, kj in zip(mainland, taiwan, korea_japan)]
mean_mw = [mw / n for mw, n in zip(mainland_mw, mainland_rated)]

fig = go.Figure()
fig.add_trace(go.Bar(name="Jiangsu (31–35.2°N)", x=years, y=jiangsu))
fig.add_trace(go.Bar(name="Rest of mainland China", x=years, y=rest_of_mainland))
fig.add_trace(go.Bar(name="Taiwan", x=years, y=taiwan))
fig.add_trace(go.Bar(name="Korea and Japan", x=years, y=korea_japan))

for x, total, mw in zip(years, totals, mean_mw):
    fig.add_annotation(
        x=x,
        y=total,
        text=f"{mw:.1f} MW",
        showarrow=False,
        yshift=20,
        font=dict(size=26),
    )

fig.add_annotation(
    x=0.0,
    y=1.0,
    xref="paper",
    yref="paper",
    xanchor="left",
    yanchor="bottom",
    yshift=10,
    text="Above bars: mean rating, new mainland turbines",
    showarrow=False,
    font=dict(size=24),
)

fig.update_layout(
    barmode="stack",
    xaxis=dict(
        tickmode="array",
        tickvals=years,
        ticktext=labels,
        tickfont=dict(size=24),
        title=dict(text="First_Year (*January–September)", font=dict(size=26)),
    ),
    yaxis=dict(tickfont=dict(size=24), title=dict(text="Turbines first seen", font=dict(size=26))),
    font=dict(size=24),
    legend=dict(orientation="h", yanchor="top", y=-0.2, x=0, font=dict(size=24)),
    margin=dict(t=70, l=110, b=150),
    width=900,
    height=560,
)
