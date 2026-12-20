# Análisis estadístico y clasificación de diabetes

**De la preparación de datos a la evaluación de modelos de clasificación.**

Proyecto de **MICD103 · Universidad Nacional del Callao**

Autor: **Manuel Jhonnathan Abanto Flores**

Estudiamos asociaciones entre indicadores de salud y el estado autorreportado de **prediabetes o diabetes**. Después comparamos clasificadores y evaluamos sus aciertos y errores con una separación de entrenamiento, validación y prueba.

| Fuente original | Muestra preparada | Predictores | Clase positiva preparada |
|:---:|:---:|:---:|:---:|
| **253.680 respuestas** | **243.833 respuestas** | **21 variables** | **13,12 %** |

> **Qué encontrarás:** seis notebooks con cálculos, tablas, gráficos e interpretaciones. La única exportación del flujo es el CSV preparado; el resto de los resultados se consulta dentro de los cuadernos.

[Recorrido](#recorrido-del-proyecto) · [Resultados](#resultados-principales) · [Cómo ejecutarlo](#cómo-ejecutarlo) · [Datos](#datos-y-archivos-generados) · [Alcance](#alcance-del-análisis)

## Recorrido del proyecto

```mermaid
flowchart LR
    A["00 · Entorno"] --> B["01 · Auditoría"]
    B --> C["02 · Preparación"]
    C --> D["03 · Exploración"]
    D --> E["04 · Inferencia"]
    E --> F["05 · Modelamiento"]
```

| Paso | Notebook | Pregunta que responde |
|---|---|---|
| 00 | [Prueba del entorno](00_Prueba_Entorno.ipynb) | ¿Están disponibles las herramientas para trabajar? |
| 01 | [Carga y auditoría](01_Carga_Auditoria_Datos.ipynb) | ¿Qué contiene el archivo y qué calidad tienen sus registros? |
| 02 | [Limpieza y transformación](02_Limpieza_Transformacion.ipynb) | ¿Qué se conserva, qué se excluye y cómo se prepara la muestra? |
| 03 | [Análisis exploratorio](03_Analisis_Exploratorio.ipynb) | ¿Qué distribuciones y asociaciones aparecen? |
| 04 | [Inferencia estadística](04_Inferencia_Estadistica.ipynb) | ¿Cuánto difieren los grupos y qué evidencia aportan las pruebas? |
| 05 | [Modelamiento predictivo](05_Modelamiento_Predictivo.ipynb) | ¿Qué clasificador funciona mejor en validación y qué errores comete en prueba? |

Las tres comparaciones de inferencia priorizan hipertensión, índice de masa corporal y actividad física. El modelamiento utiliza **los 21 predictores**, no solo esas tres variables.

## Resultados principales

### Preparación de la muestra

- Se revisaron valores faltantes, dominios y perfiles repetidos. No fue necesario imputar nulos en los datos preparados.
- Se conservaron los perfiles idénticos porque no existe un identificador que permita afirmar que corresponden a la misma persona.
- El filtro IQR del índice de masa corporal excluyó **9.847 respuestas**, el **3,88 %**, fuera de los límites **13,5 a 41,5 kg/m²**.
- El preparado contiene **243.833 respuestas y 22 columnas**: 21 predictores y una clase objetivo. Los valores extremos excluidos no se consideran automáticamente errores clínicos.

### Inferencia: diferencias entre grupos

| Comparación | Prueba principal | Diferencia observada |
|---|---|---:|
| Hipertensión: sí menos no | Chi-cuadrado de independencia | **+17,47 puntos porcentuales** de clase positiva |
| Índice de masa corporal: clase 1 menos clase 0 | t de Welch | **+3,12 kg/m²** en el promedio |
| Actividad física: sí menos no | Chi-cuadrado de independencia | **−8,62 puntos porcentuales** de clase positiva |

El intervalo individual de Welch al 95 % va de **3,07 a 3,18 kg/m²**. Las tres pruebas aportan evidencia contra sus hipótesis nulas, interpretadas individualmente al 5 %, sin control conjunto del error. Estas comparaciones describen asociaciones y diferencias; no demuestran causalidad.

### Clasificación: selección y evaluación

Se compararon un modelo base, regresión logística, logística ponderada, árbol de decisión y Random Forest. La partición mantiene juntos los perfiles iguales de predictores para evitar coincidencias exactas entre conjuntos.

| Entrenamiento | Validación | Prueba |
|:---:|:---:|:---:|
| **146.318 respuestas** | **48.729 respuestas** | **48.786 respuestas** |
| Aprende los modelos | Elige modelo y umbral | Evalúa lo elegido |

**Random Forest obtuvo el mayor AP en validación: 0,4059.** El umbral que maximiza F1 en validación fue **0,228876**; después se mantuvo fijo para evaluar la prueba.

| Métrica en prueba | Random Forest | Qué resume |
|---|---:|---|
| AP | **0,4025** | Ordenamiento de los positivos mediante precisión y sensibilidad. |
| ROC-AUC | **0,8230** | Separación entre positivos y negativos mediante sus scores. |
| F1 | **0,4486** | Equilibrio entre precisión y sensibilidad con el corte elegido. |
| Sensibilidad | **58,75 %** | Positivos detectados entre los positivos reales. |
| Precisión | **36,29 %** | Positivos reales entre los casos marcados como positivos. |
| Exactitud | **81,10 %** | Proporción total de clasificaciones correctas. |

> **Lectura del resultado:** el bosque detecta aproximadamente 59 de cada 100 positivos reales, aunque todavía genera falsas alarmas y omite casos. El modelo base alcanza una exactitud del 86,91 % al marcar todos los casos como negativos, con sensibilidad del 0 %; por eso la comparación no se decide solo por exactitud.

## Cómo ejecutarlo

**Entorno verificado: Python 3.12.6.** Las dependencias directas están fijadas en [requirements.txt](requirements.txt).

Desde la carpeta del repositorio, en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

1. Descargar la versión **binaria completa, sin balancear**, del dataset indicado en [datos/README.md](datos/README.md).
2. Colocar el original en `datos/diabetes_binary_health_indicators_BRFSS2015.csv`.
3. Abrir la carpeta del repositorio en VS Code y seleccionar `.venv` como kernel.
4. Ejecutar los notebooks **de 00 a 05**, con **Restart & Run All** y un kernel nuevo en cada uno.

También puedes abrirlos con JupyterLab:

```powershell
.\.venv\Scripts\python.exe -m jupyter lab
```

El directorio de trabajo debe ser la carpeta que contiene los notebooks y `datos/`, para que funcionen las rutas relativas.

## Datos y archivos generados

```text
micd103-diabetes-analysis/
├── 00_Prueba_Entorno.ipynb
├── 01_Carga_Auditoria_Datos.ipynb
├── 02_Limpieza_Transformacion.ipynb
├── 03_Analisis_Exploratorio.ipynb
├── 04_Inferencia_Estadistica.ipynb
├── 05_Modelamiento_Predictivo.ipynb
├── datos/
│   ├── README.md
│   ├── diccionario_datos.csv
│   ├── diabetes_binary_health_indicators_BRFSS2015.csv  ← entrada local
│   └── diabetes_preparada.csv                         ← única salida generada
├── PLANTEAMIENTO.md
├── requirements.txt
├── README.md
└── .gitignore
```

- **Original:** entrada de auditoría y limpieza; no se modifica.
- **Diccionario:** describe las 22 variables y se conserva en Git porque limpieza y exploración lo necesitan.
- **Preparado:** lo genera el notebook 02 y lo utilizan 03, 04 y 05.
- **Tablas, figuras y métricas:** se muestran en los notebooks; no se exportan a CSV auxiliares, imágenes ni JSON.

Los dos CSV, el entorno virtual, las cachés y la carpeta del paper están excluidos de GitHub. Las instrucciones y el diccionario sí se incluyen. No se necesita una carpeta de resultados para ejecutar el proyecto.

## Alcance del análisis

La clase **0** corresponde a respuestas sin prediabetes ni diabetes reportadas; la clase **1** reúne prediabetes **o** diabetes autorreportadas.

Los datos describen un mismo momento y no incluyen las variables necesarias para incorporar el diseño complejo de la encuesta. El filtro IQR restringe la muestra analizada. Las asociaciones no prueban causalidad y el clasificador no predice la aparición futura de diabetes ni constituye un diagnóstico.

La prueba se consultó en versiones anteriores del trabajo: los resultados son una **evaluación interna exploratoria** y requieren validación independiente antes de considerar otra aplicación.

## Documentación y fuentes

- [Planteamiento del proyecto](PLANTEAMIENTO.md)
- [Instrucciones de los datos](datos/README.md)
- [Diabetes Health Indicators — Alex Teboul, Kaggle](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)
- [BRFSS 2015 — CDC](https://www.cdc.gov/brfss/annual_data/annual_2015.html)
