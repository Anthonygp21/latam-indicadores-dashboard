"""Descarga indicadores socioeconomicos de America Latina (World Bank API)."""
from pathlib import Path
import requests
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "data" / "indicadores_latam.csv"

PAISES = {
    "ARG": "Argentina", "BOL": "Bolivia", "BRA": "Brasil", "CHL": "Chile",
    "COL": "Colombia", "CRI": "Costa Rica", "CUB": "Cuba",
    "DOM": "Republica Dominicana", "ECU": "Ecuador", "SLV": "El Salvador",
    "GTM": "Guatemala", "HND": "Honduras", "MEX": "Mexico", "NIC": "Nicaragua",
    "PAN": "Panama", "PRY": "Paraguay", "PER": "Peru", "URY": "Uruguay",
    "VEN": "Venezuela",
}

INDICADORES = {
    "NY.GDP.PCAP.CD": "PIB per capita (USD)",
    "NY.GDP.MKTP.KD.ZG": "Crecimiento del PIB (%)",
    "SP.POP.TOTL": "Poblacion total",
    "SP.DYN.LE00.IN": "Esperanza de vida (anios)",
    "SL.UEM.TOTL.ZS": "Desempleo (%)",
    "FP.CPI.TOTL.ZG": "Inflacion (%)",
    "IT.NET.USER.ZS": "Usuarios de internet (%)",
    "EN.GHG.CO2.PC.CE.AR5": "Emisiones de CO2 per capita (t)",
}


def descargar() -> pd.DataFrame:
    codigos_pais = ";".join(PAISES)
    filas = []
    for cod, nombre in INDICADORES.items():
        url = (f"https://api.worldbank.org/v2/country/{codigos_pais}"
               f"/indicator/{cod}?format=json&per_page=20000&date=2000:2023")
        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        if len(data) < 2 or data[1] is None:
            continue
        for r in data[1]:
            if r["value"] is None:
                continue
            iso3 = r.get("countryiso3code") or ""
            if iso3 not in PAISES:
                continue
            filas.append({
                "pais_iso3": iso3,
                "pais": PAISES[iso3],
                "anio": int(r["date"]),
                "indicador_cod": cod,
                "indicador": nombre,
                "valor": float(r["value"]),
            })
    return pd.DataFrame(filas)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df = descargar()
    df.sort_values(["indicador", "pais", "anio"]).to_csv(
        OUT, index=False, encoding="utf-8")
    print(f"[ok] {OUT.name}: {len(df)} filas, "
          f"{df['pais'].nunique()} paises, {df['indicador'].nunique()} indicadores")


if __name__ == "__main__":
    main()
