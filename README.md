# MICD103 - Diabetes Analysis

Trabajo final de la Maestría en Inteligencia Artificial y Ciencia de Datos, Universidad Nacional del Callao.

## Objetivo
Desarrollar un análisis estadístico reproducible y comparar modelos de clasificación de indicadores de diabetes, siguiendo las metodologías de programación, estadística y analítica de datos del curso MICD103.

## Estado
Fase 01: repositorio y entorno Python validados. Desarrollo y ejecución de notebooks en Visual Studio Code. Dataset definitivo pendiente de confirmación; aún no existen resultados de análisis.

## Entregables previstos
- Cuaderno Jupyter (.ipynb) ejecutable localmente en Visual Studio Code.
- Diccionario de datos y gráficos interactivos HTML.
- Artículo científico en formato IMRYD.
- Presentación para la sustentación.

## Entorno de trabajo

Visual Studio Code con las extensiones Python y Jupyter. Flujo validado por el autor: abrir el notebook con el kernel Python activo, ejecutar la celda inicial `%pip install` y luego todas las celdas. Se recomienda mantener un entorno aislado cuando resulte práctico.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest tests/test_entorno.py -q
```

Abrir `00_Prueba_Entorno.ipynb` en VS Code, instalar las librerías desde la primera celda y ejecutar todas las celdas. Los comandos anteriores y `requirements.txt` quedan como alternativa de reproducibilidad; no son necesarios para repetir la instalación en cada notebook. No se requiere Google Colab. La modalidad local es una excepción elegida por el autor a la plataforma citada en la guía; confirmar aceptación del docente. El entorno y la prueba no utilizan datos reales.

## Autor
Manuel Jhonnathan Abanto Flores - Grupo 9.
