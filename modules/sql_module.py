# modules/sql_module.py
import os
import re
import logging
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

DATABASE_URI = os.getenv("DATABASE_URI")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

engine = create_engine(DATABASE_URI)
Session = sessionmaker(bind=engine)

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0, openai_api_key=OPENAI_API_KEY)

def convert_natural_query_to_sql(user_query):
    """
    Convierte una consulta en lenguaje natural a SQL restringida al cliente
    """
    sql_prompt = f"""
    Convierte esta consulta a SQL para MySQL:
    "{user_query}"
    Solo devuelve el SQL listo para ejecutar, sin explicaciones.
    """
    sql_response = llm.invoke(sql_prompt).content.strip()
    sql_match = re.search(r"```sql\n(.*?)\n```", sql_response, re.DOTALL)
    sql_response = sql_match.group(1) if sql_match else sql_response
    return sql_response

def execute_sql_query(user_query):
    """Ejecuta una consulta SQL generada desde lenguaje natural"""
    sql_query = convert_natural_query_to_sql(user_query)
    try:
        with Session() as session:
            result = session.execute(text(sql_query)).fetchall()
        if not result:
            return "❌ No se encontraron datos."
        return [dict(row._mapping) for row in result]
    except Exception as e:
        logging.error(f"⚠️ Error ejecutando consulta SQL: {str(e)}")
        return "⚠️ Error al procesar la solicitud."


#logs para:
#Consulta recibida.
#SQL generado.

Errores de ejecución.
import logging

def execute_sql_query(user_query):
    logging.info(f"📝 Procesando consulta NL2SQL: {user_query}")
    sql_query = convert_natural_query_to_sql(user_query)
    logging.info(f"🔹 SQL Generado: {sql_query}")
    try:
        with Session() as session:
            result = session.execute(text(sql_query)).fetchall()
        if not result:
            logging.info("ℹ️ Consulta ejecutada, sin resultados.")
            return "❌ No se encontraron datos."
        logging.info(f"✅ Consulta exitosa, {len(result)} filas devueltas.")
        return [dict(row._mapping) for row in result]
    except Exception as e:
        logging.error(f"⚠️ Error ejecutando SQL: {e}")
        return "⚠️ Error al procesar la solicitud."
