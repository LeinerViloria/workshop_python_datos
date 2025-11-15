"""
SEMANA 1: Fundamentos de Python + Primeros Análisis con Pandas
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("="*70)
print("SEMANA 1: INTRODUCCIÓN A PYTHON Y ANÁLISIS DE DATOS")
print("="*70)

# ============================================================================
# EJERCICIO 1: Tu Primer Análisis de Datos
# ============================================================================

print("\n" + "="*70)
print("EJERCICIO 1: ANÁLISIS DE VENTAS MENSUAL")
print("="*70)

# Cargar datos
ventas = pd.read_csv('../datos/ventas.csv')

# Exploración básica
print("\nPrimeras 5 filas:")
print(ventas.head())

print(f"\nTotal de registros: {len(ventas)}")
print(f"Columnas: {list(ventas.columns)}")

print("\nResumen estadístico:")
print(ventas.describe())

# Análisis por sucursal
ventas_sucursal = ventas.groupby('sucursal')['total'].sum()
print(f"\nVentas por sucursal:")
print(ventas_sucursal)

mejor_sucursal = ventas_sucursal.idxmax()
print(f"\nMejor sucursal: {mejor_sucursal}")
print(f"Total: ${ventas_sucursal[mejor_sucursal]:,.2f}")

# Visualización
plt.figure(figsize=(10, 6))
ventas_sucursal.plot(kind='bar', color='steelblue')
plt.title('Ventas por Sucursal', fontsize=16, fontweight='bold')
plt.xlabel('Sucursal')
plt.ylabel('Ventas ($)')
plt.xticks(rotation=0)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('../resultados/semana1_ventas_sucursal.png', dpi=300)
print("\n✅ Gráfico guardado: resultados/semana1_ventas_sucursal.png")
plt.show()

# ============================================================================
# EJERCICIO 2: Análisis de Inventario
# ============================================================================

print("\n" + "="*70)
print("EJERCICIO 2: ANÁLISIS DE INVENTARIO")
print("="*70)

inventario = pd.read_csv('../datos/inventario.csv')

# Valor del inventario
inventario['valor_total'] = inventario['stock'] * inventario['precio_unitario']

print("\nInventario:")
print(inventario.head(10))

# Análisis
total_inventario = inventario['valor_total'].sum()
print(f"\nValor total del inventario: ${total_inventario:,.2f}")

# Productos con bajo stock
bajo_stock = inventario[inventario['stock'] < 50]
print(f"\n⚠️ Productos con stock bajo (<50): {len(bajo_stock)}")
if len(bajo_stock) > 0:
    print(bajo_stock[['nombre', 'stock', 'categoria']])

# Valor por categoría
valor_categoria = inventario.groupby('categoria')['valor_total'].sum()
print(f"\nValor de inventario por categoría:")
print(valor_categoria)

# Visualización
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Gráfico 1: Stock por categoría
stock_categoria = inventario.groupby('categoria')['stock'].sum()
stock_categoria.plot(kind='bar', ax=axes[0], color='coral')
axes[0].set_title('Stock Total por Categoría', fontweight='bold')
axes[0].set_ylabel('Unidades')
axes[0].set_xlabel('')
axes[0].tick_params(axis='x', rotation=45)

# Gráfico 2: Valor por categoría
valor_categoria.plot(kind='pie', ax=axes[1], autopct='%1.1f%%')
axes[1].set_title('Valor del Inventario por Categoría', fontweight='bold')
axes[1].set_ylabel('')

plt.tight_layout()
plt.savefig('../resultados/semana1_inventario.png', dpi=300)
print("\n✅ Gráfico guardado: resultados/semana1_inventario.png")
plt.show()

# ============================================================================
# EJERCICIO 3: Control de Producción
# ============================================================================

print("\n" + "="*70)
print("EJERCICIO 3: CONTROL DE PRODUCCIÓN")
print("="*70)

produccion = pd.read_csv('../datos/produccion.csv')

# Calcular tasa de defectos
produccion['tasa_defectos'] = (
    produccion['unidades_defectuosas'] / 
    produccion['unidades_producidas'] * 100
)

# Clasificar calidad
def clasificar_calidad(tasa):
    if tasa < 3:
        return "Excelente"
    elif tasa < 5:
        return "Bueno"
    elif tasa < 7:
        return "Aceptable"
    else:
        return "Crítico"

produccion['clasificacion'] = produccion['tasa_defectos'].apply(clasificar_calidad)

print("\nProducción con clasificación:")
print(produccion.head(10))

# Análisis por turno
print("\nProducción promedio por turno:")
prod_turno = produccion.groupby('turno').agg({
    'unidades_producidas': 'mean',
    'tasa_defectos': 'mean'
}).round(2)
print(prod_turno)

# Alertas
criticos = produccion[produccion['clasificacion'] == 'Crítico']
if len(criticos) > 0:
    print(f"\n🚨 ALERTA: {len(criticos)} días con calidad crítica")
    print(criticos[['fecha', 'turno', 'tasa_defectos']])

print("\n✅ Análisis de Semana 1 completado")
print("="*70)
