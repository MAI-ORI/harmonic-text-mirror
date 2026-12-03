# config.py
import os

BASE_DIR = "C:\\EI_SYSTEM"
DATA_DIR = os.path.join(BASE_DIR, "data")

# Local Llama 3.1 Server Configuration
LLAMA_API_URL = "http://localhost:8080/v1/chat/completions"
LLAMA_MODEL = "llama-3.1-8b-instruct"

# Harmonic Text Mirror Settings
ALPHABET_MAPPING = {
    'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8, 'i': 9,
    'j': 1, 'k': 2, 'l': 3, 'm': 4, 'n': 5, 'o': 6, 'p': 7, 'q': 8, 'r': 9,
    's': 1, 't': 2, 'u': 3, 'v': 4, 'w': 5, 'x': 6, 'y': 7, 'z': 8
}

# Ensure local directories exist
os.makedirs(DATA_DIR, exist_ok=True)
