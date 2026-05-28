#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate a JSONL corpus with one JSON object per line and a string text field."""
import json
import sys
from pathlib import Path

def main(path: str):
    p = Path(path)
    total = valid = invalid = empty_text = 0
    with p.open("r", encoding="utf-8", errors="replace") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            total += 1
            try:
                obj = json.loads(line)
            except Exception as e:
                invalid += 1
                print(f"Invalid JSON at line {line_no}: {e}")
                continue
            if isinstance(obj, dict) and isinstance(obj.get("text"), str) and obj["text"].strip():
                valid += 1
            else:
                empty_text += 1
                print(f"Missing/empty text at line {line_no}")
    print(json.dumps({
        "file": str(p),
        "total_nonempty_lines": total,
        "valid_records": valid,
        "invalid_json": invalid,
        "missing_or_empty_text": empty_text
    }, ensure_ascii=False, indent=2))
    if invalid or empty_text:
        sys.exit(2)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_jsonl.py <file.jsonl>", file=sys.stderr)
        sys.exit(1)
    main(sys.argv[1])
