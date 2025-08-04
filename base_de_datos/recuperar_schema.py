#### srip para recuperar schema de la base de datos #################
import os
import logging
import re
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# Configurar logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# Configurar conexión a la base de datos
DATABASE_URI = os.getenv("DATABASE_URI")  # Debe definirse en tu archivo .env
engine = create_engine(DATABASE_URI)
Session = sessionmaker(bind=engine)

# Configurar OpenAI para consultas SQL
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # Definir en .env
llm_sql = ChatOpenAI(model="gpt-4", temperature=0.2, openai_api_key=OPENAI_API_KEY)

# ---------------------- OBTENCIÓN DEL ESQUEMA DE LA BASE DE DATOS ----------------------

def get_database_name():
    """Obtiene el nombre de la base de datos en uso."""
    query = text("SELECT DATABASE();")
    with engine.connect() as conn:
        result = conn.execute(query)
        return result.scalar()

def get_tables(database_name):
    """Obtiene todas las tablas de la base de datos."""
    query = text(f"""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = '{database_name}';
    """)
    with engine.connect() as conn:
        return [row[0] for row in conn.execute(query).fetchall()]

def get_columns(database_name, table_name):
    """Obtiene las columnas y sus tipos de datos de una tabla."""
    query = text(f"""
        SELECT column_name, data_type, column_type, column_key 
        FROM information_schema.columns 
        WHERE table_schema = '{database_name}' 
        AND table_name = '{table_name}'
        ORDER BY ordinal_position;
    """)
    with engine.connect() as conn:
        return [dict(row._mapping) for row in conn.execute(query)]

def get_foreign_keys(database_name, table_name):
    """Obtiene las claves foráneas de una tabla y sus relaciones."""
    query = text(f"""
        SELECT column_name, referenced_table_name, referenced_column_name 
        FROM information_schema.key_column_usage 
        WHERE table_schema = '{database_name}' 
        AND table_name = '{table_name}'
        AND referenced_table_name IS NOT NULL;
    """)
    with engine.connect() as conn:
        return [dict(row._mapping) for row in conn.execute(query)]

def load_database_schema():
    """Carga el esquema completo de la base de datos en memoria para consultas más rápidas."""
    database_name = get_database_name()
    logging.info(f"📥 Cargando esquema de la base de datos: {database_name}")

    schema = {}
    tables = get_tables(database_name)

    for table in tables:
        schema[table] = {
            "columns": get_columns(database_name, table),
            "foreign_keys": get_foreign_keys(database_name, table)
        }

    return schema

# precarga schema 
SCHEMA = load_database_schema()

for table_name, table_info in SCHEMA.items():
    print(f"\n📂 Tabla: {table_name}")
    print("  📌 Columnas:")
    for col in table_info["columns"]:
        print(f"    - {col['column_name']} ({col['column_type']}) Key: {col['column_key'] or '---'}")

    if table_info["foreign_keys"]:
        print("  🔗 Claves Foráneas:")
        for fk in table_info["foreign_keys"]:
            print(f"    - {fk['column_name']} → {fk['referenced_table_name']}.{fk['referenced_column_name']}")
    else:
        print("  🔗 Claves Foráneas: Ninguna")
