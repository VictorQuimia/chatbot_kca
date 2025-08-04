# modules/telegram_module.py
import os
import time
import logging
import requests
from dotenv import load_dotenv
from modules.utils import conectar_db, conectar_redis
from modules.agent_module import agent_executor, prompt_template

load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"
redis_client = conectar_redis()

def get_updates(offset):
    url = f"{TELEGRAM_URL}/getUpdates"
    params = {'offset': offset, 'timeout': 10}
    try:
        return requests.get(url, params=params).json().get('result', [])
    except:
        return []

def send_message(chat_id, text):
    requests.post(f"{TELEGRAM_URL}/sendMessage", data={'chat_id': chat_id, 'text': text})

def handle_message(telegram_id, user_message):
    prompt_input = prompt_template.format(q=user_message)
    output = agent_executor.invoke({'input': prompt_input})
    respuesta = output['output']
    return respuesta

def main():
    logging.info("🚀 Bot iniciado...")
    offset = 0
    while True:
        updates = get_updates(offset)
        for update in updates:
            offset = update["update_id"] + 1
            telegram_id = str(update["message"]["chat"]['id'])
            user_message = update["message"]["text"]
            logging.info(f"🟢 Nuevo mensaje: {telegram_id}: {user_message}")
            respuesta = handle_message(telegram_id, user_message)
            send_message(telegram_id, respuesta)
        time.sleep(1)


#Logs para:
#Recepción de mensaje.
#Envío de respuesta.
#Registro en MySQL y Redis.

def handle_message(telegram_id, user_message):
    logging.info(f"📩 Nuevo mensaje de {telegram_id}: {user_message}")
    respuesta = handle_with_agent(telegram_id, user_message)
    logging.info(f"📤 Respuesta enviada a {telegram_id}: {respuesta[:60]}...")
    return respuesta
