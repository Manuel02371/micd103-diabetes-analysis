"""Construye el notebook académico integrado a partir de los módulos existentes."""
from copy import deepcopy
from pathlib import Path
import re

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
NOMBRE = 'MICD103_Analisis_Diabetes.ipynb'
INSTALACION = '%pip install numpy pandas scipy statsmodels scikit-learn matplotlib seaborn plotly threadpoolctl'


def construir(root=ROOT):
    """Genera las seis secciones y conserva una única celda de instalación."""
    v = nbf.v4
    c = [v.new_markdown_cell('''# MICD103 · Análisis estadístico y clasificación de indicadores de diabetes
**Universidad Nacional del Callao · Maestría en Inteligencia Artificial y Ciencia de Datos**

**Manuel Jhonnathan Abanto Flores · Grupo 9**

Cuaderno integrado reproducible en Visual Studio Code. Fuente: Diabetes Health Indicators Dataset (BRFSS 2015, Alex Teboul). La clase positiva agrupa prediabetes y diabetes autorreportadas. No es un diagnóstico ni una predicción de incidencia futura.

Abrir la carpeta del proyecto, colocar el CSV original en `datos/` siguiendo `datos/README.md`, elegir el kernel Python que ya funciona y ejecutar todas las celdas en orden. La instalación se realiza una sola vez; `requirements.txt` registra las versiones de referencia. No subir el CSV original ni el preparado.'''),
         v.new_markdown_cell('## 1. Planteamiento del problema'),
         v.new_markdown_cell((root/'PLANTEAMIENTO.md').read_text(encoding='utf-8').replace('# Planteamiento de investigación (propuesta)','### Planteamiento de investigación').replace('\n## ','\n### ').replace('Hipótesis propuestas (no contrastadas)','Hipótesis del estudio (contrastes en sección 4)').replace('No establecer conclusiones sin resultados.','Los resultados de los contrastes se presentan en la sección 4.')),
         v.new_code_cell(INSTALACION),
         v.new_code_cell('''import time
from pathlib import Path
from importlib.metadata import version
import json
import sys

_integracion_inicio = time.perf_counter()
_integracion_tiempos = {}
_integracion_paquetes = {p: version(p) for p in ['numpy','pandas','scipy','statsmodels','scikit-learn','matplotlib','seaborn','plotly','threadpoolctl']}
print('Python:', sys.version.split()[0])
print(_integracion_paquetes)''')]

    fases = [
        ('2. Carga, auditoría, limpieza y transformación', [('01_Carga_Auditoria_Datos.ipynb','Auditoría inicial'),('02_Limpieza_Transformacion.ipynb','Preparación de datos')]),
        ('3. Análisis exploratorio y visualización', [('03_Analisis_Exploratorio.ipynb','Análisis exploratorio')]),
        ('4. Inferencia estadística y remuestreo', [('04_Inferencia_Estadistica.ipynb','Inferencia')]),
        ('5. Modelamiento analítico y evaluación', [('05_Modelamiento_Predictivo.ipynb','Modelamiento')]),
    ]
    for titulo, fuentes in fases:
        c.append(v.new_markdown_cell('## '+titulo))
        for archivo, etapa in fuentes:
            n = nbf.read(root/archivo, as_version=4)
            c.append(v.new_code_cell('_integracion_etapa = time.perf_counter()'))
            for celda in n.cells:
                if celda.source.lstrip().startswith('%pip'):
                    continue
                copia = deepcopy(celda)
                if copia.cell_type == 'markdown':
                    copia.source = re.sub(r'^(#{1,5}) ',lambda m:'#'*min(len(m[1])+2,6)+' ',copia.source,flags=re.M)
                if copia.cell_type == 'code':
                    copia.outputs=[]
                    copia.execution_count=None
                    copia.metadata={}
                    # Conservar inspección estructural, no publicar filas de encuesta.
                    copia.source=copia.source.replace('df.head().iloc[:, :5]','df.dtypes.head().to_frame("tipo")')
                    copia.source=copia.source.replace('display(df.head())','display(df.dtypes.to_frame("tipo"))')
                    # HTML autocontenido está en resultados; evitar duplicar JS en el notebook.
                    copia.source=copia.source.replace('dashboard.show()', 'print("Dashboard disponible en resultados/eda/dashboard_eda.html")')
                c.append(copia)
            c.append(v.new_code_cell(f'_integracion_tiempos[{etapa!r}] = round(time.perf_counter()-_integracion_etapa,3)'))

    c.append(v.new_markdown_cell('''## 6. Conclusiones, limitaciones y reproducibilidad
La auditoría preserva todas las respuestas y reduce memoria sin modificar valores. El análisis exploratorio describe asociaciones; la inferencia contrasta las tres hipótesis bajo supuestos de independencia y sin ponderación. La comparación paramétrica/no paramétrica usa perfiles agrupados para evitar coincidencias entre particiones; AP de validación elige el modelo, F1 de validación fija el umbral y la evaluación de prueba se reporta sin reajustes.

**Limitaciones:** BRFSS 2015 transversal y autorreportado, sin identificador individual ni ponderadores/diseño muestral en el CSV seleccionado; la clase positiva combina prediabetes y diabetes. Se examinaron los datos completos previamente en EDA e inferencia; no hay validación externa ciega. Los resultados no se generalizan automáticamente a Perú ni tienen validez clínica. Los tamaños de efecto y métricas no establecen causalidad. Los valores siguientes se leen de los resultados generados por esta misma ejecución.'''))
    c.append(v.new_code_cell('''from pathlib import Path
import json
import pandas as pd
from IPython.display import display

_resultados = Path('resultados')
_a = json.loads((_resultados/'manifest_auditoria.json').read_text(encoding='utf-8'))
_p = json.loads((_resultados/'preparacion/manifest_preparacion.json').read_text(encoding='utf-8'))
_i = json.loads((_resultados/'inferencia/manifest_inferencia.json').read_text(encoding='utf-8'))
_m = json.loads((_resultados/'modelamiento/manifest_modelamiento.json').read_text(encoding='utf-8'))
assert _a['filas']==_p['filas']==_i['n']==_m['filas']==253680
assert _a['sha256']==_p['sha256_original']==_i['sha256_original']==_m['sha256_original']
assert _p['sha256_preparado']==_i['sha256_preparado']==_m['sha256_preparado']
assert _m['perfiles_compartidos']==0
print('Registros:', _a['filas'], '| Columnas:', _a['columnas'], '| Reducción de memoria:',_p['reduccion_memoria_pct'],'%')
display(pd.DataFrame(_i['hipotesis'])[['id','efecto','unidad','ic95_inf','ic95_sup','decision']].round(4))
display(pd.read_csv(_resultados/'modelamiento/metricas_prueba.csv')[['modelo','accuracy','precision','recall','especificidad','F1','ROC_AUC','AP','Brier']].round(4))
print('Modelo seleccionado:', _m['modelo_elegido'], '| Umbral:', round(_m['umbral'],4))
print('Dashboard: resultados/eda/dashboard_eda.html')
_integracion = {'filas':_a['filas'],'columnas':_a['columnas'],'sha256_original':_a['sha256'],'sha256_preparado':_p['sha256_preparado'],
    'modelo':_m['modelo_elegido'],'segundos_por_etapa':_integracion_tiempos,'segundos_calculo_total':round(time.perf_counter()-_integracion_inicio,3),
    'versiones':_integracion_paquetes,'memoria_antes_mib':_p['memoria_antes_mib'],'memoria_despues_mib':_p['memoria_despues_mib']}
(_resultados/'manifest_integracion.json').write_text(json.dumps(_integracion,ensure_ascii=False,indent=2),encoding='utf-8')
display(pd.Series(_integracion_tiempos,name='Segundos').to_frame())
print('Cuaderno integrado finalizado y evidencia exportada.')'''))
    nb=v.new_notebook(cells=c,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
    # IDs únicos, porque los módulos originales son notebooks independientes.
    for i,cell in enumerate(nb.cells):
        cell.id=f'micd103-{i:03d}'
        if cell.cell_type=='code' and not cell.source.startswith('%pip'):
            compile(cell.source,cell.id,'exec')
    nbf.validate(nb)
    return nb


if __name__=='__main__':
    nbf.write(construir(),ROOT/NOMBRE)
    print(NOMBRE)
