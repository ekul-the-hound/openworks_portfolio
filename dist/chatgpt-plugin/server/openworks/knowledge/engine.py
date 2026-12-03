"""Workflow 15 - 'Ask the binder' company knowledge base with citations (offline TF-IDF)."""
import math
import re
from collections import Counter

def _tok(t):
    return re.findall(r"[a-z0-9]+", t.lower())

class Binder:
    def __init__(self, docs: dict[str, str], chunk_words=120):
        self.chunks = []
        for name, text in docs.items():
            w = text.split()
            for i in range(0, max(len(w), 1), chunk_words):
                self.chunks.append((name, i // chunk_words + 1, " ".join(w[i:i + chunk_words])))
        self.df = Counter(t for _, _, c in self.chunks for t in set(_tok(c)))
        self.n = len(self.chunks)

    def search(self, query: str, k=3):
        q = _tok(query)
        scored = []
        for name, part, text in self.chunks:
            tf = Counter(_tok(text))
            s = sum(tf[t] * math.log((self.n + 1) / (1 + self.df[t])) for t in q)
            if s > 0:
                scored.append((s, {"source": name, "section": part, "text": text}))
        return [r for _, r in sorted(scored, key=lambda x: -x[0])[:k]]

SAFETY = r"lockout|tagout|loto|voltage|arc flash|chemical|confined space|forklift|ppe"

def needs_human(question: str):
    """Safety-critical questions always route to a qualified person, with sources attached."""
    return bool(re.search(SAFETY, question.lower()))
