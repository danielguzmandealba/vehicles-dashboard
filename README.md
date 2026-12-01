# 🚗 Panel de anuncios de venta de coches

Aplicación web interactiva para explorar un conjunto de datos de anuncios de venta de vehículos usados en EE. UU. Está hecha con **Streamlit** y **Plotly**, y desplegada en **Render**.

🔗 **Aplicación en línea:** https://vehicles-dashboard-exbs.onrender.com

## ¿Qué hace la aplicación?

- Muestra métricas generales del dataset: número de anuncios, precio mediano y días publicados.
- **Histograma** de la variable que elijas (odómetro, precio, año del modelo o días publicados), que se genera con un botón.
- **Gráfico de dispersión** de precio vs. odómetro, coloreado por condición, tipo, combustible o transmisión, que se genera con otro botón.
- Gráfico de tipos de vehículo por fabricante, que se muestra con una casilla de verificación.
- Casillas para ver la tabla de datos y para excluir los precios atípicos (el 1% más alto).

## Estructura del proyecto

```
├── notebooks/
│   └── EDA.ipynb        # Análisis exploratorio de datos
├── app.py               # Código de la aplicación web
├── requirements.txt     # Librerías necesarias
├── vehicles_us.csv      # Dataset
└── README.md
```

## Cómo ejecutarla localmente

```bash
python -m venv vehicles_env
vehicles_env\Scripts\activate        # Windows
# source vehicles_env/bin/activate   # Mac / Linux
pip install -r requirements.txt
streamlit run app.py
```

## Herramientas

Python · pandas · Plotly · Streamlit · Git/GitHub · Render
