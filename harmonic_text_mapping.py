import string

# Define the English alphabet mapping to digital roots (1-9)
ENGLISH_MAPPING = {
    'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8, 'i': 9,
    'j': 1, 'k': 2, 'l': 3, 'm': 4, 'n': 5, 'o': 6, 'p': 7, 'q': 8, 'r': 9,
    's': 1, 't': 2, 'u': 3, 'v': 4, 'w': 5, 'x': 6, 'y': 7, 'z': 8
}

# Define the Hebrew alphabet mapping to digital roots (1-9)
HEBREW_MAPPING = {
    'א': 1, 'ב': 2, 'ג': 3, 'ד': 4, 'ה': 5, 'ו': 6, 'ז': 7, 'ח': 8, 'ט': 9,
    'י': 1, 'כ': 2, 'ל': 3, 'מ': 4, 'נ': 5, 'ס': 6, 'ע': 7, 'פ': 8, 'צ': 9,
    'ק': 1, 'ר': 2, 'ש': 3, 'ת': 4, 'ך': 5, 'ם': 6, 'ן': 7, 'ף': 8, 'ץ': 9
}

def get_digital_root(n):
    """Calculate the digital root of an integer."""
    if n == 0:
        return 0
    return 1 + (n - 1) % 9

def classify_word(word, mapping):
    """Classify a word into A, B, or C based on its digital root."""
    word_clean = ''.join(char for char in word.lower() if char in mapping)
    if not word_clean:
        return None
    
    total_value = sum(mapping[char] for char in word_clean)
    digital_root = get_digital_root(total_value)
    
    if digital_root in [3, 6, 9]:
        return 'A'
    elif digital_root in [1, 4, 7]:
        return 'B'
    elif digital_root in [2, 5, 8]:
        return 'C'
    return None

def process_text(text, mapping):
    """Process text and return classified words and counts."""
    # Remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    clean_text = text.translate(translator)
    
    words = clean_text.split()
    classified_words = []
    counts = {'A': 0, 'B': 0, 'C': 0}
    
    for word in words:
        category = classify_word(word, mapping)
        if category:
            classified_words.append((word, category))
            counts[category] += 1
            
    return classified_words, counts
