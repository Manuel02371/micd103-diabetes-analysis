# MICD103 · Análisis de indicadores de diabetes y prediabetes

**Universidad Nacional del Callao | Maestría en Inteligencia Artificial y Ciencia de Datos | Grupo 9**
Autor: Manuel Jhonnathan Abanto Flores.

## Objetivo y alcance

Analizar las asociaciones entre indicadores de salud, estilo de vida y características sociodemográficas y el estado autorreportado de diabetes/prediabetes; comparar modelos de clasificación paramétricos y no paramétricos. La clase 1 agrupa prediabetes o diabetes; la clase 0 significa sin diabetes. Es un estudio transversal, no un sistema de diagnóstico clínico ni pronóstico de incidencia futura.

## Fuente y datos

- [Diabetes Health Indicators Dataset — Alex Teboul (Kaggle)](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset).
- [Encuesta original BRFSS 2015 — CDC](https://www.cdc.gov/brfss/annual_data/annual_2015.html).
- Archivo seleccionado: `diabetes_binary_health_indicators_BRFSS2015.csv`, versión binaria completa sin balancear. Tamaño: 22 738 154 bytes; SHA-256: `19f367e3e3350768f0c144c5d73ee5b355f67a57eaaa86ca7bd8aec594d8b1d0`.
- 253 680 observaciones, 21 predictores y una variable objetivo. Clase positiva: 35 346 (13.93%).
- La licencia del archivo Kaggle queda pendiente de confirmar; no se redistribuyen el CSV original ni el preparado. Descarga el archivo de la fuente en `datos/`. Véase [protocolo de datos](datos/README.md) y [diccionario](datos/diccionario_datos.csv).

## Ejecución local en Visual Studio Code

1. Clona el repositorio: `git clone https://github.com/Manuel02371/micd103-diabetes-analysis.git`.
2. Abre la carpeta del repositorio en VS Code, con extensiones Python y Jupyter. Descarga el CSV indicado en `datos/`.
3. Abre [MICD103_Analisis_Diabetes.ipynb](MICD103_Analisis_Diabetes.ipynb), elige tu kernel Python existente y presiona **Run All**. La primera celda de código instala las librerías directamente en ese kernel; no necesitas Google Colab. La modalidad local es la excepción elegida por el autor respecto de la guía; confirmar aceptación del docente.
4. Revisa los resultados y abre [dashboard interactivo HTML](resultados/eda/dashboard_eda.html) en el navegador tras descargarlo. El HTML contiene Plotly y funciona sin servidor.

Para reproducibilidad con versiones fijadas (opcional, no mezclar dependencias de otros proyectos):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest tests -q
```

Las pruebas no requieren CSV fuente. La validación integral de código sí exige el CSV y dependencias instaladas:

```powershell
.\.venv\Scripts\python.exe -m ipykernel install --user --name micd103-diabetes --display-name "Python MICD103 Diabetes"
.\.venv\Scripts\python.exe validar_entrega.py --kernel micd103-diabetes
```

El script construye y ejecuta el notebook en una copia local limpia que inicialmente contiene solo el CSV y el código, compara métricas con los resultados de referencia y genera evidencia.

## Estructura y metodología

| Archivo | Contenido / base académica |
|---|---|
| `MICD103_Analisis_Diabetes.ipynb` | Cuaderno integrado con seis secciones académicas y resultados ejecutados. |
| `00_Prueba_Entorno.ipynb` | Comprobación del entorno Python. |
| `01_Carga_Auditoria_Datos.ipynb` | Pandas/NumPy, diccionario y auditoría. |
| `02_Limpieza_Transformacion.ipynb` | Sesiones 6–8: dominios, IQR/Z-score, tipos, agregaciones, pivot, melt, merge, pipeline pre/post. |
| `03_Analisis_Exploratorio.ipynb` | Sesiones 9–12: descriptivos, correlaciones/VIF, Matplotlib, Seaborn y Plotly. |
| `04_Inferencia_Estadistica.ipynb` | Sesiones 9–10: Bayes, distribuciones, Monte Carlo/TLC, chi-cuadrado, Welch, Mann-Whitney, permutación y bootstrap. |
| `05_Modelamiento_Predictivo.ipynb` | Pipeline, baseline, logística/ponderada, árbol, Random Forest, odds ratios, evaluación y bootstrap. |
| `src/` y `tests/` | Funciones de preparación, integración y pruebas de calidad. |
| `resultados/` | CSV agregados, PNG de alta resolución, dashboard y manifiestos de trazabilidad. |
| `PLANTEAMIENTO.md` | Pregunta, objetivos e hipótesis del estudio. |
| `validar_entrega.py` | Validación integral y regeneración del cuaderno y evidencias. |

Los notebooks individuales permiten revisar cada fase. El notebook integrado es la pieza principal para entrega y sustentación. Las decisiones de Git, evidencias privadas y CSV se mantienen fuera del repositorio.

## Resultados principales

**Calidad:** 253 680 filas conservadas, 22 columnas, cero nulos y cero valores fuera de dominios básicos; 24 206 filas exactamente repetidas retenidas por falta de identificador personal. La conversión float64 → uint8 reduce memoria de 42.58 a 5.32 MiB (87.5%). Los extremos de IMC se identifican, no se eliminan sin evidencia.

**Inferencia:** bajo independencia y muestreo no ponderado, tres H0 se rechazan tras ajuste Holm al 5%. Intervalos marginales al 95%: hipertensión +18.41 puntos porcentuales (18.13, 18.69); diferencia de IMC +4.14 (4.06, 4.22); actividad física −9.53 puntos porcentuales (−9.89, −9.18). Las asociaciones no son causales. [Contrastes](resultados/inferencia/contrastes_principales.csv).

**Modelamiento:** separación de 152 105 / 50 607 / 50 968 filas (entrenamiento / validación / prueba), sin perfiles de predictores compartidos. Random Forest de 80 árboles obtiene mayor AP en validación (0.4286), con umbral fijo 0.2220. Resultados de prueba:

| Métrica | Baseline | Random Forest |
|---|---:|---:|
| Accuracy | 86.13% | 80.23% |
| Precisión | 0.00% | 37.47% |
| Sensibilidad | 0.00% | 63.52% |
| Especificidad | 100.00% | 82.93% |
| F1 | 0.0000 | 0.4713 |
| ROC-AUC | 0.5000 | 0.8285 |
| Average Precision | 0.1387 | 0.4301 |
| Brier | 0.1195 | 0.0968 |

Matriz de confusión: TN 36 403, FP 7 495, FN 2 579, TP 4 491. El baseline no identifica positivos pese a su alta exactitud. [Métricas de prueba](resultados/modelamiento/metricas_prueba.csv). [Métricas de validación](resultados/modelamiento/metricas_validacion.csv).

## Limitaciones y conclusión

La base BRFSS 2015 es transversal y autorreportada, sin ponderadores, unidades primarias, estratos ni identificador de persona en el archivo seleccionado. La muestra no representa automáticamente la prevalencia nacional ni a Perú. Los contrastes e IC asumen independencia, y los efectos no implican causalidad. El EDA y la inferencia previos usaron la fuente completa, aunque el modelo y umbral no se ajustaron en prueba. No existe validación externa; los indicadores contemporáneos pueden ser consecuencias o correlatos del estado. Random Forest mostró mejor AP en la comparación académica, pero su precisión y sensibilidad tienen limitaciones y no justifican uso clínico.

Los resultados de análisis y modelamiento están calculados. Pendientes: revisión técnica final en GitHub, artículo IMRYD y presentación.
