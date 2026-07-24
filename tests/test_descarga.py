import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "descarga", pathlib.Path("scripts/01_descargar_datos.py"))
descarga = importlib.util.module_from_spec(spec)
spec.loader.exec_module(descarga)


def test_config():
    assert len(descarga.PAISES) == 19
    assert "ECU" in descarga.PAISES
    assert len(descarga.INDICADORES) == 8
    assert "NY.GDP.PCAP.CD" in descarga.INDICADORES


def test_descargar_estructura():
    df = descarga.descargar()
    for c in ["pais_iso3", "pais", "anio", "indicador_cod", "indicador", "valor"]:
        assert c in df.columns, f"falta {c}"
    assert len(df) > 1000
    assert df["valor"].notna().all()
    # los 8 indicadores deben devolver datos (evita codigos deprecados)
    assert set(df["indicador_cod"].unique()) == set(descarga.INDICADORES)
    assert df["anio"].between(2000, 2023).all()
