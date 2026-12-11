"""Make the notebook banners and concept diagrams in images/.

Run with:  uv run python scripts/make_artwork.py

Everything here is drawn with Plotly itself (shapes, text, and a few traces),
so the course art is made with the same tool the course teaches.
"""

from pathlib import Path

import numpy as np
import plotly.express as px
import plotly.graph_objects as go

IMAGES = Path(__file__).resolve().parent.parent / "images"
IMAGES.mkdir(exist_ok=True)

FONT = "Segoe UI, Helvetica Neue, Arial, sans-serif"
INK = "#1f1d2b"
MUTED = "#6b6880"
LIGHT_GRAY = "#d9d7e0"
VIRIDIS = px.colors.sequential.Viridis
INFERNO = px.colors.sequential.Inferno


def save(fig, name, width, height):
    fig.write_image(IMAGES / f"{name}.png", width=width, height=height, scale=2)
    print("saved", name)


def blank(bg="white"):
    """An empty canvas from 0 to 100 on both axes with nothing drawn."""
    fig = go.Figure()
    fig.update_layout(
        paper_bgcolor=bg,
        plot_bgcolor=bg,
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
        font=dict(family=FONT, color=INK),
        xaxis=dict(range=[0, 100], visible=False, fixedrange=True),
        yaxis=dict(range=[0, 100], visible=False, fixedrange=True),
    )
    return fig


def box(fig, x0, y0, x1, y1, fill, line="rgba(0,0,0,0)", radius_note=None):
    fig.add_shape(type="rect", x0=x0, y0=y0, x1=x1, y1=y1, fillcolor=fill, line=dict(color=line, width=2), layer="below")


def text(fig, x, y, t, size=16, color=INK, anchor="center", bold=False, yanchor="middle"):
    if bold:
        t = f"<b>{t}</b>"
    fig.add_annotation(x=x, y=y, text=t, showarrow=False, xanchor=anchor, yanchor=yanchor,
                       font=dict(size=size, color=color, family=FONT), align=anchor if anchor != "center" else "center")


def arrow(fig, x0, y0, x1, y1, color=MUTED):
    fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y", text="",
                       showarrow=True, arrowhead=2, arrowsize=1.2, arrowwidth=2.5, arrowcolor=color)


# ---------------------------------------------------------------------------
# Banners: one consistent design, a different little chart motif on the right
# ---------------------------------------------------------------------------
BANNER_BG = "#100c22"
banners = [
    ("101", "Introduction to Plotly Express", "History, popularity, and your first 10 charts", "100 LEVEL  |  FUNDAMENTALS", "bars"),
    ("102", "Data Visualization Best Practices", "10 rules, each with a bad chart and a good chart", "100 LEVEL  |  FUNDAMENTALS", "highlight"),
    ("103", "Effective AI Prompting", "Vague prompts vs effective prompts for 10 chart types", "100 LEVEL  |  FUNDAMENTALS", "lines"),
    ("201", "Advanced Charts", "10 charts that upgrade the basics and earn some cred", "200 LEVEL  |  ADVANCED", "bubbles"),
    ("202", "Using Color Intentionally", "10 before and after makeovers, all about color", "200 LEVEL  |  ADVANCED", "stripes"),
]

