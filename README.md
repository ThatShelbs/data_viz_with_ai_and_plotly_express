![Data Viz with AI + Plotly Express](images/readme_01_course_banner.png)

# Data Viz with AI + Plotly Express

A free, AI first course on making clear, honest, good looking charts with Python and [Plotly Express](https://plotly.com/python/plotly-express/).

People read less code than ever. They describe what they want and an AI writes it. This course is built for that world. Every chart comes with a plain English prompt you can hand to an AI assistant, and the code sits right underneath for anyone who wants to peek. **You do not need to know Python.** Reading the code is optional.

**You will walk away with:**

1. Better data visualization skills and mental models (sorting, color, titles, chart choice)
2. A working knowledge of Plotly and Plotly Express, and when to use them
3. Prompts that get the right chart from an AI on the first try

## The course

| # | Notebook | What you learn | Run it | Read it |
|---|---|---|---|---|
| 101 | [Introduction to Plotly Express](101_introduction_to_plotly_express.ipynb) | History, popularity, how it compares, and the 10 fundamental charts | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotly_express/blob/main/101_introduction_to_plotly_express.ipynb) | [HTML](portables/101_introduction_to_plotly_express.html) |
| 102 | [Data Visualization Best Practices](102_data_visualization_best_practices_with_plotly_express.ipynb) | 10 rules, each with a bad chart and a good chart | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotly_express/blob/main/102_data_visualization_best_practices_with_plotly_express.ipynb) | [HTML](portables/102_data_visualization_best_practices_with_plotly_express.html) |
| 103 | [Effective AI Prompting](103_effective_ai_prompting_with_plotly_express.ipynb) | Vague vs effective prompts for 10 chart types | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotly_express/blob/main/103_effective_ai_prompting_with_plotly_express.ipynb) | [HTML](portables/103_effective_ai_prompting_with_plotly_express.html) |
| 201 | [Advanced Charts](201_introduction_to_advanced_charts_with_plotly_express.ipynb) | 10 charts that upgrade the basics (and earn some cred) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotly_express/blob/main/201_introduction_to_advanced_charts_with_plotly_express.ipynb) | [HTML](portables/201_introduction_to_advanced_charts_with_plotly_express.html) |
| 202 | [Using Color Intentionally](202_using_color_intentionally_with_plotly_express.ipynb) | 10 before and after color makeovers | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotly_express/blob/main/202_using_color_intentionally_with_plotly_express.ipynb) | [HTML](portables/202_using_color_intentionally_with_plotly_express.html) |

### Coming soon on Gumroad: the 300 level

| # | Title | What it covers |
|---|---|---|
| 301 | Building a Plotly Express Skill | Build your own simple AI skill that makes charts your way |
| 302 | Plotly Express in Data Science and ML | 15 charts (5 EDA, 5 classifier, 5 regression) built to win buy in from the business, not just report an AUC |
| 303 | Vibing Plotly Express into Web Apps | Put Plotly charts inside a vibe coded React app |
| 999 | Shelb's Plotly Express Skill | An advanced, plug and play skill for your AI assistant |

## Get started

Pick whichever is easiest for you.

1. **Run it in your browser (recommended).** Click an **Open in Colab** badge above, sign in with any Google account, and press **Shift + Enter** on each cell from the top. The first cell downloads the course files for you.
2. **Just read it.** Download any file in [`portables/`](portables/) and open it in your web browser. Every chart is included, nothing to install.
3. **Run it on your own computer.** Click the green **Code** button on GitHub, choose **Download ZIP**, and unzip it. Then double-click the launcher for your computer:
    - **Windows:** `start_jupyter.bat`
    - **Mac:** `start_jupyter.command` (the first time, right-click it and choose **Open**, since Macs are suspicious of anything downloaded)

    The launcher installs [uv](https://docs.astral.sh/uv/) if you don't have it, installs Python and every package the course needs, and opens JupyterLab in your browser. The first run takes a minute or two. Keep the black window open while you work and close it when you're done. On Windows it also leaves a **Start Jupyter** shortcut with the Jupyter logo next to it. Drag that shortcut to your desktop for next time.

    Like the command line? This does the same thing:

    ```bash
    git clone https://github.com/ThatShelbs/data_viz_with_ai_and_plotly_express.git
    cd data_viz_with_ai_and_plotly_express
    uv sync
    uv run jupyter lab
    ```

Prefer paper? The printable **[job aid](job_aid/plotly_express_course_job_aid.docx)** has setup steps, the course map, the 10 part prompt checklist, a chart chooser, and a best practice checklist on 3 pages.

## What's in the repo

```
├── 101 ... 202 *.ipynb     the course notebooks (start here)
├── start_jupyter.bat       double-click to open the course in Jupyter (Windows)
├── start_jupyter.command   double-click to open the course in Jupyter (Mac)
├── portables/              each notebook as a single self-contained HTML page
├── images/                 banners, diagrams, and every chart, named <notebook>_<order>_<description>.png
├── datasets/               every dataset as .csv and .parquet
├── job_aid/                the printable Word job aid
├── scripts/                the scripts that build everything above
└── CLAUDE.md               project rules for working on the course with Claude Code
```

## The datasets

| Dataset | What it is | Source |
|---|---|---|
| `taco_truck_daily`, `taco_truck_sales` | 5 food trucks, every day of 2025, with planted patterns to discover | Synthetic, made by `scripts/build_datasets.py` |
| `halloween_candy` | 85 candies ranked by 8,371 voters in head to head matchups | [FiveThirtyEight](https://github.com/fivethirtyeight/data/tree/master/candy-power-ranking) (CC BY 4.0) |
| `gapminder` | Life expectancy, income, and population for 142 countries, 1952 to 2007 | Plotly sample data, from [Gapminder](https://www.gapminder.org/) |
| `seattle_weather` | Daily Seattle weather, 2012 to 2015 | [vega-datasets](https://github.com/vega/vega-datasets) (NOAA) |
| `tips`, `stocks`, `wind` | Restaurant tips, 6 tech stocks, and wind directions | Plotly sample data |
| `python_viz_library_stats` | Monthly downloads and GitHub stars for 5 Python chart libraries | [pypistats.org](https://pypistats.org/) and the GitHub API, pulled when the datasets were built |

## Rebuilding the course

Everything in `datasets/`, `images/`, `portables/`, and `job_aid/` is generated. To rebuild it all:

```bash
uv sync
uv run python scripts/build_datasets.py   # datasets/
uv run python scripts/make_artwork.py     # banners and diagrams in images/
uv run python scripts/build_course.py     # runs every notebook, saves chart PNGs to images/, writes portables/
uv run python scripts/make_job_aid.py     # job_aid/
```

`build_course.py` runs each notebook with a PNG chart renderer so the saved charts show up on GitHub and in the HTML files. When you run a notebook yourself, the charts are fully interactive.

## License

[MIT](LICENSE). Third party datasets keep their own licenses (see the table above).
