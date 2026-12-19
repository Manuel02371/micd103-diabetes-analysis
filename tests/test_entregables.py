"""Pruebas de los archivos versionables, sin acceso al dataset de encuestas."""
import json
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
R = ROOT/'resultados'


def lectura(p):
    return json.loads((R/p).read_text(encoding='utf-8'))


def test_notebook_integrado():
    nb=nbformat.read(ROOT/'MICD103_Analisis_Diabetes.ipynb',as_version=4)
    nbformat.validate(nb)
    celdas=[c for c in nb.cells if c.cell_type=='code']
    assert sum(c.source.startswith('%pip') for c in celdas)==1
    assert all(any(c.cell_type=='markdown' and c.source.startswith(f'## {i}.') for c in nb.cells) for i in range(1,7))
    for c in celdas:
        if not c.source.startswith('%pip'):
            compile(c.source,'notebook','exec')
            assert not any(o.output_type=='error' for o in c.outputs)


def test_trazabilidad_fuente():
    a=lectura('manifest_auditoria.json'); p=lectura('preparacion/manifest_preparacion.json')
    e=lectura('eda/manifest_eda.json'); i=lectura('inferencia/manifest_inferencia.json'); m=lectura('modelamiento/manifest_modelamiento.json')
    assert a['filas']==p['filas']==e['respuestas']==i['n']==m['filas']==253680
    assert a['sha256']==p['sha256_original']==i['sha256_original']==m['sha256_original']
    assert p['sha256_preparado']==e['sha256_datos_preparados']==i['sha256_preparado']==m['sha256_preparado']
    assert p['filas_eliminadas']==p['nulos_imputados']==p['extremos_recortados']==0


def test_diccionario_datos():
    d=pd.read_csv(ROOT/'datos/diccionario_datos.csv',encoding='utf-8-sig')
    assert len(d)==22 and d.variable.is_unique
    assert d.loc[d.rol=='Objetivo','variable'].tolist()==['Diabetes_binary']


def test_inferencia_contrastes():
    d=pd.read_csv(R/'inferencia/contrastes_principales.csv')
    assert set(d.id)=={'H1','H2','H3'}
    assert (d['ic95_inf']<=d.efecto).all() and (d.efecto<=d['ic95_sup']).all()
    assert (d.p_holm_cota_operativa<.05).all()


def test_modelo_seleccion_y_matriz():
    v=pd.read_csv(R/'modelamiento/metricas_validacion.csv')
    t=pd.read_csv(R/'modelamiento/metricas_prueba.csv'); m=lectura('modelamiento/manifest_modelamiento.json')
    elegido=v[v.modelo!='Baseline'].sort_values(['AP','F1'],ascending=False).iloc[0]
    assert elegido.modelo==m['modelo_elegido'] and np.isclose(elegido.umbral,m['umbral'])
    assert m['perfiles_compartidos']==0
    f=t[t.modelo==elegido.modelo].iloc[0]
    assert np.isclose(f.umbral,elegido.umbral)
    p=pd.read_csv(R/'modelamiento/particiones.csv')
    assert p.filas.sum()==253680 and f.TN+f.FP+f.FN+f.TP==p.loc[p.particion=='Prueba','filas'].iloc[0]
    assert np.isclose(f.recall,f.TP/(f.TP+f.FN))
    assert np.isclose(f.precision,f.TP/(f.TP+f.FP))
    assert np.isclose(f.F1,2*f.TP/(2*f.TP+f.FP+f.FN))


def test_dashboard_y_figuras():
    html=R/'eda/dashboard_eda.html'
    assert html.stat().st_size>1_000_000
    assert 'Plotly.newPlot' in html.read_text(encoding='utf-8')
    for carpeta,n in [('preparacion',2),('eda',7),('inferencia',5),('modelamiento',4)]:
        figuras=list((R/carpeta).glob('*.png'))
        assert len(figuras)==n
        assert all(f.read_bytes()[:8]==b'\x89PNG\r\n\x1a\n' for f in figuras)
