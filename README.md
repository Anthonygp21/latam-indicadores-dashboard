# 📊 Latin America Socioeconomic Indicators

### Interactive dashboard with real World Bank data

> **Data Analyst / BI** portfolio project — an interactive data product built with
> **Python, Streamlit, and Plotly**.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-interactive-3F4F75?logo=plotly&logoColor=white)
![Data](https://img.shields.io/badge/data-World%20Bank%20CC%20BY%204.0-green)

**🔗 Live demo:** _(pending deployment — see the "Deploy your own copy" section below)_

## 📌 What it does

Explore **19 Latin American countries** and **8 socioeconomic indicators** (GDP per capita, GDP
growth, population, life expectancy, unemployment, inflation, internet users, and CO₂ emissions)
between **2000 and 2023**, with interactive filters, KPIs, trend charts, rankings, and
indicator-to-indicator comparison — all with official, public data.

**Data source:** [World Bank Open Data](https://data.worldbank.org) — public API, no
authentication required. License [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## 🖼️ Preview

![GDP per capita trend](reports/figuras/tendencia.png)
![Ranking](reports/figuras/ranking.png)

## 🧰 Skills demonstrated

- **Streamlit:** building a fully interactive web app in Python.
- **Plotly:** interactive visualizations (zoom, hover, clickable legend).
- **Python / Pandas:** REST API consumption, transformation to long format, filtering.
- **Modular design:** `src/datos.py` and `src/graficos.py` are testable without depending on Streamlit.
- **Automated testing:** `pytest` on the data and chart modules.
- **Git/GitHub** and deploying a data app.

## 🗂️ Repository structure

```
latam-indicadores-dashboard/
├── app.py                 # Streamlit app
├── src/
│   ├── datos.py           # loading and filtering
│   └── graficos.py        # Plotly charts
├── scripts/
│   └── 01_descargar_datos.py  # download from the World Bank API
├── data/
│   └── indicadores_latam.csv  # dataset (versioned, lightweight)
├── reports/figuras/        # screenshots for this README
└── tests/                  # automated tests
```

## ▶️ How to run it locally

```bash
pip install -r requirements.txt
python scripts/01_descargar_datos.py   # optional: refresh the data from the API
streamlit run app.py
```

It will open at `http://localhost:8501`.

## 🚀 Deploy your own copy (free, live link)

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with your GitHub account.
2. Click **"New app"**.
3. Select the `latam-indicadores-dashboard` repository, the `main` branch, and the main file
   `app.py`.
4. Click **"Deploy"**. In a couple of minutes you'll have a public URL like
   `your-app.streamlit.app`.
5. Paste that URL into the "Live demo" section at the top of this README.

## 📝 Methodological note

Data is downloaded directly from the World Bank's public API (`api.worldbank.org`), no
credentials needed. The `scripts/01_descargar_datos.py` script lets you refresh it anytime. The
resulting CSV is versioned in the repository because it's lightweight (~250 KB), so deployment
is instant.

## 👤 Author

**Anthony Guerrero** — Data Analyst & Business Intelligence
LinkedIn: <https://www.linkedin.com/in/anthony-guerrero-245ab7188>
GitHub: [@Anthonygp21](https://github.com/Anthonygp21)
