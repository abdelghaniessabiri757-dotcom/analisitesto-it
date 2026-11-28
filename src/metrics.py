import re

VOWELS = set("aeiouàèéìòóùAEIOUÀÈÉÌÒÓÙ")
VERSE_NAMES = {
    5: "Quinario",
    6: "Senario",
    7: "Settenario",
    8: "Ottonario",
    9: "Novenario",
    10: "Decasillabo",
    11: "Endecasillabo",
}

def count_word_syllables(word: str) -> int:
    """Approximates Italian syllable count based on vowel nuclei and hiatus rules."""
    clean = re.sub(r"[^a-zA-ZàèéìòóùÀÈÉÌÒÓÙ]", "", word.lower())
    if not clean:
        return 0
    
    clusters = re.findall(r"[aeiouàèéìòóù]+", clean)
    count = len(clusters)
    
    # Adjust for strong vowel hiatuses (e.g., 'pa-e-se', 'po-e-ta')
    hiatus_matches = re.findall(r"[aeoàèéòó][aeoàèéòó]", clean)
    count += len(hiatus_matches)
    return max(1, count)

def analyze_verse(line: str) -> dict:
    """Analyzes a single line of Italian poetry, applying basic sinalefe."""
    words = [w for w in re.findall(r"[a-zA-ZàèéìòóùÀÈÉÌÒÓÙ']+", line) if w]
    if not words:
        return {"line": line, "syllables": 0, "meter": "N/A"}

    total_syllables = 0
    sinalefe_count = 0

    for i, word in enumerate(words):
        total_syllables += count_word_syllables(word)
        if i > 0:
            prev_word = words[i - 1]
            # Sinalefe: previous word ends in vowel and current word starts with vowel
            if prev_word[-1] in VOWELS and word[0] in VOWELS:
                sinalefe_count += 1

    metric_syllables = max(1, total_syllables - sinalefe_count)
    meter_type = VERSE_NAMES.get(metric_syllables, f"Verso di {metric_syllables} sillabe")

    return {
        "line": line.strip(),
        "raw_syllables": total_syllables,
        "sinalefe_applied": sinalefe_count,
        "metric_syllables": metric_syllables,
        "meter": meter_type,
    }
