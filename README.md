# 📊 Indicadores Socioeconómicos de América Latina

### Dashboard interactivo con datos reales del Banco Mundial

> Proyecto de portafolio de **Data Analyst / BI** — un producto de datos interactivo construido
> con **Python, Streamlit y Plotly**.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-interactive-3F4F75?logo=plotly&logoColor=white)
![Data](https://img.shields.io/badge/datos-World%20Bank%20CC%20BY%204.0-green)

**🔗 Demo en vivo:** _(pendiente de desplegar — ver la sección "Desplegar tu propia copia" más abajo)_

## 📌 Qué hace

Explora **19 países de América Latina** y **8 indicadores socioeconómicos** (PIB per cápita,
crecimiento del PIB, población, esperanza de vida, desempleo, inflación, usuarios de internet y
emisiones de CO₂) entre **2000 y 2023**, con filtros interactivos, KPIs, gráficos de tendencia,
rankings y comparación entre indicadores — todo con datos oficiales y públicos.

**Fuente de datos:** [World Bank Open Data](https://data.worldbank.org) — API pública, sin
autenticación. Licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## 🖼️ Vista previa

![Tendencia del PIB per cápita](reports/figuras/tendencia.png)
![Ranking](reports/figuras/ranking.png)

## 🧰 Habilidades demostradas

- **Streamlit:** construcción de una aplicación web interactiva 100% en Python.
- **Plotly:** visualizaciones interactivas (zoom, hover, leyenda clicable).
- **Python / Pandas:** consumo de API REST, transformación a formato largo, filtrado.
- **Diseño modular:** `src/datos.py` y `src/graficos.py` son testeables sin depender de Streamlit.
- **Pruebas automatizadas:** `pytest` sobre los módulos de datos y gráficos.
- **Git/GitHub** y despliegue de una aplicación de datos.

## 🗂️ Estructura del repositorio

```
latam-indicadores-dashboard/
├── app.py                 # aplicacion Streamlit
├── src/
│   ├── datos.py           # carga y filtrado
│   └── graficos.py        # graficos Plotly
├── scripts/
│   └── 01_descargar_datos.py  # descarga desde la API del Banco Mundial
├── data/
│   └── indicadores_latam.csv  # dataset (versionado, liviano)
├── reports/figuras/        # capturas para este README
└── tests/                  # pruebas automatizadas
```

## ▶️ Cómo ejecutarlo localmente

```bash
pip install -r requirements.txt
python scripts/01_descargar_datos.py   # opcional: refresca los datos desde la API
streamlit run app.py
```

Se abrirá en `http://localhost:8501`.

## 🚀 Desplegar tu propia copia (enlace en vivo, gratis)

1. Entra a [share.streamlit.io](https://share.streamlit.io) e inicia sesión con tu cuenta de GitHub.
2. Clic en **"New app"**.
3. Selecciona el repositorio `latam-indicadores-dashboard`, la rama `main` y el archivo
   principal `app.py`.
4. Clic en **"Deploy"**. En un par de minutos tendrás una URL pública tipo
   `tu-app.streamlit.app`.
5. Pega esa URL en la sección "Demo en vivo" al inicio de este README.

## 📝 Nota metodológica

Los datos se descargan directamente de la API pública del Banco Mundial
(`api.worldbank.org`), sin necesidad de credenciales. El script
`scripts/01_descargar_datos.py` permite refrescarlos en cualquier momento. El CSV resultante se
versiona en el repositorio porque es liviano (~250 KB) y así el despliegue es inmediato.

## 👤 Autor

**Anthony Guerrero** — Data Analyst & Business Intelligence
LinkedIn: <https://www.linkedin.com/in/anthony-guerrero-245ab7188>
GitHub: [@Anthonygp21](https://github.com/Anthonygp21)
