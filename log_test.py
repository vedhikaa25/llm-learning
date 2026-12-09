import logging

logging.basicConfig(level=logging.ERROR, format="%(asctime)s %(levelname)s %(message)s")

logging.info("Server started")
logging.warning("Gemini was slow")
logging.error("Gemini call was failed")

