import re
import requests

# --- CONFIGURATION ---
# Replace with your HTM API endpoint if hosted separately
HTM_API_URL = "http://localhost:8501/api/classify"  

# --- CORE FUNCTIONS ---

def clean_text(text):
    """Removes punctuation and converts text to lowercase."""
    text = re.sub(r'[^\w\s]', '', text)
    return text.lower()

def get_digital_root(word):
    """Calculates the digital root of a word based on letter positions."""
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    total = sum(alphabet.index(char) + 1 for char in word if char in alphabet)
    while total > 9:
        total = sum(int(digit) for digit in str(total))
    return total

def classify_word(word):
    """Classifies a word into A, B, or C based on its digital root."""
    root = get_digital_root(word)
    if root in [3, 6, 9]:
        return "A (Spiritual/Creative)"
    elif root in [1, 4, 7]:
        return "B (Mental/Structure)"
    elif root in [2, 5, 8]:
        return "C (Emotional/Flow)"
    return "Unknown"

def analyze_text(text):
    """Analyzes a text block and returns its harmonic profile."""
    cleaned = clean_text(text)
    words = cleaned.split()
    
    profile = {
        "total_words": len(words),
        "classifications": {"A": 0, "B": 0, "C": 0, "Unknown": 0},
        "sequence": []
    }
    
    for word in words:
        category = classify_word(word)
        profile["sequence"].append((word, category))
        if "A" in category:
            profile["classifications"]["A"] += 1
        elif "B" in category:
            profile["classifications"]["B"] += 1
        elif "C" in category:
            profile["classifications"]["C"] += 1
        else:
            profile["classifications"]["Unknown"] += 1
            
    return profile

# --- API ENDPOINT FOR EI INTELLIGENCE ---

def handle_ei_payload(payload):
    """
    Handles incoming payload from EI INTELLIGENCE platform.
    Expected payload format: {"user_id": "...", "text": "..."}
    """
    text = payload.get("text", "")
    if not text:
        return {"error": "No text provided"}
        
    profile = analyze_text(text)
    
    # Example logic: Trigger reward if coherence threshold met
    total = profile["total_words"]
    if total > 0:
        a_ratio = profile["classifications"]["A"] / total
        # If > 40% spiritual/creative words, mark as high coherence
        profile["is_coherent"] = a_ratio > 0.40
    else:
        profile["is_coherent"] = False
        
    return profile

# --- TEST RUN ---
if __name__ == "__main__":
    sample_payload = {
        "user_id": "star_user_111",
        "text": "The breath is the key to unlocking the ancient codes of the soul."
    }
    result = handle_ei_payload(sample_payload)
    print("Integration Result:")
    print(result)
