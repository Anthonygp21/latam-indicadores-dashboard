import pandas as pd
import plotly.graph_objects as go
from src import graficos

DF = pd.DataFrame({
    "pais": ["Ecuador", "Ecuador", "Peru", "Peru"],
    "anio": [2019, 2020, 2019, 2020],
    "indicador": ["PIB per capita (USD)"] * 4,
    "valor": [6205.0, 5463.0, 6978.0, 6126.0],
})


def test_tendencia_devuelve_figura():
    fig = graficos.grafico_tendencia(DF)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 2  # una linea por pais


def test_ranking_devuelve_figura():
    fig = graficos.grafico_ranking(DF, 2020)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) >= 1


def test_dispersion_devuelve_figura():
    dfy = DF.assign(indicador="Esperanza de vida (anios)",
                    valor=[77.0, 77.1, 76.7, 77.0])
    fig = graficos.grafico_dispersion(DF, dfy, 2020,
                                      "PIB per capita (USD)",
                                      "Esperanza de vida (anios)")
    assert isinstance(fig, go.Figure)
