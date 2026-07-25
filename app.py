"""Dashboard interactivo de indicadores socioeconomicos de America Latina."""
import streamlit as st

from src import datos, graficos

st.set_page_config(page_title="Indicadores de America Latina",
                   page_icon="📊", layout="wide")


@st.cache_data
def _cargar():
    return datos.cargar_datos()


df = _cargar()

st.title("📊 Indicadores socioeconomicos de America Latina")
st.caption("Fuente: World Bank Open Data (CC BY 4.0). Datos 2000-2023.")

# --- Barra lateral: filtros ---
with st.sidebar:
    st.header("Filtros")
    indicador = st.selectbox("Indicador", datos.indicadores_disponibles(df))
    paises_all = datos.paises_disponibles(df)
    predet = [p for p in ["Ecuador", "Peru", "Colombia", "Chile", "Mexico"]
              if p in paises_all]
    paises = st.multiselect("Paises", paises_all, default=predet)
    lo, hi = datos.rango_anios(df)
    anio_min, anio_max = st.slider("Rango de anios", lo, hi, (lo, hi))

if not paises:
    st.warning("Selecciona al menos un pais en la barra lateral.")
    st.stop()

sub = datos.filtrar(df, indicador, paises, anio_min, anio_max)
if sub.empty:
    st.warning("No hay datos para esa combinacion de filtros.")
    st.stop()

# --- KPIs ---
ultimo = sub[sub["anio"] == sub["anio"].max()]
c1, c2, c3 = st.columns(3)
c1.metric("Anio mas reciente", int(sub["anio"].max()))
if not ultimo.empty:
    lider = ultimo.loc[ultimo["valor"].idxmax()]
    c2.metric("Pais lider (ultimo anio)", lider["pais"],
              f"{lider['valor']:,.1f}")
    c3.metric("Promedio (ultimo anio)", f"{ultimo['valor'].mean():,.1f}")

# --- Tendencia ---
st.subheader(f"Tendencia — {indicador}")
st.plotly_chart(graficos.grafico_tendencia(sub), use_container_width=True)

# --- Ranking ---
st.subheader(f"Ranking en {int(sub['anio'].max())}")
st.plotly_chart(graficos.grafico_ranking(sub, int(sub["anio"].max())),
                use_container_width=True)

# --- Comparar dos indicadores ---
st.subheader("Comparar dos indicadores")
inds = datos.indicadores_disponibles(df)
cc1, cc2 = st.columns(2)
ind_x = cc1.selectbox("Indicador X", inds, index=inds.index(indicador))
ind_y = cc2.selectbox("Indicador Y", inds, index=min(1, len(inds) - 1))
anio_cmp = st.slider("Anio de comparacion", lo, hi, hi)
dfx = datos.filtrar(df, ind_x, paises, anio_cmp, anio_cmp)
dfy = datos.filtrar(df, ind_y, paises, anio_cmp, anio_cmp)
if not dfx.empty and not dfy.empty:
    st.plotly_chart(
        graficos.grafico_dispersion(dfx, dfy, anio_cmp, ind_x, ind_y),
        use_container_width=True)
else:
    st.info("No hay datos suficientes para comparar en ese anio.")

# --- Descarga ---
st.download_button("⬇️ Descargar datos filtrados (CSV)",
                   sub.to_csv(index=False).encode("utf-8"),
                   file_name="datos_filtrados.csv", mime="text/csv")

st.caption("Elaborado por Anthony Guerrero · Datos: Banco Mundial (CC BY 4.0)")
