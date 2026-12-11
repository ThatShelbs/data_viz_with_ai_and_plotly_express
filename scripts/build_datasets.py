"""Build every dataset the course uses and save it to datasets/ as .csv and .parquet.

Run with:  uv run python scripts/build_datasets.py

Sources
- Plotly Express sample data (gapminder, tips, stocks, wind): ships inside the plotly package
- Halloween candy: FiveThirtyEight "The Ultimate Halloween Candy Power Ranking" (CC BY 4.0)
- Seattle weather: vega-datasets (BSD-3), originally NOAA
- Python viz library stats: pypistats.org and the GitHub API, pulled on the day this runs
- Taco trucks: synthetic, made below with a fixed random seed so it never changes
"""

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px

OUT = Path(__file__).resolve().parent.parent / "datasets"
OUT.mkdir(exist_ok=True)


def save(df, name):
    df.to_csv(OUT / f"{name}.csv", index=False)
    df.to_parquet(OUT / f"{name}.parquet", index=False)
    print(f"saved {name}: {len(df):,} rows x {df.shape[1]} columns")


# 1. Plotly Express sample datasets
save(px.data.gapminder(), "gapminder")
save(px.data.tips(), "tips")
save(px.data.stocks(), "stocks")
save(px.data.wind(), "wind")

# 2. FiveThirtyEight Halloween candy power ranking
candy = pd.read_csv(
    "https://raw.githubusercontent.com/fivethirtyeight/data/master/candy-power-ranking/candy-data.csv",
    encoding="latin-1",
)
candy["competitorname"] = candy["competitorname"].str.replace("Õ", "'")
candy = candy.rename(columns={"competitorname": "candy"})
save(candy, "halloween_candy")

# 3. Seattle weather 2012 to 2015
seattle = pd.read_csv("https://cdn.jsdelivr.net/npm/vega-datasets@2.8.0/data/seattle-weather.csv")
save(seattle, "seattle_weather")

# 4. Python data viz library popularity, pulled live
packages = {
    "matplotlib": "matplotlib/matplotlib",
    "seaborn": "mwaskom/seaborn",
    "plotly": "plotly/plotly.py",
    "altair": "vega/altair",
    "bokeh": "bokeh/bokeh",
}
rows = []
for package, repo in packages.items():
    downloads = pd.read_json(f"https://pypistats.org/api/packages/{package}/recent", typ="series")["data"]
    github = pd.read_json(f"https://api.github.com/repos/{repo}", typ="series")
    rows.append(
        {
            "library": package,
            "downloads_last_month": downloads["last_month"],
            "github_stars": github["stargazers_count"],
            "github_repo_created": github["created_at"][:10],
            "pulled_on": date.today().isoformat(),
        }
    )
save(pd.DataFrame(rows), "python_viz_library_stats")

# 5. Synthetic taco truck empire: one city, five trucks, every day of 2025
rng = np.random.default_rng(42)
days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
day_of_year = days.day_of_year.to_numpy()

# City weather: warm summers, rainy winters
temp_f = 58 + 24 * np.sin(2 * np.pi * (day_of_year - 110) / 365) + rng.normal(0, 6, len(days))
rain_chance = 0.30 - 0.18 * np.sin(2 * np.pi * (day_of_year - 110) / 365)
rain_in = np.where(rng.random(len(days)) < rain_chance, rng.exponential(0.35, len(days)), 0.0)
weather = pd.DataFrame({"date": days, "temp_f": temp_f.round(0), "rain_in": rain_in.round(2)})

trucks = pd.DataFrame(
    {
        "truck": ["Guac & Roll", "Taco 'Bout It", "Salsa Dancing", "Nacho Average Truck", "The Lettuce Taco"],
        "neighborhood": ["Downtown", "University", "Old Town", "Riverside", "Tech Park"],
        "base_customers": [250, 205, 185, 165, 150],
        "base_rating": [4.6, 4.3, 4.1, 3.6, 4.4],
    }
)

