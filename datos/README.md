# Datos del proyecto

## Archivos

- `diabetes_binary_health_indicators_BRFSS2015.csv`: versión binaria completa, sin balancear. Entrada de 01 y 02.
- `diccionario_datos.csv`: descripción y tipo de las 22 variables. Debe permanecer junto al original.
- `diabetes_preparada.csv`: salida de 02 y entrada de 03, 04 y 05.
- `manifest_preparacion.json`: registro de 02 con huellas, dimensiones y decisiones del preparado. Entrada de 05.

El original tiene 253.680 respuestas y 22 columnas. `Diabetes_binary` vale 0 para la clase sin diabetes y 1 para prediabetes o diabetes autorreportadas. Después del filtro IQR de índice de masa corporal quedan 243.833 respuestas.

## Obtener los datos

Descarga el archivo indicado de [Diabetes Health Indicators, Alex Teboul, Kaggle](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset) y colócalo en esta carpeta. La encuesta de referencia es [BRFSS 2015, CDC](https://www.cdc.gov/brfss/annual_data/annual_2015.html).

No concatenes las otras variantes del dataset. Los notebooks no modifican el CSV original. Su tamaño comprobado es 22.738.154 bytes y su SHA-256 es `19f367e3e3350768f0c144c5d73ee5b355f67a57eaaa86ca7bd8aec594d8b1d0`.

El original y el preparado están disponibles localmente, pero se excluyen de Git mediante `.gitignore`. Una vez descargado el original, ejecuta 02 para regenerar el preparado y `manifest_preparacion.json`. El diccionario y el registro JSON se conservan dentro de `datos/`.
