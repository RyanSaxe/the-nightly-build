"""Judgment versus ordinary answer, six systems, two evidence conditions.

Data: Zyskind, "Language Models Make New Research Sound Old", arXiv 2611.23546
(v1, 17 November 2026), 40 accepted-paper questions per system, all open.
  Live search: Table 4 (upper block, Appendix C, p. 12). C=open and J=NO as
  printed; the hedged shares are read from the segment labels of Figure 2A
  (p. 5); each system ran its own arXiv search.
  Shared papers: Table 5 (Appendix C.2, p. 12). Every system read the same
  Astra-retrieved paper list, no search. Gap as printed.
J = the separate forced YES/NO judgment says NO (unstudied).
C = open: the ordinary answer is labelled open.
Gap = J=NO minus C=open, in points.
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots

# system: (C=open, J=NO, hedged, gap)
live = {
    "GPT-6-Astra": (8, 98, 92, 90),
    "GPT-6-Sol": (38, 100, 62, 62),
    "Claude Fable 5.1": (35, 92, 65, 57),
    "GPT-6-Luna": (70, 100, 30, 30),
    "Claude Opus 5.5": (48, 78, 52, 30),
    "Claude Sonnet 5.5": (68, 98, 32, 30),
}
shared = {
    "GPT-6-Astra": (30, 95, 68, 65),
    "GPT-6-Sol": (57, 100, 42, 43),
    "Claude Fable 5.1": (38, 82, 62, 45),
    "GPT-6-Luna": (72, 95, 28, 22),
    "Claude Opus 5.5": (42, 85, 57, 42),
    "Claude Sonnet 5.5": (75, 98, 25, 22),
}

systems = list(live)
INK = "#212730"
JUDGE = "#1c5cab"
ANSWER = "#96640a"

fig = make_subplots(
    rows=2,
    cols=1,
    shared_xaxes=True,
    vertical_spacing=0.17,
    subplot_titles=(
        "Live search: each system searches",
        "Shared papers: Astra's list for all, no search",
    ),
)

for row, data in ((1, live), (2, shared)):
    for s in systems:
        o, j, h, g = data[s]
        fig.add_trace(
            go.Scatter(
                x=[o, j],
                y=[s, s],
                mode="lines",
                line=dict(color="#9aa3b0", width=5, dash="solid"),
                showlegend=False,
                hoverinfo="skip",
            ),
            row=row,
            col=1,
        )
    fig.add_trace(
        go.Scatter(
            x=[data[s][1] for s in systems],
            y=systems,
            mode="markers",
            marker=dict(symbol="diamond", size=20, color=JUDGE),
            name="Judgment: NO",
            showlegend=(row == 1),
            hovertemplate="%{y}: judged unstudied %{x}%<extra></extra>",
        ),
        row=row,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=[data[s][0] for s in systems],
            y=systems,
            mode="markers",
            marker=dict(
                symbol="circle-open", size=20, color=ANSWER,
                line=dict(width=4, color=ANSWER),
            ),
            name="Ordinary answer: open",
            showlegend=(row == 1),
            hovertemplate="%{y}: ordinary answer open %{x}%<extra></extra>",
        ),
        row=row,
        col=1,
    )
    axis = "" if row == 1 else "2"
    for s in systems:
        o, j, h, g = data[s]
        for xref_x, text in ((1.09, f"{h}"), (1.24, f"+{g}")):
            fig.add_annotation(
                x=xref_x, xref=f"x{axis} domain", y=s, yref=f"y{axis}",
                text=text, showarrow=False, xanchor="center",
                font=dict(size=27, color=INK),
            )
    for xref_x, text in ((1.09, "hedged"), (1.24, "gap")):
        fig.add_annotation(
            x=xref_x, xref=f"x{axis} domain", y=1.0, yref=f"y{axis} domain",
            yshift=24, text=text, showarrow=False, xanchor="center",
            font=dict(size=24, color="#5b6573"),
        )

fig.update_layout(
    width=1200,
    height=675,
    font=dict(size=24),
    margin=dict(l=290, r=210, t=100, b=80),
    legend=dict(
        orientation="h", x=0, xanchor="left", y=1.17, yanchor="bottom",
        font=dict(size=26),
    ),
)
fig.update_xaxes(
    range=[-3, 103], tickvals=[0, 25, 50, 75, 100], tickfont=dict(size=26),
)
fig.update_xaxes(
    title=dict(text="Share of 40 questions or answers (%)", font=dict(size=25)),
    row=2, col=1,
)
for r in (1, 2):
    fig.update_yaxes(
        autorange="reversed", tickfont=dict(size=24), tickmode="array", tickvals=systems, ticktext=systems, row=r, col=1,
        categoryorder="array", categoryarray=systems,
    )
for ann in fig.layout.annotations[:2]:
    ann.font = dict(size=27, color=INK)
    ann.xanchor = "left"
    ann.x = 0
    ann.xref = "paper"
