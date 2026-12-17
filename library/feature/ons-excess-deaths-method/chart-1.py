"""Weekly excess deaths, England and Wales, weeks 13 to 20 of 2025, both models.

Data: ONS, Estimating excess deaths in the UK, methodology changes, December 2026,
dataset workbook estimatingexcessdeathsdec2026update.xlsx, Table_1, rows 3191-3198
(area "England, Wales and non-residents", all people). Excess is registered
deaths minus expected deaths, rounded to whole deaths.
"""

import plotly.graph_objects as go

weeks = ["13", "14", "15", "16", "17", "18", "19", "20"]
deaths = [11243, 11448, 11002, 9362, 9394, 12488, 9769, 11537]
expected_current = [10821.0, 10552.3, 11411.3, 11986.6, 12117.2, 10473.6, 11258.1, 11809.8]
expected_working_days = [11555.1, 11881.3, 12349.4, 10707.2, 10374.1, 11715.8, 10480.4, 11879.5]

excess_current = [round(d - e) for d, e in zip(deaths, expected_current)]
excess_working_days = [round(d - e) for d, e in zip(deaths, expected_working_days)]

labels = [
    "13",
    "14",
    "15",
    "16<br>Good Fri",
    "17<br>Easter Mon",
    "18",
    "19<br>Early May",
    "20",
]

fig = go.Figure()
positions = list(range(len(weeks)))
fig.add_trace(go.Bar(name="Current model", x=positions, y=excess_current))
fig.add_trace(go.Bar(name="Working Days model", x=positions, y=excess_working_days))
fig.update_layout(
    barmode="group",
    font=dict(size=22),
    legend=dict(font=dict(size=22), orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
    width=1000,
    height=560,
    margin=dict(t=60, l=140),
    xaxis=dict(tickmode="array", tickvals=positions, ticktext=labels, tickfont=dict(size=22)),
    yaxis=dict(range=[-3200, 2400], tickfont=dict(size=22), title=dict(text="Excess deaths", font=dict(size=22), standoff=24)),
)
fig.add_hline(y=0, line_width=1)
fig.add_annotation(
    x=6.5, y=-2500, showarrow=False,
    text="Weeks 13-20 total<br>Current: -4,187<br>Working Days: -4,700",
    align="left",
)
