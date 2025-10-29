import pandas as usual_pd
# Filtrar filas según una condición
filtro = usual_pd[usual_pd['Edad'] > 30]

# Seleccionar columnas específicas
seleccion = usual_pd[['Nombre', 'Edad']]
