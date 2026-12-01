import pandas as pd
import plotly.express as px
import streamlit as st

# Configuración de la página
st.set_page_config(page_title='Vehículos en venta', page_icon='🚗', layout='wide')


@st.cache_data
def load_data():
    """Carga y prepara el dataset de anuncios de coches."""
    df = pd.read_csv('vehicles_us.csv')
    df['is_4wd'] = df['is_4wd'].fillna(0).astype(int)
    df['manufacturer'] = df['model'].str.split().str[0]
    return df


car_data = load_data()

# Encabezado
st.header('🚗 Panel de anuncios de venta de coches')
st.write(
    'Explora el dataset de anuncios de vehículos usados en EE. UU. '
    'Usa los botones y casillas para generar los gráficos.'
)

# Métricas generales
col1, col2, col3 = st.columns(3)
col1.metric('Anuncios', f'{len(car_data):,}')
col2.metric('Precio mediano', f'${car_data["price"].median():,.0f}')
col3.metric('Días publicados (mediana)', f'{car_data["days_listed"].median():.0f}')

st.divider()

# Vista de los datos
if st.checkbox('Mostrar tabla de datos'):
    st.dataframe(car_data.head(100))

# Filtro opcional de valores atípicos
remove_outliers = st.checkbox('Excluir el 1% de precios más altos (valores atípicos)', value=True)
data = car_data
if remove_outliers:
    data = car_data[car_data['price'] <= car_data['price'].quantile(0.99)]

st.divider()

# Histograma
st.subheader('Histograma')
hist_column = st.selectbox(
    'Variable para el histograma',
    ['odometer', 'price', 'model_year', 'days_listed'],
)
if st.button('Construir histograma'):
    st.write(f'Distribución de `{hist_column}`')
    fig = px.histogram(data, x=hist_column, nbins=60)
    st.plotly_chart(fig, width='stretch')

st.divider()

# Gráfico de dispersión
st.subheader('Gráfico de dispersión')
color_by = st.selectbox('Colorear por', ['condition', 'type', 'fuel', 'transmission'])
if st.button('Construir gráfico de dispersión'):
    st.write(f'Relación entre odómetro y precio, por `{color_by}`')
    fig = px.scatter(data, x='odometer', y='price', color=color_by, opacity=0.5)
    st.plotly_chart(fig, width='stretch')

st.divider()

# Comparación por fabricante
st.subheader('Tipos de vehículo por fabricante')
if st.checkbox('Mostrar gráfico por fabricante'):
    fig = px.histogram(data, x='manufacturer', color='type')
    fig.update_xaxes(categoryorder='total descending')
    st.plotly_chart(fig, width='stretch')
