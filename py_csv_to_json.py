# CSV to JSON Converter
# Usage: python py_csv_to_json.py input.csv output.json
import csv, json, sys

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python py_csv_to_json.py input.csv output.json"); raise SystemExit(1)
    inp, outp = sys.argv[1], sys.argv[2]
    with open(inp, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    with open(outp, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)
    print(f"Saved JSON -> {outp} ({len(rows)} records)")