rng = np.random.default_rng(7)
for number, title, subtitle, level, motif in banners:
    fig = blank(BANNER_BG)

    # Left side: the words
    text(fig, 5, 84, "DATA VIZ WITH AI + PLOTLY EXPRESS", size=17, color=INFERNO[7], anchor="left", bold=True)
    text(fig, 5, 57, number, size=74, color="white", anchor="left", bold=True)
    text(fig, 17, 62, title, size=36, color="white", anchor="left", bold=True)
    text(fig, 17, 47, subtitle, size=19, color="#b9b4d0", anchor="left")
    box(fig, 5, 15, 24, 27, "rgba(252,165,10,0.12)", line=INFERNO[7])
    text(fig, 14.5, 21, level, size=14, color=INFERNO[7], bold=True)

    # Right side: a small chart motif drawn in the course palettes
    x0, x1, y0, y1 = 68, 96, 12, 88
    if motif == "bars":
        heights = [22, 34, 30, 48, 58, 70, 76]
        colors = px.colors.sample_colorscale("Viridis", np.linspace(0.05, 1, len(heights)))
        for i, (h, c) in enumerate(zip(heights, colors)):
            left = x0 + i * 4.1
            box(fig, left, y0, left + 3.2, y0 + h, c)
    elif motif == "highlight":
        xs = np.linspace(x0 + 1, x1 - 1, 9)
        for line_i in range(5):
            ys = 35 + line_i * 7 + rng.normal(0, 3, len(xs))
            fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", line=dict(color="#4a4566", width=3)))
        hero = np.linspace(22, 82, len(xs)) + rng.normal(0, 2, len(xs))
        fig.add_trace(go.Scatter(x=xs, y=hero, mode="lines+markers", line=dict(color=INFERNO[7], width=6),
                                 marker=dict(size=[0] * 8 + [16], color=INFERNO[7])))
    elif motif == "lines":
        # Chat bubbles turning into a chart
        box(fig, x0, 62, x0 + 15, 84, "#2b2546")
        for k in range(3):
            box(fig, x0 + 2, 79 - k * 6, x0 + 13 - k * 3, 76.5 - k * 6, "#6b6399")
        arrow(fig, x0 + 15.5, 70, x0 + 19.5, 60, color=INFERNO[7])
        xs = np.linspace(x0 + 9, x1, 12)
        ys = 20 + 30 * (np.linspace(0, 1, 12) ** 1.4) + rng.normal(0, 2, 12)
        fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", fill="tozeroy", line=dict(color=VIRIDIS[6], width=4),
                                 fillcolor="rgba(53,183,121,0.25)"))
    elif motif == "bubbles":
        n = 22
        bx = rng.uniform(x0, x1, n)
        by = 15 + (bx - x0) * 2.2 + rng.normal(0, 9, n)
        sizes = rng.uniform(12, 55, n)
        colors = px.colors.sample_colorscale("Inferno", rng.uniform(0.35, 0.95, n))
        fig.add_trace(go.Scatter(x=bx, y=by, mode="markers", marker=dict(size=sizes, color=colors, opacity=0.85,
                                                                         line=dict(color=BANNER_BG, width=2))))
    elif motif == "stripes":
        n = 28
        values = np.linspace(0, 1, n) + rng.normal(0, 0.12, n)
        values = (values - values.min()) / (values.max() - values.min())
        colors = px.colors.sample_colorscale("Inferno", 0.1 + 0.85 * values)
        width = (x1 - x0 + 4) / n
        for i, c in enumerate(colors):
            box(fig, x0 - 4 + i * width, y0, x0 - 4 + (i + 1) * width, y1, c)

    save(fig, f"{number}_01_banner", 1600, 400)


# The course banner for the README, same design family as the notebook banners
fig = blank(BANNER_BG)
text(fig, 5, 80, "A FREE, AI FIRST COURSE", size=17, color=INFERNO[7], anchor="left", bold=True)
text(fig, 5, 58, "Data Viz with AI + Plotly Express", size=44, color="white", anchor="left", bold=True)
text(fig, 5, 38, "Better charts, better prompts, no Python required", size=21, color="#b9b4d0", anchor="left")
text(fig, 5, 18, "101  |  102  |  103  |  201  |  202", size=16, color=INFERNO[7], anchor="left", bold=True)
heights = [18, 30, 26, 42, 38, 56, 64, 72]
colors = px.colors.sample_colorscale("Viridis", np.linspace(0.05, 1, len(heights)))
for i, (h, c) in enumerate(zip(heights, colors)):
    left = 64 + i * 4.0
    box(fig, left, 12, left + 3.1, 12 + h, c)
fig.add_trace(go.Scatter(x=[65.5 + i * 4.0 for i in range(len(heights))], y=[16 + h for h in heights],
                         mode="lines+markers", line=dict(color=INFERNO[7], width=4), marker=dict(size=10, color=INFERNO[7])))
save(fig, "readme_01_course_banner", 1600, 400)


