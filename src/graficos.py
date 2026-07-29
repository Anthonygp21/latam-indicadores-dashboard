"""Interactive chart functions built with Plotly."""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def grafico_tendencia(df: pd.DataFrame) -> go.Figure:
    fig = px.line(df.sort_values("anio"), x="anio", y="valor", color="pais",
                  markers=True)
    fig.update_layout(xaxis_title="Year", yaxis_title="Value",
                      legend_title="Country", hovermode="x unified",
                      margin=dict(l=10, r=10, t=30, b=10))
    return fig


def grafico_ranking(df: pd.DataFrame, anio: int) -> go.Figure:
    d = df[df["anio"] == anio].sort_values("valor", ascending=True)
    fig = px.bar(d, x="valor", y="pais", orientation="h", color="valor",
                 color_continuous_scale="Viridis")
    fig.update_layout(xaxis_title="Value", yaxis_title="",
                      coloraxis_showscale=False,
                      margin=dict(l=10, r=10, t=30, b=10))
    return fig


def grafico_dispersion(df_x: pd.DataFrame, df_y: pd.DataFrame, anio: int,
                       etiqueta_x: str, etiqueta_y: str) -> go.Figure:
    x = df_x[df_x["anio"] == anio][["pais", "valor"]].rename(
        columns={"valor": "x"})
    y = df_y[df_y["anio"] == anio][["pais", "valor"]].rename(
        columns={"valor": "y"})
    m = x.merge(y, on="pais")
    fig = px.scatter(m, x="x", y="y", text="pais")
    fig.update_traces(textposition="top center")
    fig.update_layout(xaxis_title=etiqueta_x, yaxis_title=etiqueta_y,
                      margin=dict(l=10, r=10, t=30, b=10))
    return fig
