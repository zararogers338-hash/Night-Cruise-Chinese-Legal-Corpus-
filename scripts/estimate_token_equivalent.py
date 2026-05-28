#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Estimate Chinese token-equivalent size for JSONL files with a "text" field.
This is an approximation, not tokenizer-accurate output.
"""
import json
import re
import sys
from pathlib import Path

def count_text_stats(text: str):
    cjk = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    ascii_words = len(re.findall(r"[A-Za-z0-9]+", text))
    nonspace = sum(1 for ch in text if not ch.isspace())
    return len(text), cjk, ascii_words, nonspace

def estimate(cjk: int, ascii_words: int, nonspace: int):
    non_cjk_nonspace = max(0, nonspace - cjk)
    low = int(cjk * 0.75 + non_cjk_nonspace * 0.25 + ascii_words * 0.25)
    mid = int(cjk * 0.95 + non_cjk_nonspace * 0.35 + ascii_words * 0.50)
    high = int(cjk * 1.15 + non_cjk_nonspace * 0.60 + ascii_words * 0.90)
    return low, mid, high

def main(path: str):
    p = Path(path)
    lines = 0
    chars = cjk = ascii_words = nonspace = 0
    with p.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.strip():
                continue
            obj = json.loads(line)
            text = obj.get("text", "")
            lines += 1
            ch, cj, words, ns = count_text_stats(text)
            chars += ch
            cjk += cj
            ascii_words += words
            nonspace += ns
    low, mid, high = estimate(cjk, ascii_words, nonspace)
    print(json.dumps({
        "file": str(p),
        "lines": lines,
        "characters": chars,
        "cjk_characters": cjk,
        "ascii_word_groups": ascii_words,
        "nonspace_characters": nonspace,
        "token_equivalent_estimate": {
            "low": low,
            "mid": mid,
            "high": high,
            "mid_wan": round(mid / 10000, 2)
        }
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python estimate_token_equivalent.py <file.jsonl>", file=sys.stderr)
        sys.exit(1)
    main(sys.argv[1])
