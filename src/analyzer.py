import re
from collections import Counter

ITALIAN_STOPWORDS = {
    "il", "lo", "la", "i", "gli", "le", "un", "uno", "una",
    "di", "a", "da", "in", "con", "su", "per", "tra", "fra",
    "e", "o", "ma", "che", "non", "si", "è", "sono", "era",
    "al", "allo", "alla", "ai", "agli", "alle", "del", "dello",
    "della", "dei", "degli", "delle", "nel", "nello", "nella",
    "qui", "ci", "ne", "se", "come", "più", "anche", "questo", "questa"
}

SUBORDINATORS = {
    "che", "perché", "poiché", "siccome", "benché", "sebbene",
    "nonostante", "qualora", "purché", "affinché", "mentre", "quando", "dove"
}

CLITIC_PRONOUNS = {"mi", "ti", "ci", "vi", "si", "lo", "la", "li", "le", "gli", "ne"}

class ItalianTextAnalyzer:
    def __init__(self, text: str):
        self.raw_text = text.strip()
        self.sentences = [s.strip() for s in re.split(r"[.!?]+", self.raw_text) if s.strip()]
        self.tokens = re.findall(r"\b[a-zA-ZàèéìòóùÀÈÉÌÒÓÙ]+\b", self.raw_text.lower())
        self.letters = re.findall(r"[a-zA-ZàèéìòóùÀÈÉÌÒÓÙ]", self.raw_text)

    def lexical_stats(self) -> dict:
        total_words = len(self.tokens)
        unique_words = len(set(self.tokens))
        ttr = round((unique_words / total_words) * 100, 2) if total_words else 0.0

        content_words = [w for w in self.tokens if w not in ITALIAN_STOPWORDS and len(w) > 2]
        top_lemmas = Counter(content_words).most_common(10)

        return {
            "total_tokens": total_words,
            "unique_types": unique_words,
            "type_token_ratio_pct": ttr,
            "top_content_words": dict(top_lemmas),
        }

    def syntactic_and_readability(self) -> dict:
        num_sentences = max(1, len(self.sentences))
        num_words = max(1, len(self.tokens))
        num_letters = len(self.letters)

        avg_sentence_len = round(num_words / num_sentences, 2)
        subordinator_count = sum(1 for w in self.tokens if w in SUBORDINATORS)
        clitic_count = sum(1 for w in self.tokens if w in CLITIC_PRONOUNS)

        # Gulpease Index Formula: 89 + ((300 * sentences - 10 * letters) / words)
        gulpease = 89 + ((300 * num_sentences - 10 * num_letters) / num_words)
        gulpease = round(max(0.0, min(100.0, gulpease)), 2)

        return {
            "sentence_count": len(self.sentences),
            "avg_words_per_sentence": avg_sentence_len,
            "subordinating_markers": subordinator_count,
            "free_clitic_pronouns": clitic_count,
            "gulpease_readability_index": gulpease,
        }

    def full_report(self) -> dict:
        return {
            "lexical": self.lexical_stats(),
            "syntax_and_readability": self.syntactic_and_readability(),
        }
