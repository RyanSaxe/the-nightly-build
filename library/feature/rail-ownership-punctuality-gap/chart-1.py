"""Late ratio between fixed operator groups, April-June 2022 to July-September 2026.

Data: ORR Table 3133 (Time to 3 by operator, weighted by recorded station stops),
published 10 December 2026; 2026-27 provisional. Groups are held fixed across all
quarters (the reconstruction of DfT's grouping that reproduces its circulated
80.4% / 67.8% for July-September 2026):

  Public ten: LNER, Northern Trains, Southeastern, TransPennine Express, South
  Western Railway, c2c, Greater Anglia, West Midlands Trains, Greater Thameslink
  Railway, Chiltern Railways.
  Private: Avanti West Coast, CrossCountry, East Midlands Railway, Great Western
  Railway, Grand Central, Hull Trains, Lumo (East Coast and West Coast), Heathrow
  Express.

Late ratio = (100 - private Time to 3) / (100 - public Time to 3).
Transfers: number of the seven dated transfers of the ten (TPE 28 May 2023,
SWR 25 May 2025, c2c 20 Jul 2025, Greater Anglia 12 Oct 2025, WMT 1 Feb 2026,
GTR 31 May 2026, Chiltern 20 Sep 2026) completed by the start of each quarter.
LNER, Northern and Southeastern are not counted.
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots

quarters = [
    "Apr-Jun 2022", "Jul-Sep 2022", "Oct-Dec 2022", "Jan-Mar 2023",
    "Apr-Jun 2023", "Jul-Sep 2023", "Oct-Dec 2023", "Jan-Mar 2024",
    "Apr-Jun 2024", "Jul-Sep 2024", "Oct-Dec 2024", "Jan-Mar 2025",
    "Apr-Jun 2025", "Jul-Sep 2025", "Oct-Dec 2025", "Jan-Mar 2026",
    "Apr-Jun 2026", "Jul-Sep 2026",
]
public_t3 = [88.4, 84.3, 79.3, 84.3, 86.8, 85.9, 80.0, 85.3, 86.3, 84.6, 79.5,
             85.2, 85.5, 83.8, 80.3, 85.5, 84.1, 80.4]
private_t3 = [81.2, 74.5, 72.1, 77.9, 76.3, 74.9, 69.0, 75.4, 77.4, 74.2, 70.2,
              78.4, 77.3, 73.7, 69.2, 78.3, 73.5, 67.8]
late_ratio = [1.62, 1.62, 1.35, 1.41, 1.79, 1.78, 1.55, 1.67, 1.65, 1.67, 1.46,
              1.46, 1.57, 1.62, 1.57, 1.49, 1.67, 1.64]
transfers_done = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 3, 4, 5, 6]

labels = [("Jul–Sep<br>" + q[-4:]) if q.startswith("Jul") else "" for q in quarters]
x = list(range(len(quarters)))
summer = [i for i, q in enumerate(quarters) if q.startswith("Jul")]

fig = make_subplots(
    rows=2, cols=1, shared_xaxes=True, row_heights=[0.7, 0.3],
    vertical_spacing=0.08,
)
fig.add_trace(
    go.Scatter(
        x=x, y=late_ratio, name="Late ratio (private ÷ public)",
        mode="lines+markers", line=dict(width=3), marker=dict(size=8),
        hovertext=quarters,
    ),
    row=1, col=1,
)
for i in summer:
    fig.add_annotation(
        x=i, y=late_ratio[i], xref="x", yref="y", text=f"{late_ratio[i]:.2f}",
        showarrow=False, yshift=24, font=dict(size=30),
    )
fig.add_hline(y=1.0, line=dict(dash="dot", width=1, color="#888"), row=1, col=1)
fig.add_annotation(
    x=0.2, y=1.04, xref="x", yref="y", text="1.0 = equally often late",
    showarrow=False, xanchor="left", yanchor="bottom", font=dict(size=24),
)
fig.add_trace(
    go.Bar(
        x=x, y=transfers_done, name="Transfers since Apr 2022",
        text=[str(v) if v else "" for v in transfers_done], textposition="outside",
        textfont=dict(size=24), cliponaxis=False,
    ),
    row=2, col=1,
)
fig.update_yaxes(title_text="Late ratio", range=[0.9, 2.0], row=1, col=1)
fig.update_yaxes(title_text="Transfers", range=[0, 8.5], dtick=2, row=2, col=1)
fig.update_xaxes(tickvals=x, ticktext=labels, row=2, col=1)
fig.update_xaxes(tickvals=x, ticktext=[""] * len(x), row=1, col=1)
fig.update_layout(
    font=dict(size=26),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, entrywidth=0),
    margin=dict(t=90, l=70, r=20, b=70),
    bargap=0.35,
    legend_font=dict(size=26),
)
fig.update_xaxes(tickfont=dict(size=26))
fig.update_yaxes(tickfont=dict(size=26), title_font=dict(size=26))
