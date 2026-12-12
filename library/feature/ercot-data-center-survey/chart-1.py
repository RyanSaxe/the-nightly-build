# Gross peak demand reported in ERCOT's data-center RFI, by year, against
# utility-reported data-center load and ERCOT's record hourly peak.
#
# Survey bars: ERCOT, Data Center State and Community Impact Report 2026,
#   Fig B.1.1 p33 (RFI question B-1c summed; 425 of 429 facilities; GW;
#   non-coincident sums of each facility's own peak).
# Utility line: ERCOT Preliminary Long-Term Load Forecast 2026-2032, PUCT
#   Project 58777 Item 38, Attachment A slide 3 (2026 TSP RFI, Large +
#   Medium data-center load; MW converted to GW).
# Record: ERCOT Monthly Operational Overview (July 2026), slide 2:
#   91,134 MW, hour ending 18, 22 July 2026 ("unofficial").
import plotly.graph_objects as go

years = ["2027", "2028", "2029", "2030", "2031", "2032"]
large = [22.5, 76.7, 114.7, 142.4, 157.5, 172.0]
medium = [3.3, 8.3, 11.0, 12.1, 12.4, 12.4]
survey_total = [25.8, 85.0, 125.7, 154.5, 169.9, 184.3]  # report's printed totals
utility_mw = [43241, 105539, 156216, 194136, 219022, 235888]
utility = [mw / 1000 for mw in utility_mw]
record_gw = 91.134

fig = go.Figure()
fig.add_trace(
    go.Bar(name="Survey, Large (75 MW+)", x=years, y=large)
)
fig.add_trace(
    go.Bar(name="Survey, Medium (25-75 MW)", x=years, y=medium)
)
fig.add_trace(
    go.Scatter(
        name="Utility-reported data-center load, April",
        x=years,
        y=utility,
        mode="lines+markers",
    )
)
fig.add_trace(
    go.Scatter(
        name="Record hourly peak, 91.1 GW",
        x=years,
        y=[record_gw] * len(years),
        mode="lines",
        line=dict(dash="dash", width=3, color="#3a3a3a"),
    )
)
# Totals sit inside the top of each bar so they clear the record and utility lines.
for x, total in zip(years, survey_total):
    fig.add_annotation(
        x=x, y=total, text=f"<b>{total:.1f}</b>", showarrow=False,
        yanchor="top", yshift=-6, font=dict(size=24, color="white"),
    )
fig.update_layout(
    barmode="stack",
    font=dict(size=24),
    yaxis=dict(
        title=dict(text="GW, sum of each facility's own peak", font=dict(size=24)),
        tickfont=dict(size=24), range=[0, 250], dtick=50,
    ),
    xaxis=dict(tickfont=dict(size=24)),
    legend=dict(
        traceorder="normal", orientation="h", yanchor="bottom", y=1.02,
        xanchor="left", x=0, font=dict(size=24),
    ),
    width=900,
    height=820,
    margin=dict(t=170, l=110, r=30, b=60),
)
