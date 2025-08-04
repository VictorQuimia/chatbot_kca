# main.py
from modules.utils import setup_logging
from modules.telegram_module import main

if __name__ == "__main__":
    setup_logging()
    logging.info("🚀 Iniciando Chatbot Inteligente KCA...")
    main()
