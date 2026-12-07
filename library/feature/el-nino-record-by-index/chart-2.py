# Annual mean of ONI minus RONI (ERSSTv6), 1950-2026: the part of the ONI
# that RONI treats as background tropical warming. Mean of the 12
# overlapping 3-month seasons per year (2026: 10 seasons, through SON).
# Computed from https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt and
# https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt (3 Dec 2026).
# Type is set large so the chart stays legible at phone width.
import plotly.graph_objects as go

gap = [-0.20, -0.20, -0.05, -0.11, -0.25, -0.30, -0.36, -0.13, -0.06, -0.07,
       -0.08, -0.06, -0.03, 0.03, -0.10, -0.23, -0.14, -0.23, -0.17, 0.08,
       -0.08, -0.35, -0.20, 0.03, -0.23, -0.32, -0.32, -0.15, -0.11, -0.00,
       0.04, -0.07, -0.16, 0.03, -0.01, -0.11, -0.09, 0.07, 0.28, 0.00,
       -0.02, -0.24, -0.37, -0.28, -0.24, -0.03, -0.03, -0.07, 0.23, -0.01,
       -0.00, 0.00, -0.04, 0.09, -0.03, 0.03, 0.00, -0.00, -0.01, 0.08,
       0.16, 0.02, 0.06, 0.15, 0.17, 0.20, 0.46, 0.41, 0.25, 0.35,
       0.48, 0.31, 0.29, 0.45, 0.64, 0.44, 0.50]
years = list(range(1950, 2027))
assert len(gap) == len(years)

BIG = 36
colors = ["#b5523b" if g > 0 else "#4f7ea8" for g in gap]
fig = go.Figure(go.Bar(x=years, y=gap, marker_color=colors,
                       name="ONI − RONI", showlegend=False))
fig.add_hline(y=0, line=dict(width=1.5, color="#444444"))
fig.add_annotation(x=2026, y=0.50, text="2026: +0.50", showarrow=True,
                   arrowwidth=2, ax=-260, ay=-105, font=dict(size=BIG))
fig.add_annotation(x=1992, y=-0.37, text="1992: −0.37", showarrow=True,
                   arrowwidth=2, ax=150, ay=0, font=dict(size=BIG))
fig.update_xaxes(title=None, dtick=20, tickfont=dict(size=BIG))
fig.update_yaxes(title="ONI − RONI (°C)", range=[-0.45, 0.82],
                 tickvals=[-0.3, 0, 0.3, 0.6], tickfont=dict(size=BIG),
                 title_font=dict(size=BIG))
fig.update_layout(font=dict(size=BIG), bargap=0.15,
                  margin=dict(t=30, b=70, l=150, r=30))
