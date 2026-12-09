"""Chart 1: warmed-minus-control soil temperature by depth at SPRUCE.

Data: chart-1.csv, the output of the researcher's recompute (spruce.py) on the
SWEDDIE v1.0.0 Zenodo archive, doi:10.5281/zenodo.18237778, SPRUCE folder.
Method: control plots (no heating, no extra treatment) versus one warmed plot
per nominal level (eCO2 plots excluded); mean of the daily warmed-minus-control
temperature difference at each sensor depth (the `st` rows; `sm` rows are soil
moisture and are not drawn here).
"""

import pathlib

import pandas as pd
import plotly.graph_objects as go

data = pd.read_csv(pathlib.Path(__file__).with_name("chart-1.csv"))
data = data[data.kind == "st"]

fig = go.Figure()
for level in sorted(data.lvl.unique()):
    rows = data[data.lvl == level].sort_values("depth")
    fig.add_trace(
        go.Scatter(
            name=f"+{level:g} °C",
            x=rows["mean"],
            y=rows["depth"],
            mode="lines+markers",
        )
    )

# Thin vertical lines mark each plot's nominal target, in the plot's colour.
colorway = fig.layout.template.layout.colorway
for i, level in enumerate(sorted(data.lvl.unique())):
    fig.add_vline(
        x=float(level),
        line_width=1,
        line_dash="dot",
        line_color=colorway[i % len(colorway)],
        opacity=0.55,
    )

fig.update_yaxes(
    title_text="Soil depth (cm, linear scale)",
    autorange="reversed",
    range=[205, -5],
    tickvals=[0, 50, 100, 150, 200],
)
fig.update_xaxes(
    title_text="Warmed minus control soil temperature (°C)",
    range=[0, 9.5],
    dtick=1,
)
fig.update_layout(
    legend_title_text="Target:",
    legend=dict(orientation="h", y=1.06, x=0, font_size=40, title_font_size=40),
    font_size=40,
)
fig.update_xaxes(tickfont_size=36, title_font_size=40, automargin=True, title_standoff=18)
fig.update_yaxes(tickfont_size=36, title_font_size=40, automargin=True, title_standoff=18)
