# English web preview edition

- Public sources: the 256 records in `catalog/registry.json`, the 226 Russian editorial previews in `catalog/previews/`, and their 441 SVG figures. All original Russian Markdown reports, ZIP packages, computed data and previews remain unchanged.
- The earlier English Markdown edition under `catalog/en/` contains 52 records (historical snapshot). Its 52 titles are reused where useful as source-card labels.
- Translation: Argos Translate Russian → English package 1.9, executed locally with CTranslate2 CPU int8 and SentencePiece. Package SHA-256: `e9ba8bf722d10a4a4c39f74289d5938fd47eac08dbE4ed0afd22d89445a5c3ac` (case-insensitive). Official package index: https://github.com/argosopentech/argospm-index. No uploaded text or paid API was used.
- `translations.json` contains 5 582 distinct translated public text fields. The 256 reader titles and 30 pending-card result summaries were edited manually. Mathematical identifiers, numeric literal spans and type abbreviations are protected during neural translation; the copy is editorial and still requires domain review. A translation is not a verification of research claims.
- All 2 937 Cyrillic figure text nodes were localized; original SVG geometry and numerical labels are preserved. Font size was reduced for longer labels where needed. Each English figure links to its Russian original. Layout preservation is checked structurally; not every diagram was inspected visually.
- The ten original interactive lab scripts run unchanged. The English adapter translates visible static/dynamic labels after rendering and preserves option values. Some generated annotations or source names can retain Russian text; the original demo remains directly linked.
- Original source report language is retained. Markdown links use the shared Markdown reader (`catalog/markdown.html`) with `lang=en&back=...`.

## Rebuild

```sh
python catalog/build_english.py
```

The builder uses the checked-in translation cache, title/summary overrides and extracted lab strings, without requiring a model or network. For future source updates, `tools/translate_catalog_en.py --model <local-translation-folder>` fills the missing cache entries using the offline package. `tools/extract_lab_labels.js` can extract JS literal strings with an independently installed Acorn parser. Test search and lab interactions with `node tools/test_english_dom.js <path-to-jsdom-module>`.

## Scope of checks

All 256 cards, 441 SVGs and 4 455 links were validated (including Markdown reader target paths). Every figure retains all original numbers and mathematical geometry; no Cyrillic text node remains in an English SVG. In the translation cache, all original digit tokens and mathematical Unicode characters are present; this is a literal preservation check, not proof that every translated statement is correct. Browser-style DOM tests compare input option values and interactions for all ten demos and the index filters with the Russian edition. The public deployment is performed separately.
