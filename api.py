import os
from typing import List, Dict, Optional
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
import uvicorn

# Import your existing Harmonic Text Mapping logic
# Ensure 'harmonic_text_mapping.py' is in the same directory or Python path
try:
    from harmonic_text_mapping import (
        classify_word,
        calculate_digital_root,
        get_alphabet_mapping
    )
except ImportError:
    # Fallback placeholder functions if the script is not yet present
    def classify_word(word: str, mapping: dict) -> str:
        return "A"  # Placeholder
    def calculate_digital_root(n: int) -> int:
        return n % 9 or 9
    def get_alphabet_mapping(lang: str) -> dict:
        return {}

# Initialize FastAPI App
app = FastAPI(
    title="Harmonic Text Mapping API",
    description="Production-grade microservice for harmonic text classification and symbolic resonance analysis.",
    version="1.0.0"
)

# --- Request & Response Models ---

class TextAnalysisRequest(BaseModel):
    text: str = Field(..., min_length=1, description="The input text to analyze.")
    language: str = Field("english", description="The language mapping to use (e.g., 'english', 'hebrew').")

class WordAnalysisResult(BaseModel):
    word: str
    cleaned_word: str
    digital_root: int
    classification: str

class TextAnalysisResponse(BaseModel):
    original_text: str
    language_used: str
    words_analyzed: List[WordAnalysisResult]
    harmonic_sequence: str = Field(..., description="The resulting sequence of A, B, and C classifications.")
    coherence_score: float = Field(..., description="Calculated coherence ratio of the text.")

# --- Helper Functions ---

def clean_word(word: str) -> str:
    """Removes punctuation and converts word to lowercase."""
    return ''.join(char for char in word if char.isalnum()).lower()

# --- API Endpoints ---

@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    """Simple health check endpoint for monitoring."""
    return {"status": "healthy", "service": "harmonic-text-mapping-api"}

@app.post("/analyze", response_model=TextAnalysisResponse, status_code=status.HTTP_200_OK)
def analyze_text(request: TextAnalysisRequest):
    """
    Analyzes input text and returns its harmonic classification, 
    digital roots, and overall coherence sequence.
    """
    # 1. Retrieve the requested language mapping
    mapping = get_alphabet_mapping(request.language.lower())
    if not mapping:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Language mapping '{request.language}' is not supported or is empty."
        )

    # 2. Split text into words
    raw_words = request.text.split()
    if not raw_words:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Input text contains no analyzable words."
        )

    words_analyzed = []
    sequence_list = []

    # 3. Process each word
    for word in raw_words:
        cleaned = clean_word(word)
        if not cleaned:
            continue  # Skip words that are purely punctuation

        # Calculate digital root of the word based on mapping
        char_values = [mapping.get(char, 0) for char in cleaned]
        word_sum = sum(char_values)
        dig_root = calculate_digital_root(word_sum) if word_sum > 0 else 0

        # Classify the word
        classification = classify_word(cleaned, mapping)
        sequence_list.append(classification)

        words_analyzed.append(WordAnalysisResult(
            word=word,
            cleaned_word=cleaned,
            digital_root=dig_root,
            classification=classification
        ))

    # 4. Calculate Coherence Score (Ratio of 'A' and 'B' to total words)
    total_words = len(sequence_list)
    if total_words > 0:
        coherent_count = sequence_list.count("A") + sequence_list.count("B")
        coherence_score = round(coherent_count / total_words, 2)
    else:
        coherence_score = 0.0

    harmonic_sequence = "-".join(sequence_list)

    return TextAnalysisResponse(
        original_text=request.text,
        language_used=request.language,
        words_analyzed=words_analyzed,
        harmonic_sequence=harmonic_sequence,
        coherence_score=coherence_score
    )

# --- Run Server ---

if __name__ == "__main__":
    # Read port from environment variable for cloud deployment compatibility
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("api:app", host="0.0.0.0", port=port, reload=True)