menu = pd.DataFrame(
    {
        "menu_item": ["Carne Asada Taco", "Al Pastor Taco", "Fish Taco", "Veggie Taco", "Chips & Guac", "Horchata"],
        "category": ["Taco", "Taco", "Taco", "Taco", "Side", "Drink"],
        "price": [4.50, 4.25, 5.00, 3.75, 6.00, 3.50],
    }
)

# How each truck's customers split their orders across the menu
menu_mix = {
    "Guac & Roll": [0.22, 0.18, 0.10, 0.08, 0.30, 0.12],
    "Taco 'Bout It": [0.28, 0.30, 0.08, 0.08, 0.12, 0.14],
    "Salsa Dancing": [0.25, 0.25, 0.14, 0.10, 0.12, 0.14],
    "Nacho Average Truck": [0.20, 0.18, 0.06, 0.06, 0.38, 0.12],
    "The Lettuce Taco": [0.08, 0.08, 0.20, 0.42, 0.10, 0.12],
}

daily_rows = []
sales_rows = []
for t in trucks.itertuples():
    for w in weather.itertuples():
        weekday = w.date.day_of_week  # Monday = 0
        month = w.date.month

        # Neighborhood personality
        if t.neighborhood == "Downtown":
            lift = 1.10 if weekday < 5 else 0.80
        elif t.neighborhood == "University":
            lift = {3: 1.35, 4: 1.45, 5: 1.30, 6: 0.70}.get(weekday, 0.95)
            if month in (6, 7):
                lift *= 0.55  # students go home for summer
        elif t.neighborhood == "Old Town":
            lift = 1.30 if weekday >= 4 else 0.90
        elif t.neighborhood == "Riverside":
            lift = 1.45 if weekday >= 5 else 0.85
        else:  # Tech Park
            lift = 1.25 if weekday < 5 else (0.35 if weekday == 5 else 0.20)

        # Salsa Dancing is the new truck in town and keeps growing all year
        growth = 0.55 + 0.80 * (w.date.day_of_year / 365) if t.truck == "Salsa Dancing" else 1.0

        # Warm days bring people out, scorching days and rain send them home
        heat = 1 + 0.012 * (w.temp_f - 60)
        if w.temp_f > 92:
            heat *= 0.80
        rain = np.exp(-1.3 * w.rain_in)

        holiday = 1.15 if month == 12 and w.date.day < 24 else 1.0
        customers = rng.poisson(t.base_customers * lift * growth * heat * rain * holiday)

        # Fish tacos get a summer bump
        mix = np.array(menu_mix[t.truck])
        if month in (6, 7, 8):
            mix[2] *= 1.6
        mix = mix / mix.sum()

        units = rng.poisson(customers * 1.7 * mix)
        revenue = units * menu["price"].to_numpy()
        for item, cat, price, u, r in zip(menu["menu_item"], menu["category"], menu["price"], units, revenue):
            sales_rows.append([w.date, t.truck, t.neighborhood, item, cat, price, u, round(r, 2)])

        rating_trend = 0.35 * (w.date.day_of_year / 365) if t.truck == "Salsa Dancing" else 0
        rating = t.base_rating + rating_trend - 0.15 * (w.rain_in > 0.25) + rng.normal(0, 0.18)
        daily_rows.append(
            [w.date, t.truck, t.neighborhood, w.temp_f, w.rain_in, customers,
             int(units[:4].sum()), round(revenue.sum(), 2), round(min(rating, 5.0), 2)]
        )

taco_sales = pd.DataFrame(
    sales_rows,
    columns=["date", "truck", "neighborhood", "menu_item", "category", "price", "units_sold", "revenue"],
)
taco_daily = pd.DataFrame(
    daily_rows,
    columns=["date", "truck", "neighborhood", "temp_f", "rain_in", "customers", "tacos_sold", "revenue", "avg_rating"],
)
for df in (taco_sales, taco_daily):
    df.insert(1, "month", df["date"].dt.strftime("%b"))
    df.insert(2, "weekday", df["date"].dt.strftime("%a"))

save(taco_sales, "taco_truck_sales")
save(taco_daily, "taco_truck_daily")