# ---------------------------------------------------------------------------
# 101: a timeline of Python data viz libraries
# ---------------------------------------------------------------------------
events = [
    (2003, "Matplotlib", "John Hunter starts it to\nreplace MATLAB plots"),
    (2012, "Plotly founded", "a startup in Montreal"),
    (2013, "plotly.py, seaborn, Bokeh", "three new libraries\nin one busy year"),
    (2015, "plotly.js goes open source", "free under the MIT license"),
    (2016, "Altair", "charts from a grammar\nof graphics (Vega-Lite)"),
    (2017, "Dash", "Plotly charts become\nweb apps"),
    (2019, "Plotly Express", "one line of code,\none whole chart"),
    (2025, "Plotly 6", "works with pandas, Polars,\nand more"),
]
fig = blank()
# Events are evenly spaced (not to scale) so the busy 2012 to 2019 stretch stays readable
fig.add_shape(type="line", x0=3, x1=97, y0=45, y1=45, line=dict(color=LIGHT_GRAY, width=6))
for i, (year, name, note) in enumerate(events):
    x = 8 + i * 12
    up = i % 2 == 0
    hero = name == "Plotly Express"
    color = INFERNO[5] if hero else VIRIDIS[3]
    tip = 63 if up else 27
    fig.add_shape(type="line", x0=x, x1=x, y0=45, y1=tip, line=dict(color=color, width=2))
    fig.add_trace(go.Scatter(x=[x], y=[45], mode="markers", marker=dict(size=24 if hero else 16, color=color,
                                                                           line=dict(color="white", width=3))))
    fig.add_annotation(x=x, y=tip + (1.5 if up else -1.5), showarrow=False, yanchor="bottom" if up else "top",
                       align="center",
                       text=f"<b>{year}</b><br><b>{name}</b><br><span style='color:{MUTED}'>{note.replace(chr(10), '<br>')}</span>",
                       font=dict(size=14, color=color if hero else INK, family=FONT))
text(fig, 3, 97, "<b>20+ years of Python charts</b>", size=22, anchor="left", yanchor="top")
text(fig, 3, 90, "Plotly Express is the new kid. It stands on the shoulders of everything before it. (Not to scale.)",
     size=15, color=MUTED, anchor="left", yanchor="top")
save(fig, "101_02_python_viz_timeline", 1400, 620)


# ---------------------------------------------------------------------------
# 101: how Plotly Express works
# ---------------------------------------------------------------------------
fig = blank()
steps = [
    ("1. Your data", "a table (DataFrame)\nwith one row per thing", "#eef0fb"),
    ("2. One px call", "px.scatter(df, x=..., y=...)\nyou name the columns", "#e7f5ef"),
    ("3. A Figure", "a JSON recipe that says\nwhat to draw and where", "#fdf3e1"),
    ("4. plotly.js draws it", "your browser turns the\nrecipe into a chart", "#fbe9ea"),
    ("5. You explore", "hover, zoom, filter,\ndownload a PNG", "#efe8fa"),
]
accents = [VIRIDIS[1], VIRIDIS[5], INFERNO[7], INFERNO[4], INFERNO[2]]
for i, ((title, body, fill), accent) in enumerate(zip(steps, accents)):
    left = 2 + i * 19.8
    box(fig, left, 24, left + 16.5, 70, fill, line=accent)
    text(fig, left + 8.25, 59, title, size=17, color=accent, bold=True)
    text(fig, left + 8.25, 42, body.replace("\n", "<br>"), size=14)
    if i < len(steps) - 1:
        arrow(fig, left + 16.8, 47, left + 19.5, 47)
text(fig, 2, 94, "<b>How Plotly Express turns a table into an interactive chart</b>", size=21, anchor="left")
text(fig, 2, 85, "You write step 2. Plotly Express and plotly.js do the rest.", size=15, color=MUTED, anchor="left")
text(fig, 50, 9, "Python side", size=13, color=MUTED)
fig.add_shape(type="line", x0=2, x1=58, y0=14, y1=14, line=dict(color=LIGHT_GRAY, width=3))
fig.add_shape(type="line", x0=61, x1=98, y0=14, y1=14, line=dict(color=LIGHT_GRAY, width=3))
fig.layout.annotations[-1].update(x=30)
text(fig, 79.5, 9, "Browser side (JavaScript)", size=13, color=MUTED)
save(fig, "101_04_how_plotly_express_works", 1400, 420)


# ---------------------------------------------------------------------------
# 101: wide data vs long (tidy) data
# ---------------------------------------------------------------------------
fig = blank()


