# modules/utils.py
import logging
import os
import mysql.connector
import redis

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "chatbot.log")

def setup_logging():
    """Configura logging para todo el sistema"""
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)
    
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )
    logging.info("✅ Logging inicializado.")

# ------------------ CONEXIÓN MYSQL ------------------
def conectar_db():
    """Conexión a MySQL con logging"""
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="kcaconsulting"
        )
        logging.info("✅ Conectado a MySQL correctamente")
        return conn
    except mysql.connector.Error as e:
        logging.error(f"❌ Error de conexión MySQL: {e}")
        return None

# ------------------ CONEXIÓN REDIS ------------------
def conectar_redis():
    """Conexión a Redis con logging"""
    try:
        redis_client = redis.StrictRedis(
            host="localhost",
            port=6379,
            db=0,
            decode_responses=True
        )
        redis_client.ping()
        logging.info("✅ Conectado a Redis")
        return redis_client
    except redis.ConnectionError:
        logging.warning("⚠️ Redis no disponible, ejecutando sin caché")
        return None
