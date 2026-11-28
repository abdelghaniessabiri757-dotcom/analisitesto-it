# AnalisiTesto-IT 🇮🇹

**AnalisiTesto-IT** is a zero-dependency Python command-line toolkit for **Italian Computational Linguistics, Syntactic Analysis, and Poetic Metrics (*Metrica Italiana*)**. Designed for students, researchers, and digital humanists, it processes raw Italian prose and verse to extract lexical, structural, and prosodic insights.

---

## Key Features

* **Lexical Richness & Frequency:** Computes Type-Token Ratio (TTR) and filters high-frequency Italian functional words to isolate core lexical items.
* **Syntactic Complexity & Readability:** Measures average sentence length, subordinating conjunction density (*ipotassi*), free clitic pronouns, and calculates the **Gulpease Index**—the readability metric specifically calibrated for the Italian language.
* **Poetic Scansion (*Metrica Italiana*):** Approximates Italian syllabification, handles vowel hiatuses and *sinalefe* across word boundaries, and classifies traditional Italian verse meters (*Quinario*, *Settenario*, *Endecasillabo*, etc.).
* **Structured JSON Export:** Saves full analytical outputs to JSON for corpus comparison or downstream NLP workflows.

---

## Project Structure

```text
analisitesto-it/
├── src/
│   ├── __init__.py
│   ├── analyzer.py       # Lexical, syntactic, and Gulpease readability engine
│   └── metrics.py        # Syllabification, sinalefe, and verse classification
├── data/
│   └── sample_pavese.txt # Sample literary prose excerpt (Cesare Pavese)
├── main.py               # Command-line interface (CLI)
├── requirements.txt      # Zero external dependencies (Python 3.9+ standard library)
└── README.md