def table(fig, left, top, header, rows, col_width, row_height, accent):
    for c, h in enumerate(header):
        box(fig, left + c * col_width, top - row_height, left + (c + 1) * col_width, top, accent)
        text(fig, left + (c + 0.5) * col_width, top - row_height / 2, h, size=14, color="white", bold=True)
    for r, row in enumerate(rows):
        fill = "#f6f5fa" if r % 2 == 0 else "white"
        for c, value in enumerate(row):
            y_top = top - (r + 1) * row_height
            box(fig, left + c * col_width, y_top - row_height, left + (c + 1) * col_width, y_top, fill, line=LIGHT_GRAY)
            text(fig, left + (c + 0.5) * col_width, y_top - row_height / 2, value, size=14)


table(fig, 3, 70, ["truck", "Jan", "Feb", "Mar"],
      [["Guac & Roll", "51k", "47k", "55k"], ["Salsa Dancing", "24k", "27k", "33k"]], 10, 9, MUTED)
table(fig, 58, 79, ["truck", "month", "revenue"],
      [["Guac & Roll", "Jan", "51k"], ["Guac & Roll", "Feb", "47k"], ["Guac & Roll", "Mar", "55k"],
       ["Salsa Dancing", "Jan", "24k"], ["Salsa Dancing", "Feb", "27k"], ["Salsa Dancing", "Mar", "33k"]], 12.5, 9, VIRIDIS[3])
arrow(fig, 45, 50, 55, 50, color=INFERNO[5])
text(fig, 50, 56, "melt", size=14, color=INFERNO[5], bold=True)
text(fig, 3, 95, "<b>Wide data</b>", size=19, anchor="left")
text(fig, 3, 87, "Easy for people to read. Months hide in the column names.", size=14, color=MUTED, anchor="left")
text(fig, 58, 95, "<b>Long (tidy) data</b>  <span style='color:%s'>Plotly Express loves this</span>" % VIRIDIS[3], size=19, anchor="left")
text(fig, 58, 87, "One row per observation. Every column is one variable.", size=14, color=MUTED, anchor="left")
text(fig, 3, 24, "px.line(df, x=\"month\", y=\"revenue\", color=\"truck\")<br>is happiest with the long version on the right",
     size=14, color=INK, anchor="left")
save(fig, "101_05_tidy_data", 1400, 480)


# ---------------------------------------------------------------------------
# 102: Cleveland and McGill's ranking of how accurately we read visual encodings
# ---------------------------------------------------------------------------
fig = blank()
ranking = [
    ("Position on a shared scale", "bar charts, dot plots, scatter plots"),
    ("Position on separate scales", "small multiples"),
    ("Length", "stacked bars"),
    ("Angle and slope", "pie charts, slope charts"),
    ("Area", "bubbles, treemaps"),
    ("Volume and curvature", "3D charts (just say no)"),
    ("Color shade and saturation", "heatmaps, maps"),
]
colors = px.colors.sample_colorscale("Viridis", np.linspace(0, 0.9, len(ranking)))
for i, ((encoding, example), c) in enumerate(zip(ranking, colors)):
    y = 78 - i * 10.5
    bar_len = 46 - i * 5.5
    box(fig, 30, y - 3.8, 30 + bar_len, y + 3.8, c)
    text(fig, 28, y, f"<b>{i + 1}.</b> {encoding}", size=16, anchor="right")
    text(fig, 31 + bar_len, y, example, size=14, color=MUTED, anchor="left")
text(fig, 2, 96, "<b>Not all encodings are equal</b>", size=22, anchor="left")
text(fig, 2, 89, "How accurately people judge values, best at the top (Cleveland and McGill, 1984)", size=15,
     color=MUTED, anchor="left")
text(fig, 30, 3, "more accurate  →  less accurate (bar length is a rough guide, not a measured score)", size=13,
     color=MUTED, anchor="left")
save(fig, "102_02_perception_ranking", 1400, 600)


