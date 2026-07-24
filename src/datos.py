"""Carga y filtrado del dataset de indicadores."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CSV_DEFECTO = BASE / "data" / "indicadores_latam.csv"


def cargar_datos(ruta: str | Path = CSV_DEFECTO) -> pd.DataFrame:
    return pd.read_csv(ruta)


def indicadores_disponibles(df: pd.DataFrame) -> list[str]:
    return sorted(df["indicador"].dropna().unique().tolist())


def paises_disponibles(df: pd.DataFrame) -> list[str]:
    return sorted(df["pais"].dropna().unique().tolist())


def rango_anios(df: pd.DataFrame) -> tuple[int, int]:
    return int(df["anio"].min()), int(df["anio"].max())


def filtrar(df: pd.DataFrame, indicador: str, paises: list[str],
            anio_min: int, anio_max: int) -> pd.DataFrame:
    m = (
        (df["indicador"] == indicador)
        & (df["pais"].isin(paises))
        & (df["anio"].between(anio_min, anio_max))
    )
    return df.loc[m].copy()
