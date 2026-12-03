# 🏐 MoneyVolley
 
**MoneyVolley** es un proyecto de análisis de datos inspirado en la filosofía de *Moneyball*, aplicado a la **Volleyball Nations League (VNL) 2025 Masculina**.
 
El objetivo es descubrir jugadores de alto rendimiento, analizar equipos, explorar estadísticas de partidos y generar rankings mediante técnicas de **Data Analytics**, **Visualización de Datos** y **Business Intelligence** utilizando Python y Streamlit.
 
---
 
# 🚀 Características
 
✅ Dashboard interactivo desarrollado con Streamlit
 
✅ Exploración de estadísticas de jugadores
 
✅ Comparación de equipos
 
✅ Análisis de partidos
 
✅ Ranking de MVP
 
✅ Detección de "Hidden Gems"
 
✅ Visualizaciones dinámicas con Plotly
 
✅ Métricas personalizadas inspiradas en Moneyball
 
---
 
# 📂 Estructura del Proyecto
 
```text
moneyvolley/
│
├── app.py
├── requirements.txt
│
├── player_stats.csv
├── team_stats.csv
├── match_stats.csv
│
└── pages/
├── 01_Overview.py
├── 02_Players.py
├── 03_Teams.py
├── 04_Matches.py
└── 05_MVP_Predictor.py
```
 
---
 
# 📊 Datasets
 
El proyecto utiliza tres archivos CSV:
 
## player_stats.csv
 
Contiene estadísticas individuales de cada jugador.
 
Ejemplos:
 
- Nombre del jugador
- Equipo
- Posición
- Puntos
- Ataques
- Bloqueos
- Aces
- Errores
 
---
 
## team_stats.csv
 
Contiene estadísticas agregadas por selección nacional.
 
Ejemplos:
 
- Equipo
- Victorias
- Derrotas
- Puntos
- Eficiencia ofensiva
- Eficiencia defensiva
 
---
 
## match_stats.csv
 
Contiene estadísticas de cada partido.
 
Ejemplos:
 
- Fecha
- Equipo local
- Equipo visitante
- Resultado
- Estadísticas del encuentro
 
---
 
# ⚙️ Instalación
 
## 1. Clonar el repositorio
 
```bash
git clone https://github.com/tu_usuario/moneyvolley.git
```
 
Entrar al proyecto:
 
```bash
cd moneyvolley
```
 
---
 
## 2. Crear entorno virtual (Opcional)
 
### Windows
 
```bash
python -m venv venv
venv\Scripts\activate
```
 
### Linux / Mac
 
```bash
python3 -m venv venv
 
source venv/bin/activate
```
 
---
 
## 3. Instalar dependencias
 
```bash
pip install -r requirements.txt
```
 
---
 
# ▶️ Ejecutar la aplicación
 
Desde la raíz del proyecto:
 
```bash
streamlit run app.py
```
 
Streamlit abrirá automáticamente una ventana del navegador.
 
Si no se abre:
 
```text
http://localhost:8501
```
 
---
 
# 📈 Secciones del Dashboard
 
## 📊 Overview
 
Resumen general del torneo:
 
- Total de jugadores
- Total de equipos
- Total de partidos
- Vista previa de los datasets
 
---
 
## 🏐 Players Analysis
 
Análisis interactivo de jugadores:
 
- Rankings
- Estadísticas descriptivas
- Top performers
- Comparación de métricas
 
---
 
## 🌎 Teams Analysis
 
Análisis de selecciones nacionales:
 
- Ranking de equipos
- Comparación de estadísticas
- Visualizaciones por país
 
---
 
## 🏆 Matches Analysis
 
Exploración de partidos:
 
- Distribuciones estadísticas
- Resultados
- Rendimiento de equipos
 
---
 
## ⭐ MVP Predictor
 
Genera un ranking dinámico de candidatos a MVP utilizando las métricas numéricas seleccionadas por el usuario.
 
---
 
# 🛠 Tecnologías Utilizadas
 
- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Matplotlib
- Seaborn
- Scikit-Learn
 
---
 
# 🎯 Inspiración
 
Este proyecto está inspirado en la metodología de análisis de datos presentada en la película:
 
**Moneyball (2011)**
 
Aplicando conceptos similares al voleibol profesional mediante métricas de rendimiento y visualización de datos.
 
---
 
# 📌 Futuras Mejoras
 
- Comparador avanzado de jugadores
- Radar charts
- Hidden Gems automáticos
- Ranking ELO de selecciones
- Predicción de MVP con Machine Learning
- Dashboard desplegado en Streamlit Community Cloud
- Exportación de rankings en Excel y PDF
 
---
 
# 👩‍💻 Autora
 
**Marisol Rivera Solorzano**
 
Python Developer • Data Analyst • Cybersecurity Instructor
  
---
 
# 📜 Licencia
 
Este proyecto se distribuye con fines educativos y de aprendizaje.
 
Puedes modificarlo y adaptarlo libremente para tu portafolio profesional.