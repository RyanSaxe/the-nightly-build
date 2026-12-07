# Event peaks of the strongest El Niños since 1950 on CPC's two indices.
# Peak = highest 3-month value from May of the onset year to April of the
# next (2026: through September-November only). ERSSTv6 values computed
# from https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt and
# https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt (both updated
# 3 Dec 2026). The 2015-16 ERSSTv5 ONI peak (2.8, NDJ 2015) is from CPC's
# superseded ONI v5 table.
# Type is set large and series are labelled directly (no legend) so the
# chart stays legible at phone width, where the 1200 px export shows at
# about a quarter of its size.
import plotly.graph_objects as go

events = ["1957–58", "1965–66", "1972–73", "1982–83", "1991–92",
          "1997–98", "2009–10", "2015–16", "2023–24", "2026"]
oni = [1.69, 1.82, 1.84, 2.14, 1.54, 2.37, 1.50, 2.59, 1.99, 2.73]
roni = [1.89, 1.99, 1.97, 2.40, 2.12, 2.28, 1.50, 2.25, 1.42, 2.15]
# Row positions: earliest event at the top.
rows = list(range(len(events), 0, -1))
pos = dict(zip(events, rows))

BIG = 36
fig = go.Figure()
for r, a, b in zip(rows, oni, roni):
    fig.add_trace(go.Scatter(x=[a, b], y=[r, r], mode="lines",
                             line=dict(color="#b8b2a6", width=4, dash="solid"),
                             showlegend=False, hoverinfo="skip"))
fig.add_trace(go.Scatter(name="ONI", x=oni, y=rows, mode="markers",
                         marker=dict(size=20, symbol="circle")))
fig.add_trace(go.Scatter(name="RONI", x=roni, y=rows, mode="markers",
                         marker=dict(size=20, symbol="diamond")))
fig.add_trace(go.Scatter(name="ONI on ERSSTv5", x=[2.8], y=[pos["2015–16"]],
                         mode="markers",
                         marker=dict(size=20, symbol="circle-open",
                                     line=dict(width=3.5), color="#555555")))
fig.add_vline(x=2.5, line=dict(dash="dot", width=2, color="#777777"))
fig.add_annotation(x=2.5, y=len(events) + 0.75, text="CPC record line, RONI +2.5",
                   showarrow=False, xanchor="right", xshift=-6,
                   font=dict(size=BIG))
# Direct series labels on the first row.
fig.add_annotation(x=1.69, y=pos["1957–58"], text="ONI", showarrow=False,
                   xanchor="right", xshift=-16, font=dict(size=BIG))
fig.add_annotation(x=1.89, y=pos["1957–58"], text="RONI", showarrow=False,
                   xanchor="left", xshift=16, font=dict(size=BIG))
fig.add_annotation(x=2.8, y=pos["2015–16"], text="ERSSTv5", showarrow=False,
                   xanchor="left", xshift=16, font=dict(size=BIG))
fig.add_annotation(x=2.73, y=pos["2026"], text="1st on ONI", showarrow=False,
                   xanchor="left", xshift=16, font=dict(size=BIG))
fig.add_annotation(x=2.15, y=pos["2026"], text="4th on RONI", showarrow=False,
                   xanchor="right", xshift=-16, font=dict(size=BIG))
fig.update_yaxes(tickvals=rows, ticktext=events, range=[0.4, len(events) + 1.2],
                 title=None, showgrid=False, tickfont=dict(size=BIG))
fig.update_xaxes(title="Peak 3-month index (°C)", range=[1.3, 3.25], dtick=0.5,
                 tickfont=dict(size=BIG), title_font=dict(size=BIG))
fig.update_layout(showlegend=False, font=dict(size=BIG),
                  margin=dict(t=20, b=110, l=170, r=20))
