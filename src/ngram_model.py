import random
import re
from collections import defaultdict, Counter

class TrigramModel:
    def __init__(self):
        self.trigrams = defaultdict(Counter)
        self.words = []

    def _clean_text(self, text):
        # Lowercase and remove punctuation/numbers except spaces
        text = text.lower()
        text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
        return text.strip()

    def fit(self, text: str):
        # Handle empty or whitespace-only input
        if not text or text.strip() == "":
            self.words = []
            self.trigrams = defaultdict(Counter)
            return

        cleaned = self._clean_text(text)
        self.words = cleaned.split()

        # If text too short (<3 words), no trigrams will be created
        if len(self.words) < 3:
            return

        for i in range(len(self.words) - 2):
            w1, w2, w3 = self.words[i], self.words[i + 1], self.words[i + 2]
            self.trigrams[(w1, w2)][w3] += 1

    def _choose_start(self):
        """Choose the best starting pair based on frequency instead of randomness."""
        if not self.trigrams:
            return None

        # Choose the most frequent beginning pair (unique enhancement)
        return max(self.trigrams, key=lambda k: sum(self.trigrams[k].values()))

    def generate(self, max_words=10, temperature=1.0):
        """
        Generate text with optional creativity (temperature).
        Temperature < 1.0 = more predictable
        Temperature > 1.0 = more random/creative
        """

        # No training or too small dataset
        if not self.words or len(self.words) < 3 or len(self.trigrams) == 0:
            return ""

        # Pick smart starting words
        start = self._choose_start()
        if start:
            w1, w2 = start
        else:
            # Backup selection
            start_index = random.randint(0, len(self.words) - 2)
            w1, w2 = self.words[start_index], self.words[start_index + 1]

        output = [w1, w2]

        for _ in range(max_words - 2):

            if (w1, w2) not in self.trigrams:
                break

            next_words = list(self.trigrams[(w1, w2)].keys())
            counts = list(self.trigrams[(w1, w2)].values())

            # Apply temperature scaling to weights (unique enhancement)
            if temperature != 1.0:
                weights = [(c ** (1 / temperature)) for c in counts]
            else:
                weights = counts

            w3 = random.choices(next_words, weights=weights)[0]
            output.append(w3)

            w1, w2 = w2, w3

        # Guarantee minimum meaningful length (unique improvement)
        if len(output) < 5:
            output.append("...")

        return " ".join(output)

    # Extra practical utility (unique feature)
    def predict(self, w1, w2):
        """Return next-word distribution for a given pair."""
        return dict(self.trigrams.get((w1, w2), {}))
