"""Pipeline de saneamiento BRFSS 2015 - MICD103, sesiones 6-8."""
import numpy as np
import pandas as pd

COLUMNAS = [
    "Diabetes_binary", "HighBP", "HighChol", "CholCheck", "BMI",
    "Smoker", "Stroke", "HeartDiseaseorAttack", "PhysActivity",
    "Fruits", "Veggies", "HvyAlcoholConsump", "AnyHealthcare",
    "NoDocbcCost", "GenHlth", "MentHlth", "PhysHlth", "DiffWalk",
    "Sex", "Age", "Education", "Income",
]
OBJETIVO = "Diabetes_binary"
ORDINALES = {"GenHlth": (1, 5), "Age": (1, 13),
             "Education": (1, 6), "Income": (1, 8)}
DIAS = {"MentHlth": (0, 30), "PhysHlth": (0, 30)}
BINARIAS = [c for c in COLUMNAS if c not in ORDINALES
            and c not in DIAS and c != "BMI"]
DOMINIOS = {**{c: (0, 1) for c in BINARIAS}, **ORDINALES, **DIAS}


def auditar(df: pd.DataFrame) -> pd.DataFrame:
    """Resume calidad por variable, sin cambiar registros."""
    if list(df.columns) != COLUMNAS:
        raise ValueError("El esquema no coincide con las 22 columnas esperadas")
    datos_num = df.apply(pd.to_numeric, errors="coerce")
    errores_tipo = df.notna() & datos_num.isna()
    invalidos = {}
    for col, (lo, hi) in DOMINIOS.items():
        x = datos_num[col]
        invalidos[col] = int((x.notna() &
                             (~x.between(lo, hi) | (x % 1 != 0))).sum())
    x = datos_num["BMI"]
    # 255 es la capacidad de uint8, no un límite clínico.
    invalidos["BMI"] = int((x.notna() &
                             ((x <= 0) | (x > 255) | (x % 1 != 0))).sum())
    return pd.DataFrame({
        "dtype": df.dtypes.astype(str), "nulos": df.isna().sum(),
        "no_convertibles": errores_tipo.sum(),
        "fuera_dominio": pd.Series(invalidos),
        "min": datos_num.min(), "max": datos_num.max(),
        "distintos": datos_num.nunique(),
    })


def preparar(df: pd.DataFrame) -> pd.DataFrame:
    """Convierte a uint8 tras verificar códigos, sin alterar valores.

    Si aparecen nulos o valores inválidos, detener el proceso y revisar
    el tratamiento; no imputar ni eliminar automáticamente.
    """
    calidad = auditar(df)
    errores = calidad[["nulos", "no_convertibles", "fuera_dominio"]].sum()
    if errores.any():
        raise ValueError(f"Revisar calidad antes del casteo: {errores.to_dict()}")
    limpio = df.apply(pd.to_numeric, errors="raise").astype("uint8")
    if limpio.shape != df.shape or not np.array_equal(
        limpio.to_numpy(), df.apply(pd.to_numeric, errors="raise").to_numpy()
    ):
        raise ValueError("El casteo alteró los datos")
    return limpio


def resumen_calidad(df: pd.DataFrame) -> pd.Series:
    """Métricas comparables de calidad y memoria."""
    calidad = auditar(df)
    return pd.Series({
        "filas": len(df), "columnas": df.shape[1],
        "nulos": int(calidad["nulos"].sum()),
        "no_convertibles": int(calidad["no_convertibles"].sum()),
        "fuera_dominio": int(calidad["fuera_dominio"].sum()),
        "filas_repetidas": int(df.duplicated().sum()),
        "clase_0": int((df[OBJETIVO] == 0).sum()),
        "clase_1": int((df[OBJETIVO] == 1).sum()),
        "memoria_mib": round(df.memory_usage(deep=True).sum() / 1024**2, 4),
    })


def auditar_atipicos_bmi(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Identifica extremos estadísticos IQR y Z-score, sin recortar."""
    x = df["BMI"].astype(float)
    q1, q3 = x.quantile([0.25, 0.75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    media, desv = x.mean(), x.std(ddof=0)
    z = (x - media) / desv if desv > 0 else pd.Series(0.0, index=x.index)
    iqr_flag = (x < lo) | (x > hi)
    z_flag = z.abs() > 3
    flags = pd.DataFrame({"iqr": iqr_flag, "zscore": z_flag}, index=df.index)
    tabla = pd.DataFrame([
        {"metodo": "IQR 1.5", "limite_inferior": lo,
         "limite_superior": hi, "marcados": int(iqr_flag.sum())},
        {"metodo": "Z-score |z| > 3", "limite_inferior": media - 3*desv,
         "limite_superior": media + 3*desv, "marcados": int(z_flag.sum())},
        {"metodo": "Coinciden ambos", "limite_inferior": np.nan,
         "limite_superior": np.nan, "marcados": int((iqr_flag & z_flag).sum())},
    ])
    tabla["porcentaje"] = (tabla["marcados"] / len(df) * 100).round(4)
    return tabla, flags


def agregar_edad(df: pd.DataFrame) -> pd.DataFrame:
    """Agrega por categoría de edad con denominadores explícitos."""
    grupos = df.groupby("Age", observed=True).agg(
        n=("Diabetes_binary", "size"),
        clase_positiva=("Diabetes_binary", "sum"),
        bmi_medio=("BMI", "mean"),
    )
    grupos["pct_positivo"] = 100 * grupos["clase_positiva"] / grupos["n"]
    return grupos.reset_index()
