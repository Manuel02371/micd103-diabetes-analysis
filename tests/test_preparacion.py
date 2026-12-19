"""Pruebas unitarias de saneamiento con datos sintéticos."""
import numpy as np
import pandas as pd
import pytest
from src.preparacion import COLUMNAS, auditar, preparar, auditar_atipicos_bmi, resumen_calidad


@pytest.fixture
def muestra():
    base = dict.fromkeys(COLUMNAS, 0.0)
    base.update(BMI=25.0, GenHlth=3.0, Age=5.0, Education=4.0, Income=3.0)
    otra = {**base, "Diabetes_binary": 1.0, "BMI": 42.0}
    return pd.DataFrame([base, base, otra], columns=COLUMNAS)


def test_conserva_valores_filas_y_duplicados(muestra):
    limpio = preparar(muestra)
    assert limpio.shape == muestra.shape
    assert set(limpio.dtypes.astype(str)) == {"uint8"}
    assert np.array_equal(limpio.to_numpy(), muestra.to_numpy())
    assert limpio.duplicated().sum() == muestra.duplicated().sum() == 1
    assert set(muestra.dtypes.astype(str)) == {"float64"}


@pytest.mark.parametrize("col,valor", [
    ("BMI", np.nan), ("HighBP", 2), ("Age", 1.5), ("BMI", 300)
])
def test_rechaza_valor_invalido(muestra, col, valor):
    muestra.loc[0, col] = valor
    with pytest.raises(ValueError, match="Revisar calidad"):
        preparar(muestra)


def test_atipicos_solo_diagnostico(muestra):
    original = muestra.copy(deep=True)
    reporte, flags = auditar_atipicos_bmi(muestra)
    assert len(reporte) == 3
    assert len(flags) == len(muestra)
    pd.testing.assert_frame_equal(muestra, original)


def test_resumen_pre_post(muestra):
    antes = resumen_calidad(muestra)
    despues = resumen_calidad(preparar(muestra))
    assert antes["filas"] == despues["filas"]
    assert antes["clase_1"] == despues["clase_1"]
    assert despues["memoria_mib"] <= antes["memoria_mib"]
