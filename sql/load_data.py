import os
import pandas as pd
from sqlalchemy import create_engine

# 1. Configuración explícita de las credenciales de la base de datos
DB_USER = 'root'
DB_PASSWORD = '1234567890'  # <--- Reemplaza esto con la contraseña que configuraste en tu servidor
DB_HOST = 'localhost'
DB_PORT = '3306'
DB_NAME = 'olist'

# 2. Construir la cadena de conexión con los parámetros explícitos

connection_string = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(connection_string)

# 3. Definir la ruta de los datos raw
path_raw = 'C:/Users/camil/Documents/Laburo/Portafolio/Olist/data/raw/'

# 4. Iterar y automatizar la carga de todas las tablas
if os.path.exists(path_raw):
    archivos = os.listdir(path_raw)
    
    for archivo in archivos:
        if archivo.endswith('.csv'):
            # Estandarizamos el nombre de la tabla quitando prefijos y sufijos del archivo
            nombre_tabla = archivo.replace('olist_', '').replace('_dataset', '').replace('.csv', '')
            
            print(f" Procesando: {nombre_tabla}...")
            
            # Los campos vacíos en NaN (NULL)
            df = pd.read_csv(os.path.join(path_raw, archivo))
            
            # Enviar el DataFrame limpio a MySQL de golpe

            
            df.to_sql(name=nombre_tabla, con=engine, if_exists='replace', index=False)
            
    print("Todo el dataset ha sido cargado con éxito en MySQL")
else:
    print(f" La ruta especificada no existe: {path_raw}")