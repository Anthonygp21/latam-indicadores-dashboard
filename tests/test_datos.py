from src import datos

DF = datos.cargar_datos()


def test_cargar_datos():
    for c in ["pais", "anio", "indicador", "valor"]:
        assert c in DF.columns
    assert len(DF) > 1000


def test_listas_y_rango():
    inds = datos.indicadores_disponibles(DF)
    assert "GDP per Capita (USD)" in inds and inds == sorted(inds)
    paises = datos.paises_disponibles(DF)
    assert "Ecuador" in paises and len(paises) == 19
    lo, hi = datos.rango_anios(DF)
    assert lo <= 2005 and hi >= 2020


def test_filtrar():
    sub = datos.filtrar(DF, "GDP per Capita (USD)",
                        ["Ecuador", "Peru"], 2010, 2020)
    assert set(sub["pais"].unique()) <= {"Ecuador", "Peru"}
    assert sub["anio"].between(2010, 2020).all()
    assert (sub["indicador"] == "GDP per Capita (USD)").all()
    assert len(sub) > 0
