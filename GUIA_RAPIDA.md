# GUÍA RÁPIDA DE USO

## 🚀 Inicio Rápido

### 1. Instalar Dependencias
```bash
pip install -r requirements.txt
```

### 2. Verificar Instalación
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("✅ Todo instalado correctamente")
```

### 3. Cargar un Dataset
```python
import pandas as pd

df = pd.read_csv('datos/ventas.csv')
print(df.head())
```

## 📊 Comandos Básicos Esenciales

### Exploración de Datos
```python
# Ver primeras filas
df.head()

# Información del dataset
df.info()

# Estadísticas
df.describe()

# Valores nulos
df.isnull().sum()
```

### Filtrado
```python
# Filtrar por condición
df[df['columna'] > 100]

# Múltiples condiciones
df[(df['a'] > 10) & (df['b'] < 50)]
```

### Agrupación
```python
# Agrupar y sumar
df.groupby('categoria')['ventas'].sum()

# Múltiples agregaciones
df.groupby('categoria').agg({
    'ventas': ['sum', 'mean'],
    'unidades': 'count'
})
```

### Visualización
```python
import matplotlib.pyplot as plt

# Gráfico de barras
df.groupby('categoria')['ventas'].sum().plot(kind='bar')
plt.title('Ventas por Categoría')
plt.show()

# Histograma
df['precio'].hist(bins=20)
plt.show()
```

## 🔧 Atajos de Teclado en Jupyter

- `Shift + Enter`: Ejecutar celda
- `Ctrl + Enter`: Ejecutar sin avanzar
- `A`: Insertar celda arriba
- `B`: Insertar celda abajo
- `D + D`: Eliminar celda
- `M`: Cambiar a Markdown
- `Y`: Cambiar a código

## 💡 Tips Útiles

### 1. Ver todas las columnas
```python
pd.set_option('display.max_columns', None)
```

### 2. Formato de números
```python
pd.options.display.float_format = '{:,.2f}'.format
```

### 3. Guardar resultados
```python
# A CSV
df.to_csv('resultado.csv', index=False)

# A Excel
df.to_excel('resultado.xlsx', index=False)
```

### 4. Copiar para Excel
```python
df.to_clipboard()
```

## 🐛 Errores Comunes

**FileNotFoundError:**
```python
import os
print(os.getcwd())  # Ver directorio actual
```

**KeyError:**
```python
print(df.columns)  # Ver nombres exactos de columnas
```

**TypeError:**
Verificar tipos de datos:
```python
df.dtypes
```

## 📚 Recursos

- **Pandas Cheat Sheet**: https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf
- **Matplotlib Gallery**: https://matplotlib.org/stable/gallery/
- **Stack Overflow**: Para buscar errores específicos

## 🎯 Ejercicio de Verificación

Ejecuta este código para verificar que todo funciona:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Crear datos
df = pd.DataFrame({
    'categoria': ['A', 'B', 'C'] * 10,
    'ventas': np.random.randint(100, 1000, 30)
})

# Análisis
print(df.groupby('categoria')['ventas'].sum())

# Visualización
df.groupby('categoria')['ventas'].sum().plot(kind='bar')
plt.title('Test de Instalación')
plt.show()

print("✅ Todo funciona correctamente")
```
