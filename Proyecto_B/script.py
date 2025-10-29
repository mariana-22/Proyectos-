import pandas as pd
data = {
    'Nombre': ['Ana', 'Luis', 'Carlos'],
    'Edad': [23, 34, 29],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali']
}
df = pd.DataFrame(data)
print(df)
