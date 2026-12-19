"""Ejecuta el cuaderno desde una copia limpia, con dependencias ya instaladas.

Uso: python validar_entrega.py [--kernel NOMBRE]
No prepara instalaciones ni redistribuye datos; no necesita resultados previos.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import time

import nbformat
from nbclient import NotebookClient

from src.integrar import construir, NOMBRE, INSTALACION

ROOT = Path(__file__).resolve().parent
RAW = 'diabetes_binary_health_indicators_BRFSS2015.csv'
EXPECTED_SHA = '19f367e3e3350768f0c144c5d73ee5b355f67a57eaaa86ca7bd8aec594d8b1d0'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validar(kernel):
    fuente = ROOT / 'datos' / RAW
    assert fuente.is_file() and sha(fuente) == EXPECTED_SHA, 'CSV original incorrecto'
    nb = construir(ROOT)
    instalacion = next(c for c in nb.cells if c.cell_type=='code' and c.source==INSTALACION)
    instalacion.source = '# Validación: las dependencias ya están instaladas en el kernel seleccionado.'
    inicio = time.perf_counter()
    # Copia limpia privada, sin datos preparados, reportes, cachés ni archivos Git.
    privado = (ROOT/'documentacion').resolve()
    privado.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='micd103_validacion_',dir=privado) as directorio:
        limpio = Path(directorio).resolve()
        assert limpio.is_relative_to(privado)
        (limpio/'datos').mkdir()
        shutil.copy2(fuente,limpio/'datos'/RAW)
        shutil.copytree(ROOT/'src',limpio/'src',ignore=shutil.ignore_patterns('__pycache__'))
        assert not (limpio/'resultados').exists()
        assert not (limpio/'datos'/'diabetes_preparada.csv').exists()
        print('Validación desde copia limpia: comienza ejecución del cuaderno.',flush=True)
        def info(cell,cell_index):
            if cell.cell_type=='code': print(f'Celda {cell_index+1}/{len(nb.cells)}',flush=True)
        # Keep IPython history/runtime out of the user's global profile.
        entorno = {'IPYTHONDIR': str(limpio/'ipython'), 'JUPYTER_RUNTIME_DIR': str(limpio/'runtime')}
        anteriores = {k: os.environ.get(k) for k in entorno}
        for path in entorno.values():
            Path(path).mkdir()
        os.environ.update(entorno)
        try:
            client=NotebookClient(nb,timeout=300,kernel_name=kernel,resources={'metadata':{'path':str(limpio)}},on_cell_start=info)
            client.execute()
        finally:
            for k,valor in anteriores.items():
                if valor is None:
                    os.environ.pop(k,None)
                else:
                    os.environ[k]=valor
        assert sha(limpio/'datos'/RAW)==EXPECTED_SHA
        man=json.loads((limpio/'resultados'/'manifest_integracion.json').read_text(encoding='utf-8'))
        assert man['filas']==253680 and man['columnas']==22
        assert man['sha256_original']==EXPECTED_SHA
        assert sha(limpio/'datos'/'diabetes_preparada.csv')==man['sha256_preparado']
        previa=json.loads((ROOT/'resultados/modelamiento/manifest_modelamiento.json').read_text(encoding='utf-8'))
        nueva=json.loads((limpio/'resultados/modelamiento/manifest_modelamiento.json').read_text(encoding='utf-8'))
        assert previa['modelo_elegido']==nueva['modelo_elegido']
        assert abs(previa['umbral']-nueva['umbral'])<1e-8
        for a,b in zip(previa['prueba'],nueva['prueba'],strict=True):
            assert a['modelo']==b['modelo']
            for k in ['accuracy','precision','recall','F1','ROC_AUC','AP','Brier']:
                assert abs(a[k]-b[k])<1e-8,(k,a[k],b[k])
        assert (limpio/'resultados/eda/dashboard_eda.html').stat().st_size>1_000_000
        assert sha(fuente)==EXPECTED_SHA
        instalacion.source=INSTALACION
        instalacion.execution_count=None
        instalacion.outputs=[]
        nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
        nb.metadata.pop('widgets',None)
        # Las ejecuciones automatizadas pueden incluir rutas privadas en avisos.
        for c in nb.cells:
            if c.cell_type=='code':
                c.metadata.pop('execution',None)
                c.outputs=[o for o in c.outputs if not (o.output_type=='stream' and o.get('name')=='stderr')]
        nbformat.validate(nb)
        nbformat.write(nb,ROOT/NOMBRE)
        preparado = ROOT/'datos'/'diabetes_preparada.csv'
        if preparado.exists() and sha(preparado)!=man['sha256_preparado']:
            raise ValueError('CSV preparado previo distinto; revisar antes de reemplazar resultados')
        if not preparado.exists():
            shutil.copy2(limpio/'datos'/'diabetes_preparada.csv',preparado)
        shutil.copy2(limpio/'datos'/'diccionario_datos.csv',ROOT/'datos'/'diccionario_datos.csv')
        shutil.copytree(limpio/'resultados',ROOT/'resultados',dirs_exist_ok=True)
        man.update({'validacion':'copia limpia local con solo CSV fuente y código; dependencias preinstaladas',
                    'celdas_codigo_ejecutadas':sum(c.cell_type=='code' and c.execution_count is not None for c in nb.cells),
                    'segundos_validacion_total':round(time.perf_counter()-inicio,3),
                    'metricas_modelo_coinciden':True,'dashboard_html_generado':True})
        (ROOT/'resultados'/'validacion_entrega.json').write_text(json.dumps(man,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(man,ensure_ascii=False,indent=2),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kernel',default='python3')
    args=parser.parse_args()
    validar(args.kernel)
