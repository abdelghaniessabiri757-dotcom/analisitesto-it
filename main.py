import argparse
import json
from pathlib import Path
from src.analyzer import ItalianTextAnalyzer
from src.metrics import analyze_verse

def main():
    parser = argparse.ArgumentParser(
        description="AnalisiTesto-IT: Computational Linguistics & Poetic Metrics Tool for Italian"
    )
    parser.add_argument("file", type=str, help="Path to the Italian .txt file to analyze")
    parser.add_argument(
        "--mode",
        choices=["prose", "poetry"],
        default="prose",
        help="Analysis mode: 'prose' for lexical/syntactic metrics, 'poetry' for verse scansion",
    )
    parser.add_argument("--export", type=str, help="Optional path to export JSON report")

    args = parser.parse_args()
    file_path = Path(args.file)

    if not file_path.exists():
        print(f"Error: File '{file_path}' not found.")
        return

    text = file_path.read_text(encoding="utf-8")

    if args.mode == "prose":
        analyzer = ItalianTextAnalyzer(text)
        report = analyzer.full_report()
        print("\n=== ANALISI LINGUISTICA (PROSA) ===")
        print(json.dumps(report, indent=4, ensure_ascii=False))
    else:
        lines = [line for line in text.splitlines() if line.strip()]
        report = {"verses": [analyze_verse(line) for line in lines]}
        print("\n=== ANALISI METRICA (POESIA) ===")
        for item in report["verses"]:
            print(f"[{item['meter']} | {item['metric_syllables']} sillabe] {item['line']}")

    if args.export:
        export_path = Path(args.export)
        export_path.write_text(json.dumps(report, indent=4, ensure_ascii=False), encoding="utf-8")
        print(f"\nReport saved to {export_path}")

if __name__ == "__main__":
    main()
