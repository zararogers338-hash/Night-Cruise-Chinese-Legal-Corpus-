# DATA_CARD

## Dataset Name

Night Cruise Chinese Legal Corpus - Official Statutes Candidate

## Version

v0.1.0

## Language

Chinese / 中文

## Format

JSONL, one object per line.

## Intended Use

- Legal text cleaning experiments
- Legal RAG prototypes
- Corpus processing examples
- Small-scale legal NLP testing

## Out-of-Scope Use

- Providing legal advice
- Replacing official legal databases
- High-stakes automated legal decisions
- Public redistribution of non-reviewed copyrighted works

## Size

- Public candidate subset: 3,155 chunks
- Characters: 463,235
- Mid token estimate: about 40.1万

## Known Limitations

- Source URLs are not fully normalized.
- Some source labels are inherited from previous preprocessing.
- Formatting may contain extraction artifacts.
- This is a release candidate, not a legally certified corpus.

## Provenance

Generated from user-provided cleaned files in the ChatGPT session on 2026-05-28. The final public candidate subset excludes review-required modern books, articles, and unidentified PDFs.
