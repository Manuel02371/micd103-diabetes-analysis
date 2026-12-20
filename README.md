# Indicadores de salud, prediabetes y diabetes

Trabajo de MICD103, Universidad Nacional del Callao. Autor: Manuel Jhonnathan Abanto Flores.

El proyecto analiza asociaciones entre indicadores de salud y la clase autorreportada de prediabetes o diabetes, y compara modelos de clasificación. Utiliza la versión binaria completa, sin balancear, del BRFSS 2015 derivado.

## Estructura

```text
00_Prueba_Entorno.ipynb
01_Carga_Auditoria_Datos.ipynb
02_Limpieza_Transformacion.ipynb
03_Analisis_Exploratorio.ipynb
04_Inferencia_Estadistica.ipynb
05_Modelamiento_Predictivo.ipynb
datos/
README.md
requirements.txt
.gitignore
```

Los cuadernos contienen su propio código y sus comprobaciones. No necesitan módulos de `src`, carpetas de pruebas, paper, documentación ni archivos de presentación.

## Preparar el entorno

Versiones fijadas en `requirements.txt`, verificadas con Python 3.12.6.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Abre **Trabajo Final** como carpeta de VS Code y selecciona su entorno Python como kernel. También puedes abrir los cuadernos con JupyterLab:

```powershell
.\.venv\Scripts\python.exe -m jupyter lab
```

El directorio de trabajo debe ser esta carpeta, donde está `datos/`.

## Datos de entrada

- `datos/diabetes_binary_health_indicators_BRFSS2015.csv`: archivo original, con 253.680 respuestas y 22 columnas.
- `datos/diccionario_datos.csv`: nombres y significado de las 22 variables.
- `datos/diabetes_preparada.csv`: muestra preparada por el notebook 02.
- `datos/manifest_preparacion.json`: registro local de preparación generado por 02; no es una entrada del modelamiento.

Los CSV original y preparado se mantienen localmente y están excluidos de Git. En una descarga nueva del repositorio, coloca el archivo original en `datos/` y ejecuta 02 para generar el preparado y su registro. El diccionario se conserva en el repositorio porque 02 y 03 lo necesitan; contiene descripciones de variables, no registros de respuestas. Los demás archivos de `datos/` y el entorno `.venv/` quedan excluidos.

Fuente: [Diabetes Health Indicators, Alex Teboul, Kaggle](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset), derivado de [BRFSS 2015, CDC](https://www.cdc.gov/brfss/annual_data/annual_2015.html).

## Orden de ejecución

Ejecuta los notebooks de 00 a 05, desde un kernel nuevo en cada uno, con **Restart & Run All**.

| Notebook | Qué hace |
|---|---|
| 00 | Comprueba librerías, vectorización y agrupación. |
| 01 | Lee el original y revisa estructura, dominios, nulos y perfiles repetidos. |
| 02 | Valida valores, compacta tipos y aplica el filtro IQR del índice de masa corporal. Guarda el preparado y su registro en `datos/`. |
| 03 | Describe la muestra preparada con tablas, correlaciones y gráficos. |
| 04 | Contrasta hipertensión, índice de masa corporal y actividad física frente a la clase positiva. |
| 05 | Prepara particiones, entrena candidatos, elige modelo y umbral en validación y evalúa sus errores. |

Una vez generado `datos/diabetes_preparada.csv`, 03 puede ejecutarse con ese archivo y el diccionario. Los cuadernos 04 y 05 leen únicamente el CSV preparado; no requieren resultados de otros análisis. Las tablas y figuras exportadas se generan automáticamente en `resultados/`, que está excluida de Git. Se puede retirar esa carpeta sin borrar las entradas del análisis.

## Decisiones y resultados

La clase 0 corresponde a respuestas sin prediabetes ni diabetes reportadas; la clase 1 reúne prediabetes o diabetes. La fuente original contiene 253.680 respuestas. El filtro IQR de 02 retira 9.847 respuestas con índice de masa corporal fuera de 13,5 a 41,5 y conserva 243.833. El preparado tiene 31.979 positivos, el 13,12 %. No se imputaron nulos y se conservaron perfiles repetidos por falta de identificador personal.

En inferencia se utiliza chi-cuadrado para hipertensión y actividad física, y Welch para la media del índice de masa corporal. Las decisiones se interpretan individualmente al 5 %, sin control conjunto del error. Las diferencias son +17,47 puntos porcentuales para hipertensión, -8,62 puntos para actividad física y +3,12 kg/m² para el índice de masa corporal. El intervalo individual de Welch al 95 % va de 3,07 a 3,18 kg/m².

El modelamiento mantiene juntos los perfiles iguales de predictores y separa 146.318 respuestas de entrenamiento, 48.729 de validación y 48.786 de prueba. Random Forest obtiene la mayor AP de validación, 0,4059. El máximo F1 de validación determina el umbral, 0,228876.

| Métrica en prueba de Random Forest | Valor |
|---|---:|
| AP | 0,4025 |
| ROC-AUC | 0,8230 |
| F1 | 0,4486 |
| Sensibilidad | 58,75 % |
| Precisión | 36,29 % |

## Alcance

Los datos son transversales y autorreportados, sin las variables del diseño complejo de encuesta. El filtro IQR delimita la muestra analizada. Las asociaciones no prueban causalidad, y el modelo clasifica el estado registrado, no la aparición futura de diabetes. La prueba fue consultada en versiones anteriores; el desempeño es una evaluación interna exploratoria y requiere validación independiente para otra aplicación.
