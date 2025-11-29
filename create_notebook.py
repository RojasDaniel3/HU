import nbformat as nbf
from nbformat.v4 import new_notebook, new_code_cell, new_markdown_cell

# Crear un nuevo notebook
nb = new_notebook()

# Celda de markdown para el título
nb.cells.append(new_markdown_cell("""# Análisis Exploratorio de Datos - Ventas

Este notebook realiza un análisis exploratorio de datos (EDA) sobre el archivo `ventas_clean_final.csv`, que contiene información de ventas con las siguientes columnas:
- Ciudad
- fecha
- Producto
- Tipo_Producto
- Cantidad
- Precio_Unitario
- Tipo_Venta
- Tipo_Cliente
- Descuento
- Costo_Envio
- Total"""))

# Celda de código para importar librerías
nb.cells.append(new_code_cell("""# Importar librerías necesarias
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configurar estilo de gráficos
plt.style.use('seaborn-v0_8')
sns.set_palette('husl')"""))

# Celda para cargar el dataset
nb.cells.append(new_code_cell("""# Cargar el dataset
df = pd.read_csv('ventas_clean_final.csv')

# Mostrar las primeras filas
print("Primeras 5 filas del dataset:")
df.head()"""))

# Celda para información general
nb.cells.append(new_code_cell("""# Información general del dataset
print("Información del dataset:")
df.info()

print("\\nEstadísticas descriptivas:")
df.describe()"""))

# Celda para verificar valores nulos y duplicados
nb.cells.append(new_code_cell("""# Verificar valores nulos
print("Valores nulos por columna:")
df.isnull().sum()

# Verificar duplicados
print(f"\\nNúmero de filas duplicadas: {df.duplicated().sum()}")"""))

# Celda para convertir fecha
nb.cells.append(new_code_cell("""# Convertir fecha a datetime
df['fecha'] = pd.to_datetime(df['fecha'])

# Verificar tipos de datos después de la conversión
df.dtypes"""))

# Celda de markdown para análisis univariado
nb.cells.append(new_markdown_cell("## Análisis Univariado"))

# Celda para distribución de variables numéricas
nb.cells.append(new_code_cell("""# Distribución de variables numéricas
numeric_cols = ['Cantidad', 'Precio_Unitario', 'Descuento', 'Costo_Envio', 'Total']

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.ravel()

for i, col in enumerate(numeric_cols):
    if i < len(axes):
        sns.histplot(df[col], ax=axes[i], kde=True)
        axes[i].set_title(f'Distribución de {col}')

plt.tight_layout()
plt.show()"""))

# Celda para análisis de variables categóricas
nb.cells.append(new_code_cell("""# Análisis de variables categóricas
categorical_cols = ['Ciudad', 'Producto', 'Tipo_Producto', 'Tipo_Venta', 'Tipo_Cliente']

for col in categorical_cols:
    print(f"\\nDistribución de {col}:")
    print(df[col].value_counts().head(10))

    plt.figure(figsize=(10, 6))
    df[col].value_counts().head(10).plot(kind='bar')
    plt.title(f'Distribución de {col}')
    plt.xticks(rotation=45)
    plt.show()"""))

# Celda de markdown para análisis bivariado
nb.cells.append(new_markdown_cell("## Análisis Bivariado"))

# Celda para matriz de correlación
nb.cells.append(new_code_cell("""# Matriz de correlación
correlation_matrix = df[numeric_cols].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('Matriz de Correlación')
plt.show()"""))

# Celda para ventas por ciudad
nb.cells.append(new_code_cell("""# Total de ventas por ciudad
ventas_por_ciudad = df.groupby('Ciudad')['Total'].sum().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
ventas_por_ciudad.head(10).plot(kind='bar')
plt.title('Top 10 Ciudades por Total de Ventas')
plt.ylabel('Total Ventas')
plt.xticks(rotation=45)
plt.show()"""))

# Celda para top 5 productos más vendidos
nb.cells.append(new_code_cell("""# Top 5 productos más vendidos
ventas_por_producto = df.groupby('Producto')['Total'].sum().sort_values(ascending=False)
top_5_productos = ventas_por_producto.head(5)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_5_productos.values, y=top_5_productos.index, palette='viridis')
plt.title('Top 5 Productos Más Vendidos')
plt.xlabel('Total Ventas')
plt.ylabel('Producto')
plt.show()"""))

