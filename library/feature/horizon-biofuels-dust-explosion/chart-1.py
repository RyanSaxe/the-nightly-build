"""Fig. 3: required vent area against the pressure the tower could withstand.

Source: U.S. Chemical Safety and Hazard Investigation Board, Report No.
2025-02-I-NE, Appendix F (pp. 116-121). Every input is the CSB's: tower
13.4 x 18.3 x 33.7 m (V = 8,263.9 m^3), Pstat = 0.015 barg, KSt = 100 bar-m/s,
Pmax = 7.5 bar, L/D = 2.2, Pinitial = 0. The equations are NFPA 68 (2023)
Eq. 8.2.1.1, Eq. 8.2.2.3 and the x1.7 building factor (Eq. 8.2.4.7) as
printed in the CSB report. The CSB computed only Pred = 0.3 and 1.0 barg
(83.8 and 40.2 m^2). The curve between and beyond those points is this
paper's arithmetic with the CSB's inputs, not a CSB result. It starts at the
CSB's weakest assumption (0.3 barg) and runs only toward stronger towers,
stopping at 2 barg; the CSB assumed 0.3 to 1.0 barg for the concrete tower.
NFPA 68's applicability limits above 1 barg were not checked. With L/D = 2.2
as printed, the curve gives 84.6 and 40.4 m^2 at the CSB's two points (the CSB
prints 83.8 and 40.2, which an unrounded L/D of about 2.18 reproduces).
"""

import math

import plotly.graph_objects as go

V = 13.4 * 18.3 * 33.7
P_STAT = 0.015
K_ST = 100.0
P_MAX = 7.5
L_OVER_D = 2.2
ROOF_PANELS_M2 = 16.0


def required_area(p_red: float) -> float:
    av0 = 1e-4 * (1 + 1.54 * P_STAT ** (4 / 3)) * K_ST * V**0.75 * math.sqrt(P_MAX / p_red - 1)
    av1 = av0 * (1 + 0.6 * (L_OVER_D - 2) ** 0.75 * math.exp(-0.95 * p_red**2))
    return 1.7 * av1


p_red = [round(0.3 + 0.02 * i, 2) for i in range(86)]
area = [required_area(p) for p in p_red]

fig = go.Figure()
fig.add_vrect(
    x0=0.3,
    x1=1.0,
    fillcolor="rgba(120,120,120,0.12)",
    line_width=0,
    annotation_text="CSB's assumed range",
    annotation_position="top left",
    annotation_font_size=20,
)
fig.add_trace(go.Scatter(name="Required vent area", x=p_red, y=area, mode="lines"))
fig.add_trace(
    go.Scatter(
        name="CSB's results",
        x=[0.3, 1.0],
        y=[83.8, 40.2],
        mode="markers+text",
        text=["CSB: 83.8 m²", "CSB: 40.2 m²"],
        textposition="top right",
        textfont={"size": 20},
        marker={"size": 13},
    )
)
fig.add_trace(
    go.Scatter(
        name="Roof panels",
        x=[0.3, 2.0],
        y=[ROOF_PANELS_M2, ROOF_PANELS_M2],
        mode="lines",
    )
)
fig.add_annotation(
    x=1.98, y=ROOF_PANELS_M2, text="Roof panels present: 16 m²", showarrow=False,
    xanchor="right", yanchor="top", yshift=-4, font={"size": 20},
)
fig.add_annotation(
    x=1.98, y=required_area(1.75), text="Required area", showarrow=False,
    xanchor="right", yanchor="bottom", yshift=8, font={"size": 20},
)
fig.update_layout(
    showlegend=False,
    xaxis_title="Pressure the tower could withstand, Pred (bar gauge)",
    yaxis_title="Vent area (m²)",
    xaxis={"range": [0.18, 2.05], "tick0": 0.25, "dtick": 0.25, "tickfont": {"size": 20}, "title": {"font": {"size": 21}}},
    yaxis={"range": [0, 100], "dtick": 20, "tickfont": {"size": 20}, "title": {"font": {"size": 21}}},
)
