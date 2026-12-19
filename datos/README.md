# Fuente de datos - Diabetes Health Indicators

## Archivo elegido
`diabetes_binary_health_indicators_BRFSS2015.csv`.

- Autor de la preparación del dataset: Alex Teboul.
- Fuente: https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset
- Fuente original de la encuesta: CDC BRFSS 2015, https://www.cdc.gov/brfss/annual_data/annual_2015.html
- Documentación complementaria: https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators
- Dimensiones documentadas: 253 680 filas, 21 predictores y una variable objetivo. Verificar al cargar el CSV.
- `Diabetes_binary`: 0 = sin diabetes y 1 = prediabetes o diabetes. Datos transversales autorreportados, no incidencia futura ni diagnóstico clínico.
- Selección: versión completa no balanceada. No concatenar las tres variantes del dataset; son versiones derivadas del mismo estudio.
- Licencia: verificar la ficha original de Kaggle antes de redistribuir el CSV. El archivo original permanece local y excluido por `.gitignore`.

## Protocolo de carga
Descargar exclusivamente el archivo seleccionado y colocarlo en esta carpeta. No modificar el original. Registrar tamaño, hash SHA-256, esquema, formas y distribución de clases tras la carga. El diccionario de datos se construirá al validar las columnas y los dominios.

Estado: CSV descargado por Manuel y validado el 19/12/2026. 22,738,154 bytes; SHA-256 19f367e3e3350768f0c144c5d73ee5b355f67a57eaaa86ca7bd8aec594d8b1d0. 253,680 filas y 22 columnas. Sin nulos ni valores fuera de dominios básicos comprobados. 24,206 filas exactamente repetidas (conservar inicialmente; sin identificador de persona). Clases: 0 = 218,334 (86.07%); 1 = 35,346 (13.93%). Evidencias agregadas en resultados/ y diccionario en datos/. Licencia pendiente de confirmación.
