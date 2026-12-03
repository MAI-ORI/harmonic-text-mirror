# mai_ori_core.py
import re
from config import ALPHABET_MAPPING

class BreathPhase:
    INHALE = "Inhale (A)"
    SUSPEND = "Suspend (B)"
    EXHALE = "Exhale (C)"
    EMPTY = "Empty (D)"

class MaiOriCore:
    def __init__(self):
        self.mapping = ALPHABET_MAPPING

    def clean_text(self, text: str) -> str:
        return re.sub(r'[^a-zA-Z]', '', text).lower()

    def get_digital_root(self, n: int) -> int:
        if n == 0:
            return 0
        return 9 if n % 9 == 0 else n % 9

    def classify_word(self, word: str) -> str:
        cleaned = self.clean_text(word)
        if not cleaned:
            return BreathPhase.EMPTY
        
        total = sum(self.mapping.get(char, 0) for char in cleaned)
        root = self.get_digital_root(total)
        
        if root in [1, 2, 3]:
            return BreathPhase.INHALE
        elif root in [4, 5, 6]:
            return BreathPhase.SUSPEND
        elif root in [7, 8, 9]:
            return BreathPhase.EXHALE
        return BreathPhase.EMPTY

    def analyze_phrase(self, phrase: str) -> list:
        words = phrase.split()
        analysis = []
        for word in words:
            phase = self.classify_word(word)
            analysis.append({"word": word, "phase": phase})
        return analysis

    def calculate_coherence(self, analysis: list) -> float:
        if not analysis:
            return 0.0
        # Simple coherence metric: ratio of balanced breath phases
        phases = [item["phase"] for item in analysis]
        unique_phases = set(phases) - {BreathPhase.EMPTY}
        return len(unique_phases) / 4.0
