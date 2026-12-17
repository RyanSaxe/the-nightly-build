"""Monthly revision to UK expected deaths, 2022 to 2025.

Data: ONS, Estimating excess deaths in the UK, methodology changes, December 2026,
dataset workbook estimatingexcessdeathsdec2026update.xlsx, Table_2, column L
("Difference in expected deaths estimate" = current minus Working Days expected),
United Kingdom, all people, rows 7-30 (2022-2023) and 655-678 (2024-2025).
A positive bar means the Working Days model expects fewer deaths, so it finds
more excess. Values rounded to whole deaths.
"""

import plotly.graph_objects as go

diff = {
    2022: [40.2, 143.4, -487.9, 464.9, -2079.7, 3987.3, -83.1, 72.1, 2287.7, -83.8, 79.1, -34.1],
    2023: [-37.3, 20.9, -350.6, 358.6, 2967.5, -815.4, -242.5, 44.8, -665.6, -180.1, -97.4, -416.7],
    2024: [-90, -59, 2440, -2407, -457, -1020, -314, -243, -668, -149, -417, -34],
    2025: [-129, -220, -987, 694, -282, -1018, 85, -383, -355, 234, -701, 410],
}
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

x = [f"{m} {y}" for y in diff for m in months]
y = [round(v) for year in diff.values() for v in year]

fig = go.Figure()
fig.add_trace(go.Bar(x=x, y=y, name="Current minus Working Days expected deaths", showlegend=False))
fig.add_hline(y=0, line_width=1)
notes = [
    ("Jun 2022", 3987, "Jun 2022: +3,987<br>Platinum Jubilee"),
    ("Sep 2022", 2288, "Sep 2022: +2,288<br>Queen's funeral"),
    ("May 2023", 2968, "May 2023: +2,968<br>Coronation"),
    ("Mar 2024", 2440, "Mar 2024: +2,440<br>Easter in March"),
    ("May 2022", -2080, "May 2022: -2,080<br>Spring holiday moved to June"),
]
for xm, ym, text in notes:
    fig.add_annotation(x=xm, y=ym, text=text, showarrow=True, arrowhead=0,
                       ax=40 if xm == "Sep 2022" else 0, ay=-34 if ym > 0 else 34, align="center")
fig.update_layout(
    xaxis_title=dict(text="Month of registration", font=dict(size=19)),
    font=dict(size=19),
    xaxis=dict(tickmode="array", tickvals=[f"Jan {y}" for y in diff] + [f"Jul {y}" for y in diff],
               ticktext=[f"Jan {y}" for y in diff] + ["Jul"] * 4, tickfont=dict(size=19)),
    yaxis=dict(range=[-3200, 5000], tickfont=dict(size=19), title=dict(text="Current minus Working Days", font=dict(size=19), standoff=24)),
    width=1100,
    height=580,
    margin=dict(t=30, l=140),
)