# ---------------------------------------------------------------------------
# 103: anatomy of an effective chart prompt
# ---------------------------------------------------------------------------
fig = blank()
parts = [
    ("Goal", "Show which taco truck earned the most in 2025."),
    ("Tool", "Use Python and Plotly Express."),
    ("Data", "datasets/taco_truck_daily.csv, one row per truck per day."),
    ("Chart", "A horizontal bar chart."),
    ("Encodings", "x = total revenue, y = truck."),
    ("Sort", "Biggest bar on top."),
    ("Color", "Gray bars, highlight the winner in viridis purple."),
    ("Words", "A title that states the insight. Labels in $K."),
    ("Guardrails", "Start at zero. No legend. No tilted labels."),
    ("Check", "Print the totals so I can verify the bars."),
]
colors = px.colors.sample_colorscale("Viridis", np.linspace(0, 0.92, len(parts)))
box(fig, 22, 3, 98, 86, "#f7f6fb", line=LIGHT_GRAY)
for i, ((label, example), c) in enumerate(zip(parts, colors)):
    y = 80 - i * 8.1
    box(fig, 2, y - 3.3, 19.5, y + 3.3, c)
    text(fig, 10.75, y, label, size=15, color="white" if i < 7 else INK, bold=True)
    text(fig, 24, y, example, size=15, anchor="left")
text(fig, 2, 96, "<b>The 10 parts of an effective chart prompt</b>", size=22, anchor="left")
text(fig, 55, 96, "You rarely need all 10. Goal, Data, and Chart do most of the work.", size=15, color=MUTED, anchor="left")
save(fig, "103_02_prompt_anatomy", 1400, 640)


# ---------------------------------------------------------------------------
# 201: the upgrade map from basic charts to advanced charts
# ---------------------------------------------------------------------------
fig = blank()
upgrades = [
    ("Scatter plot of one year", "Animated bubble chart"),
    ("Scatter plot", "Scatter with marginal histograms"),
    ("Grouped bar chart", "Dumbbell chart"),
    ("Overlapping histograms", "Ridgeline plot"),
    ("Table of daily numbers", "Calendar heatmap"),
    ("Pie chart", "Sunburst chart"),
    ("Pile of crosstabs", "Parallel categories"),
    ("Line chart of rankings", "Bump chart"),
    ("Wind direction table", "Wind rose (polar bar)"),
    ("Too many dots", "Density contour"),
]
for i, (basic, upgrade) in enumerate(upgrades):
    y = 82 - i * 8.4
    box(fig, 4, y - 3.3, 40, y + 3.3, "#f1f0f5", line=LIGHT_GRAY)
    text(fig, 22, y, basic, size=15, color=MUTED)
    arrow(fig, 42, y, 54, y, color=INFERNO[5])
    box(fig, 56, y - 3.3, 96, y + 3.3, px.colors.sample_colorscale("Inferno", [0.15 + i * 0.065])[0])
    text(fig, 76, y, upgrade, size=15, color="white", bold=True)
text(fig, 4, 96, "<b>The upgrade map</b>", size=22, anchor="left")
text(fig, 30, 96, "Each advanced chart in this notebook replaces a basic chart that struggles with a certain job.",
     size=15, color=MUTED, anchor="left")
save(fig, "201_02_upgrade_map", 1400, 640)


# ---------------------------------------------------------------------------
# 202: the four jobs color can do
# ---------------------------------------------------------------------------
fig = blank()
jobs = [
    ("Sequential", "low to high amounts", "temperature, sales, population",
     px.colors.sample_colorscale("Viridis", np.linspace(0, 1, 9))),
    ("Diverging", "above or below a midpoint", "profit vs loss, vs average",
     px.colors.sample_colorscale("RdBu", np.linspace(0, 1, 9))),
    ("Categorical", "different groups, no order", "continents, product lines (keep it under 7)",
     [VIRIDIS[0], VIRIDIS[3], VIRIDIS[6], INFERNO[5], INFERNO[7]]),
    ("Highlight", "one thing vs everything else", "your company, the record year, the outlier",
     [LIGHT_GRAY] * 4 + [INFERNO[5]] + [LIGHT_GRAY] * 4),
]
for i, (name, meaning, examples, swatches) in enumerate(jobs):
    y = 72 - i * 20
    text(fig, 3, y + 4, name, size=19, anchor="left", bold=True)
    text(fig, 3, y - 4, meaning, size=14, color=MUTED, anchor="left")
    w = 40 / len(swatches)
    for k, c in enumerate(swatches):
        box(fig, 27 + k * w, y - 6.5, 27 + (k + 1) * w - 0.4, y + 6.5, c)
    text(fig, 70, y, "Use for: " + examples, size=14, anchor="left")
text(fig, 3, 96, "<b>Color has four jobs</b>", size=22, anchor="left")
text(fig, 26, 96, "Pick the job first. The palette follows.", size=15, color=MUTED, anchor="left")
save(fig, "202_02_color_jobs", 1400, 560)
