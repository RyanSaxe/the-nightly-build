"""Rise in delay minutes by attribution, rail periods 4-6 of 2026-27 against 2025-26.

Data: ORR Table 3184, delay minutes by operator and cause (periodic), published
10 December 2026; 2026-27 provisional. Minutes are delay suffered by each
cohort's trains, summed over periods 4 to 6 (roughly late June to mid-September).

  Network Rail = NR On TOC (External, Network Management Other, Non Track Assets,
  Severe Weather, Track). Own trains = TOC On Self. Other operators = TOC On TOC.

Cohorts:
  Transferred May 2025 to May 2026: SWR, c2c, Greater Anglia, West Midlands Trains, GTR.
  Public before 2024: LNER, Northern, Southeastern, TransPennine Express.
  Private to Sep 2026: Avanti West Coast, CrossCountry, EMR, GWR, Chiltern.

Periods 4-6 totals, 2025-26 -> 2026-27:
  Transferred  NR 810,691 -> 1,242,186; self 295,316 -> 319,374; TOC 85,595 -> 108,158
  Public <2024 NR 642,402 -> 727,380;   self 279,349 -> 306,320; TOC 127,533 -> 157,050
  Private      NR 688,654 -> 888,451;   self 248,998 -> 339,911; TOC 123,470 -> 160,053
"""

import plotly.graph_objects as go

cohorts = [
    "<b>Private to Sep 2026</b><br>Avanti, XC, EMR,<br>GWR, Chiltern",
    "<b>Public before 2024</b><br>LNER, Northern,<br>SE, TPE",
    "<b>Transferred May 2025–<br>May 2026</b><br>SWR, c2c, GA,<br>WMT, GTR",
]
before = {
    "nr": [688_654, 642_402, 810_691],
    "self": [248_998, 279_349, 295_316],
    "toc": [123_470, 127_533, 85_595],
}
after = {
    "nr": [888_451, 727_380, 1_242_186],
    "self": [339_911, 306_320, 319_374],
    "toc": [160_053, 157_050, 108_158],
}
rise = {k: [(a - b) / 1000 for a, b in zip(after[k], before[k])] for k in before}
total = [sum(rise[k][i] for k in rise) for i in range(3)]
pct = [
    100 * sum(after[k][i] - before[k][i] for k in before) / sum(before[k][i] for k in before)
    for i in range(3)
]

names = {
    "nr": "Network Rail",
    "self": "Operator, own trains",
    "toc": "Another operator",
}
fig = go.Figure()
for k in ["nr", "self", "toc"]:
    share = [100 * r / t for r, t in zip(rise[k], total)]
    fig.add_trace(
        go.Bar(
            y=cohorts, x=rise[k], orientation="h", name=names[k],
            text=[f"{s:.0f}%" if s >= 8 else "" for s in share],
            textposition="inside", insidetextanchor="middle", textangle=0,
            textfont=dict(size=26),
        )
    )
for i in range(3):
    fig.add_annotation(
        x=total[i], y=cohorts[i], text=f"+{pct[i]:.0f}%<br>in all",
        showarrow=False, xanchor="left", xshift=10, font=dict(size=26),
    )
fig.update_layout(
    barmode="stack", font=dict(size=26),
    xaxis_title="Added delay minutes, thousands<br>(periods 4–6, 2026 vs 2025)",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, font=dict(size=26), traceorder="normal"),
    margin=dict(t=90, l=10, r=20, b=100),
    bargap=0.3,
)
fig.update_xaxes(range=[0, 580], dtick=200, tickfont=dict(size=26), title_font=dict(size=26))
fig.update_yaxes(tickfont=dict(size=24), automargin=True)
