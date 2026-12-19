# Planteamiento de investigación (propuesta)

## Título
Análisis de indicadores de salud asociados al estado autorreportado de diabetes y prediabetes mediante inferencia estadística y modelos de clasificación: BRFSS 2015.

## Pregunta
¿Qué indicadores de salud, estilo de vida y características sociodemográficas se asocian con el estado autorreportado de diabetes/prediabetes y qué desempeño presentan diferentes modelos de clasificación sobre la muestra disponible?

## Objetivo general
Analizar las asociaciones entre indicadores de salud y el estado autorreportado de diabetes/prediabetes, y comparar modelos estadísticos de clasificación con evaluación reproducible.

## Objetivos específicos
1. Auditar, limpiar, transformar y describir los datos utilizando NumPy y pandas.
2. Explorar las distribuciones y relaciones entre indicadores mediante estadística descriptiva y visualizaciones estáticas e interactivas.
3. Contrastar hipótesis de asociación y diferencias entre grupos mediante inferencia, permutación e intervalos bootstrap, considerando tamaños de efecto.
4. Comparar regresión logística y Random Forest mediante métricas de clasificación apropiadas al desbalance y un procedimiento sin fuga de datos.
5. Interpretar resultados, supuestos y limitaciones, con un cuaderno reproducible en VS Code y documentación IMRYD.

## Hipótesis propuestas (no contrastadas)
- H0_1: la proporción positiva de diabetes/prediabetes es igual entre personas con y sin hipertensión; H1_1: difiere. Chi-cuadrado, tamaño de efecto e IC.
- H0_2: la media del IMC es igual entre las clases del objetivo; H1_2: difiere. Welch o permutación según supuestos, e IC bootstrap.
- H0_3: no existe asociación entre actividad física y estado autorreportado de diabetes/prediabetes; H1_3: existe asociación. Chi-cuadrado y tamaño de efecto.

Preespecificar alfa, multiplicidad, tamaños de efecto, supuestos y unidades después de confirmar los datos y antes de contrastar. No establecer conclusiones sin resultados.

## Alcance y límites
Estudio observacional transversal de encuesta BRFSS 2015. Clasificación de estado observado, no causalidad, diagnóstico clínico ni riesgo futuro. La proporción de la muestra limpia no equivale necesariamente a prevalencia nacional por ausencia de ponderadores muestrales en el archivo seleccionado; verificar esquema. Evitar generalizar a Perú. La guía del profesor pide inferencia antes del modelamiento y comparación paramétrica/no paramétrica. Confirmar requisitos específicos del Grupo 9 y plataforma VS Code con el profesor.