# Celda para ventas por tipo de venta
nb.cells.append(new_code_cell("""# Ventas por tipo de venta
ventas_por_tipo_venta = df.groupby('Tipo_Venta')['Total'].sum()

plt.figure(figsize=(8, 6))
ventas_por_tipo_venta.plot(kind='pie', autopct='%1.1f%%')
plt.title('Distribución de Ventas por Tipo de Venta')
plt.ylabel('')
plt.show()"""))

# Celda para ventas por tipo de cliente
nb.cells.append(new_code_cell("""# Ventas por tipo de cliente
ventas_por_tipo_cliente = df.groupby('Tipo_Cliente')['Total'].sum()

plt.figure(figsize=(8, 6))
ventas_por_tipo_cliente.plot(kind='pie', autopct='%1.1f%%')
plt.title('Distribución de Ventas por Tipo de Cliente')
plt.ylabel('')
plt.show()"""))

# Celda de markdown para análisis temporal
nb.cells.append(new_markdown_cell("## Análisis Temporal"))

# Celda para ventas a lo largo del tiempo
nb.cells.append(new_code_cell("""# Ventas a lo largo del tiempo
ventas_por_fecha = df.groupby('fecha')['Total'].sum()

plt.figure(figsize=(14, 6))
ventas_por_fecha.plot()
plt.title('Evolución de Ventas a lo Largo del Tiempo')
plt.ylabel('Total Ventas')
plt.xlabel('Fecha')
plt.show()"""))

# Celda para distribución de ventas por mes
nb.cells.append(new_code_cell("""# Distribución de ventas por mes
df['mes'] = df['fecha'].dt.to_period('M')
ventas_mensuales = df.groupby('mes')['Total'].sum()

plt.figure(figsize=(12, 6))
sns.barplot(x=ventas_mensuales.index.astype(str), y=ventas_mensuales.values, palette='Blues_d')
plt.title('Distribución de Ventas por Mes')
plt.ylabel('Total Ventas')
plt.xlabel('Mes')
plt.xticks(rotation=45)
plt.show()"""))

# Celda para comparativa ventas año actual vs anterior
nb.cells.append(new_code_cell("""# Comparativa ventas año actual vs anterior
df['año'] = df['fecha'].dt.year
ventas_por_año = df.groupby('año')['Total'].sum()

plt.figure(figsize=(8, 6))
sns.barplot(x=ventas_por_año.index.astype(str), y=ventas_por_año.values, palette='Set2')
plt.title('Comparativa Ventas Año Actual vs Anterior')
plt.ylabel('Total Ventas')
plt.xlabel('Año')
plt.show()"""))

# Celda para métricas descriptivas
nb.cells.append(new_code_cell("""# Calcular métricas descriptivas
print("Métricas descriptivas de 'Total':")
print(f"Media: ${df['Total'].mean():,.2f}")
print(f"Mediana: ${df['Total'].median():,.2f}")
print(f"Desviación estándar: ${df['Total'].std():,.2f}")
print(f"Mínimo: ${df['Total'].min():,.2f}")
print(f"Máximo: ${df['Total'].max():,.2f}")"""))

# Celda de markdown para conclusiones
nb.cells.append(new_markdown_cell("## Conclusiones e Insights"))

# Celda para resumen estadístico
nb.cells.append(new_code_cell("""# Resumen estadístico
print("Resumen del Análisis:")
print(f"Total de registros: {len(df)}")
print(f"Total de ventas: ${df['Total'].sum():,.2f}")
print(f"Promedio de venta: ${df['Total'].mean():,.2f}")
print(f"Ciudad con más ventas: {ventas_por_ciudad.index[0]}")
print(f"Producto más vendido: {ventas_por_producto.index[0]}")
print(f"Tipo de venta más común: {df['Tipo_Venta'].mode()[0]}")
print(f"Tipo de cliente más común: {df['Tipo_Cliente'].mode()[0]}")"""))

# Celda para insights
nb.cells.append(new_code_cell("""# Insights del Análisis
print("Insights clave:")
print("- La distribución de ventas muestra variabilidad mensual, con picos en ciertos periodos.")
print("- Los productos más vendidos concentran una porción significativa del total de ventas.")
print("- Comparando años, se observa [tendencia positiva/negativa] en las ventas.")
print("- Las métricas descriptivas indican una dispersión considerable en los montos de venta.")
print("- Recomendaciones: Enfocarse en promociones para productos top, optimizar canales de venta según tipo de cliente.")"""))

# Guardar el notebook
nbf.write(nb, 'analisis_exploratorio_final.ipynb')

print("Notebook 'analisis_exploratorio_final.ipynb' creado exitosamente.")
