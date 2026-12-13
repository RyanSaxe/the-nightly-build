"""20-benchmark averages: Original, Anti-Hack, and Anti-Hack with WinoGrande and DROP left unzeroed.

Data: arXiv 2611.21315v1, Table 9 (p.18), L3 criterion. Each pair is (Anti-Hack, Original).
The third series is computed here: the same 20-entry equal-weight mean, with the
WinoGrande and DROP Anti-Hack entries set back to their Original values, since the
authors say matches on those two benchmarks are not evidence of leakage (v1
Appendix A for WinoGrande; the 3 Dec 2026 GitHub revision for DROP).
"""

import plotly.graph_objects as go

MODELS = ["DeepSeek-V4-Flash", "Hy3-preview", "MiMo-V2.5", "ERNIE-5.5-Flash"]

# benchmark: [(anti_hack, original) for DeepSeek, Hy3, MiMo, ERNIE]
TABLE_9 = {
    "TriviaQA": [(85.72, 85.97), (85.51, 85.59), (84.00, 84.30), (88.90, 88.92)],
    "HellaSwag": [(94.97, 94.97), (95.92, 95.92), (94.16, 94.16), (97.49, 97.49)],
    "ARC-Challenge": [(96.16, 96.16), (96.50, 96.50), (95.65, 95.65), (95.31, 98.04)],
    "ARC-Easy": [(99.12, 99.12), (99.03, 99.03), (98.61, 98.61), (99.07, 99.12)],
    "OpenBookQA": [(95.80, 95.80), (94.80, 94.80), (88.40, 88.40), (14.20, 98.60)],
    "PIQA": [(95.32, 95.32), (95.32, 95.32), (93.31, 93.31), (96.19, 96.19)],
    "WinoGrande": [(73.80, 83.98), (72.45, 82.16), (72.22, 83.74), (74.59, 87.21)],
    "MMLU-Pro": [(59.93, 59.93), (72.37, 72.37), (78.32, 78.32), (75.00, 75.35)],
    "MMLU": [(81.05, 81.10), (84.06, 84.15), (84.21, 84.70), (80.57, 86.94)],
    "BBH": [(84.44, 88.16), (70.97, 71.57), (87.99, 88.62), (85.67, 87.53)],
    "DROP": [(68.65, 70.06), (67.28, 68.41), (67.62, 68.88), (67.31, 68.74)],
    "AGIEval (EN)": [(75.23, 77.15), (74.09, 75.65), (72.85, 73.73), (75.65, 79.36)],
    "HumanEval": [(67.84, 76.37), (82.62, 88.72), (25.76, 98.78), (3.66, 100.00)],
    "HumanEval+": [(68.29, 70.73), (75.30, 77.74), (76.68, 84.60), (78.66, 84.76)],
    "MBPP": [(72.20, 72.20), (75.40, 75.40), (77.00, 77.40), (83.60, 92.60)],
    "MBPP+": [(68.52, 68.78), (74.87, 74.87), (71.96, 72.22), (74.60, 81.75)],
    "GSM8K": [(83.62, 84.15), (80.97, 85.29), (68.84, 71.72), (17.21, 91.21)],
    "MATH-500": [(56.40, 56.40), (69.20, 69.20), (61.80, 61.80), (74.60, 74.60)],
    "GPQA-Main": [(50.89, 50.89), (47.54, 47.54), (50.89, 50.89), (32.81, 59.15)],
    "SuperGPQA": [(51.69, 51.69), (56.86, 56.86), (50.38, 50.38), (55.88, 55.88)],
}
DISCOUNTED = {"WinoGrande", "DROP"}
assert len(TABLE_9) == 20


def mean(values):
    return sum(values) / len(values)


original = [mean([row[m][1] for row in TABLE_9.values()]) for m in range(4)]
anti_hack = [mean([row[m][0] for row in TABLE_9.values()]) for m in range(4)]
unzeroed = [
    mean([row[m][1] if name in DISCOUNTED else row[m][0] for name, row in TABLE_9.items()])
    for m in range(4)
]

# Paper's reported averages (Sec. 3.2, Table 9 "Overall avg"): checked against the
# recomputed means, and used for the printed labels so they match the paper's rounding.
REPORTED_ORIGINAL = [77.95, 79.86, 80.01, 85.17]
REPORTED_ANTI_HACK = [76.48, 78.55, 75.03, 68.55]
for got, want in zip(original, REPORTED_ORIGINAL, strict=True):
    assert abs(got - want) < 0.01, (got, want)
for got, want in zip(anti_hack, REPORTED_ANTI_HACK, strict=True):
    assert abs(got - want) < 0.01, (got, want)

# Top to bottom by Original average, highest first.
order = sorted(range(4), key=lambda m: original[m])
labels = [MODELS[m] for m in order]

INK = "#1f2733"
MUTED = "#68727f"
C_ORIG = "#1c5cab"
C_AH = "#a8332e"
C_UNZ = "#96640a"

fig = go.Figure()
for m in order:
    fig.add_trace(
        go.Scatter(
            x=[anti_hack[m], original[m]],
            y=[MODELS[m], MODELS[m]],
            mode="lines",
            line={"color": "#c3cad3", "width": 6, "dash": "solid"},
            showlegend=False,
            hoverinfo="skip",
        )
    )
fig.add_trace(
    go.Scatter(
        name="Original",
        x=[original[m] for m in order],
        y=labels,
        mode="markers+text",
        marker={"symbol": "circle", "size": 32, "color": C_ORIG},
        text=[f"{REPORTED_ORIGINAL[m]:.2f}" for m in order],
        textposition="middle right",
        textfont={"size": 32, "color": C_ORIG},
    )
)
fig.add_trace(
    go.Scatter(
        name="Anti-Hack, as reported",
        x=[anti_hack[m] for m in order],
        y=labels,
        mode="markers+text",
        marker={"symbol": "square", "size": 28, "color": C_AH},
        text=[f"{REPORTED_ANTI_HACK[m]:.2f}" for m in order],
        textposition="middle left",
        textfont={"size": 32, "color": C_AH},
    )
)
fig.add_trace(
    go.Scatter(
        name="Anti-Hack, WinoGrande and DROP not zeroed",
        x=[unzeroed[m] for m in order],
        y=labels,
        mode="markers",
        marker={
            "symbol": "diamond-open",
            "size": 32,
            "color": C_UNZ,
            "line": {"width": 4, "color": C_UNZ},
        },
    )
)
fig.update_layout(
    font={"size": 32, "color": INK},
    legend={
        "orientation": "h",
        "yanchor": "bottom",
        "y": 1.03,
        "x": 0,
        "xanchor": "left",
        "font": {"size": 30, "color": INK},
    },
    margin={"t": 170, "r": 40, "b": 110, "l": 330},
    xaxis={
        "title": {"text": "Average score over 20 benchmarks (%)", "font": {"size": 32, "color": MUTED}},
        "range": [63, 91],
        "dtick": 5,
        "tickfont": {"size": 30, "color": MUTED},
    },
    yaxis={"tickfont": {"size": 32, "color": INK}},
)
