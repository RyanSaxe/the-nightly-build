# Monthly relative Nino-3.4 (ERSSTv6), Jan-Nov 2026, the monthly input whose
# 3-month mean is RONI, from
# https://www.cpc.ncep.noaa.gov/data/indices/Rnino34.ascii.txt (3 Dec 2026).
# December marks: value needed for an October-December RONI of 2.45 (rounds to
# CPC's +2.5 record line) and of 2.50, given Oct 2.29 and Nov 2.09:
# 3*2.45 - 2.29 - 2.09 = 2.97; 3*2.50 - 2.29 - 2.09 = 3.12.
# Highest month in the 1950-2026 file: Jan 1983, 2.50.
# Type is set large and marks are labelled directly (no legend) so the chart
# stays legible at phone width.
import plotly.graph_objects as go

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep",
          "Oct", "Nov", "Dec"]
vals = [-1.09, -0.69, -0.50, -0.13, 0.52, 1.07, 1.33, 1.67, 2.07, 2.29, 2.09]
oct_, nov = vals[9], vals[10]
need_round = round(3 * 2.45 - oct_ - nov, 2)
need_full = round(3 * 2.50 - oct_ - nov, 2)
assert (need_round, need_full) == (2.97, 3.12)

BIG = 36
fig = go.Figure()
fig.add_trace(go.Scatter(name="Relative Niño-3.4, 2026", x=months[:11], y=vals,
                         mode="lines+markers", line=dict(width=4),
                         marker=dict(size=12)))
fig.add_trace(go.Scatter(name="December needed", x=["Dec", "Dec"],
                         y=[need_round, need_full], mode="markers",
                         marker=dict(size=20, symbol="diamond-open",
                                     line=dict(width=3.5))))
fig.add_annotation(x="Dec", y=need_full, text=f"Dec {need_full:.2f} for 2.50",
                   showarrow=False, xanchor="right", xshift=-20, yshift=14,
                   font=dict(size=BIG))
fig.add_annotation(x="Dec", y=need_round, text=f"Dec {need_round:.2f} for 2.45",
                   showarrow=False, xanchor="right", xshift=-20, yshift=-14,
                   font=dict(size=BIG))
fig.add_annotation(x="Nov", y=nov, text="Nov 2.09", showarrow=False,
                   yanchor="top", yshift=-14, font=dict(size=BIG))
fig.add_hline(y=2.50, line=dict(dash="dot", width=2, color="#777777"))
fig.add_annotation(x="Jan", y=2.50, text="Highest month since 1950: 2.50",
                   showarrow=False, yanchor="bottom", xanchor="left",
                   font=dict(size=BIG))
fig.add_hline(y=0, line=dict(width=1.5, color="#444444"))
fig.update_xaxes(title=None, categoryorder="array", categoryarray=months,
                 tickvals=["Jan", "Mar", "May", "Jul", "Sep", "Nov"],
                 tickfont=dict(size=BIG))
fig.update_yaxes(title="Relative Niño-3.4 (°C)", range=[-1.3, 3.5],
                 dtick=1, tickfont=dict(size=BIG), title_font=dict(size=BIG))
fig.update_layout(showlegend=False, font=dict(size=BIG),
                  margin=dict(t=30, b=70, l=150, r=30))
