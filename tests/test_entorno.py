"""Pruebas iniciales del entorno de trabajo MICD103 (sin dataset)."""
import importlib

import numpy as np
import pandas as pd
import pytest


@pytest.mark.parametrize(
    "module",
    [
        "numpy", "pandas", "scipy", "statsmodels", "sklearn",
        "matplotlib", "seaborn", "plotly", "pytest", "jupyterlab",
        "ipykernel", "nbconvert",
    ],
)
def test_importacion(module):
    """Comprueba que cada dependencia puede importarse."""
    assert importlib.import_module(module) is not None


def test_vectorizacion_numpy():
    """Comprueba una operacion vectorizada reproducible."""
    vector = np.array([1, 2, 3])
    np.testing.assert_array_equal(vector * 2, np.array([2, 4, 6]))


def test_agregacion_pandas():
    """Comprueba una agregacion tabular basica."""
    tabla = pd.DataFrame({"grupo": ["A", "A", "B"], "valor": [1, 2, 3]})
    resultado = tabla.groupby("grupo")["valor"].sum().to_dict()
    assert resultado == {"A": 3, "B": 3}
