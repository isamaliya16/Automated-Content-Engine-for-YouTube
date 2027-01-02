import os, logging
from dotenv import load_dotenv
load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("engine")
TEXT_MODEL = os.getenv("TEXT_MODEL", "gpt-6-luna")
TRANSCRIBE_MODEL = os.getenv("TRANSCRIBE_MODEL", "gpt-transcribe")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///content.db")
OUTPUT_DIR = "generated"
EMBED_MODEL = os.getenv("EMBED_MODEL", "text-embedding-3-large")
CHROMA_DIR = os.getenv("CHROMA_DIR", "chroma_db")
