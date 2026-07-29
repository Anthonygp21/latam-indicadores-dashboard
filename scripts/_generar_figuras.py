"""Genera imagenes representativas de los graficos para el README."""
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))

from src import datos, graficos  # noqa: E402
FIG = BASE / "reports" / "figuras"
FIG.mkdir(parents=True, exist_ok=True)

df = datos.cargar_datos()
paises = ["Ecuador", "Peru", "Colombia", "Chile", "Mexico"]
sub = datos.filtrar(df, "GDP per Capita (USD)", paises, 2000, 2023)
graficos.grafico_tendencia(sub).write_image(str(FIG / "tendencia.png"),
                                            width=1000, height=520, scale=2)
graficos.grafico_ranking(sub, int(sub["anio"].max())).write_image(
    str(FIG / "ranking.png"), width=1000, height=520, scale=2)
print("[ok] figuras generadas")
