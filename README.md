# Workshop: Python para Análisis de Datos
## De Principiante a Analista de Datos en 8 Semanas

### 📋 Información General

**Duración:** 8 semanas (40 horas totales)
**Modalidad:** 5 horas por semana
**Nivel:** Principiante a Intermedio
**Requisitos:** Ninguno

### 🎯 Objetivos

Al finalizar este workshop podrás:
- Programar en Python con confianza
- Manipular y limpiar datasets complejos
- Realizar análisis exploratorio de datos (EDA)
- Crear visualizaciones profesionales
- Aplicar estadística descriptiva e inferencial
- Automatizar reportes de datos

### 📁 Estructura del Repositorio

```
workshop_python_datos/
├── codigo/          # Scripts Python por semana
├── notebooks/       # Jupyter Notebooks interactivos
├── datos/           # Datasets de práctica
├── soluciones/      # Soluciones a ejercicios
├── presentaciones/  # Slides y material de apoyo
└── recursos/        # Documentación adicional
```

### 🚀 Instalación Rápida

```bash
# 1. Instalar Anaconda (recomendado)
# Descargar desde: https://www.anaconda.com/download

# 2. Crear ambiente virtual
conda create -n workshop_datos python=3.11
conda activate workshop_datos

# 3. Instalar dependencias
pip install pandas numpy matplotlib seaborn scipy jupyter

# 4. Iniciar Jupyter
jupyter notebook
```

### 📚 Contenido por Semana

#### Semana 1: Fundamentos + Primeros Análisis
- Python básico en contexto de datos
- Pandas para cargar y explorar datos
- Primera visualización
- **Proyecto:** Dashboard de producción

#### Semana 2: Pandas Profundo
- Manipulación avanzada de DataFrames
- Limpieza de datos reales
- Agregaciones y agrupaciones
- **Proyecto:** Análisis multi-sucursal

#### Semana 3: NumPy + Estadística
- Arrays multidimensionales
- Operaciones vectorizadas
- Estadística descriptiva completa
- **Proyecto:** Control estadístico de calidad

#### Semana 4: Visualización Avanzada
- Matplotlib profesional
- Seaborn para análisis estadístico
- Storytelling con datos
- **Proyecto:** Dashboard ejecutivo

#### Semana 5: Pruebas de Hipótesis
- A/B Testing
- T-test y ANOVA
- Interpretación de p-valores
- **Proyecto:** Optimización de procesos

#### Semana 6: SQL + Automatización
- Integración con bases de datos
- Consultas SQL desde Python
- Reportes automáticos
- **Proyecto:** Sistema de reportería

#### Semanas 7-8: Proyecto Final
- Sistema completo de análisis
- Pipeline de datos
- Dashboard interactivo
- Presentación ejecutiva

### 💻 Uso de los Materiales

#### Para Estudiantes:
1. Clona o descarga este repositorio
2. Sigue el contenido semana por semana
3. Completa los ejercicios en `notebooks/`
4. Compara con las soluciones en `soluciones/`

#### Para Instructores:
1. Usa los scripts en `codigo/` como guía
2. Adapta los ejercicios según tu audiencia
3. Los datasets están listos en `datos/`
4. Material de presentación en `presentaciones/`

### 📊 Datasets Incluidos

- **ventas.csv**: 180 días de transacciones
- **inventario.csv**: 20 productos con stock
- **produccion.csv**: 90 días de producción
- **clientes.csv**: 50 clientes
- **control_calidad.csv**: 1000 mediciones
- **datos_sucios.csv**: Dataset para limpieza

### 🔧 Solución de Problemas

**No se instala pandas:**
```bash
conda install pandas
```

**Error al cargar archivos:**
Verifica que estés en el directorio correcto:
```python
import os
print(os.getcwd())
```

**Gráficos no se muestran:**
```python
%matplotlib inline  # En Jupyter
plt.show()          # En scripts
```

### 📚 Recursos Adicionales

- [Documentación Pandas](https://pandas.pydata.org/docs/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/)
- [Seaborn Tutorial](https://seaborn.pydata.org/tutorial.html)
- [Real Python](https://realpython.com/)

### 🎓 Certificación

Para obtener el certificado:
- 70% de asistencia mínima
- Completar todos los proyectos semanales
- Presentar proyecto final
- Calificación mínima: 70/100

### 👥 Contribuciones

¿Encontraste un error o tienes sugerencias? 
- Abre un issue
- Envía un pull request
- Contacta al instructor

### 📧 Contacto

**Instructor:** [Tu Nombre]
**Email:** [tu@email.com]
**LinkedIn:** [tu-perfil]

---

**¡Bienvenido al workshop! 🚀📊🐍**
