"""Share of openai/math manuscripts counted as formalized, by release.

Data: each release's own CONTENTS.md, lean/formalization.yaml and lean/docs
pages, read at the twelve first-parent merge commits on main (github.com/openai/math)
and joined by the researcher's join.py (coverage_by_snapshot.csv). Release dates
follow the history.md headings; the 25 December batch merged on 26 December
(Pacific). The README's "~42%" line is quoted from README.md, which carries it
unchanged from 7 October to 31 December.
"""

import plotly.graph_objects as go

# date, manuscripts, catalogue (formalized main result), listed on a lean/docs scope page
rows = [
    ("2026-10-06", 722, 162, 330),
    ("2026-10-07", 719, 172, 339),
    ("2026-10-26", 721, 175, 343),
    ("2026-10-29", 721, 175, 343),
    ("2026-11-23", 722, 176, 344),
    ("2026-11-24", 730, 184, 352),
    ("2026-12-04", 736, 185, 358),
    ("2026-12-12", 748, 197, 370),
    ("2026-12-14", 752, 198, 374),
    ("2026-12-19", 756, 201, 378),
    ("2026-12-25", 764, 210, 386),
    ("2026-12-31", 821, 238, 415),
]
dates = [r[0] for r in rows]
catalogue = [100 * r[2] / r[1] for r in rows]
scope = [100 * r[3] / r[1] for r in rows]

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        name="Lean scope page lists the paper",
        x=dates,
        y=scope,
        mode="lines+markers",
    )
)
fig.add_trace(
    go.Scatter(
        name="README: “~42% top-line results formalized”",
        x=["2026-10-07", "2026-12-31"],
        y=[42, 42],
        mode="lines",
        line=dict(dash="dash", color="#6b6f76", width=2),
    )
)
fig.add_trace(
    go.Scatter(
        name="Catalogue lists a formalized main result",
        x=dates,
        y=catalogue,
        mode="lines+markers",
    )
)
def label(x, y, text, xanchor, yshift, size=27, color=None):
    fig.add_annotation(
        x=x, y=y, text=text, showarrow=False, xanchor=xanchor,
        yanchor="bottom" if yshift > 0 else "top", yshift=yshift,
        font=dict(size=size, color=color),
    )


# direct line labels (no legend), readable when the PNG is scaled to a phone
label("2026-11-10", scope[4], "Lean scope page lists the paper", "center", 14)
label("2026-11-10", 42, "README: “~42%”, unchanged from 7 Oct", "center", -10, color="#55595f")
label("2026-11-10", catalogue[4], "Catalogue lists a formalized main result", "center", 14)
# end values
label("2026-12-31", scope[-1], "415 of 821", "right", 14)
label("2026-12-31", catalogue[-1], "238 of 821", "right", 14)
fig.update_layout(
    showlegend=False,
    font=dict(size=26),
    yaxis=dict(title=dict(text="Share of manuscripts (%)", font=dict(size=24)), range=[0, 60], dtick=10, tickfont=dict(size=25)),
    xaxis=dict(title=dict(text="Release (history.md date)", font=dict(size=24)), tickformat="%-d %b", tickfont=dict(size=25), dtick=14 * 86400000, tick0="2026-10-06"),
    margin=dict(t=40, l=110, r=40, b=110),
)
