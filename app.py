"""Interactive dashboard of Latin American socioeconomic indicators."""
import streamlit as st

from src import datos, graficos

st.set_page_config(page_title="Latin America Indicators",
                   page_icon="📊", layout="wide")


@st.cache_data
def _cargar():
    return datos.cargar_datos()


df = _cargar()

st.title("📊 Latin America Socioeconomic Indicators")
st.caption("Source: World Bank Open Data (CC BY 4.0). Data 2000-2023.")

# --- Sidebar: filters ---
with st.sidebar:
    st.header("Filters")
    indicador = st.selectbox("Indicator", datos.indicadores_disponibles(df))
    paises_all = datos.paises_disponibles(df)
    predet = [p for p in ["Ecuador", "Peru", "Colombia", "Chile", "Mexico"]
              if p in paises_all]
    paises = st.multiselect("Countries", paises_all, default=predet)
    lo, hi = datos.rango_anios(df)
    anio_min, anio_max = st.slider("Year range", lo, hi, (lo, hi))

if not paises:
    st.warning("Select at least one country in the sidebar.")
    st.stop()

sub = datos.filtrar(df, indicador, paises, anio_min, anio_max)
if sub.empty:
    st.warning("No data for that filter combination.")
    st.stop()

# --- KPIs ---
ultimo = sub[sub["anio"] == sub["anio"].max()]
c1, c2, c3 = st.columns(3)
c1.metric("Most recent year", int(sub["anio"].max()))
if not ultimo.empty:
    lider = ultimo.loc[ultimo["valor"].idxmax()]
    c2.metric("Leading country (latest year)", lider["pais"],
              f"{lider['valor']:,.1f}")
    c3.metric("Average (latest year)", f"{ultimo['valor'].mean():,.1f}")

# --- Trend ---
st.subheader(f"Trend — {indicador}")
st.plotly_chart(graficos.grafico_tendencia(sub), use_container_width=True)

# --- Ranking ---
st.subheader(f"Ranking in {int(sub['anio'].max())}")
st.plotly_chart(graficos.grafico_ranking(sub, int(sub["anio"].max())),
                use_container_width=True)

# --- Compare two indicators ---
st.subheader("Compare two indicators")
inds = datos.indicadores_disponibles(df)
cc1, cc2 = st.columns(2)
ind_x = cc1.selectbox("Indicator X", inds, index=inds.index(indicador))
ind_y = cc2.selectbox("Indicator Y", inds, index=min(1, len(inds) - 1))
anio_cmp = st.slider("Comparison year", lo, hi, hi)
dfx = datos.filtrar(df, ind_x, paises, anio_cmp, anio_cmp)
dfy = datos.filtrar(df, ind_y, paises, anio_cmp, anio_cmp)
if not dfx.empty and not dfy.empty:
    st.plotly_chart(
        graficos.grafico_dispersion(dfx, dfy, anio_cmp, ind_x, ind_y),
        use_container_width=True)
else:
    st.info("Not enough data to compare in that year.")

# --- Download ---
st.download_button("⬇️ Download filtered data (CSV)",
                   sub.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_data.csv", mime="text/csv")

st.caption("Built by Anthony Guerrero · Data: World Bank (CC BY 4.0)")
