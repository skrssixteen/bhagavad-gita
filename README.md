# ☸︎ Śrīmad Bhagavad Gītā (श्रीमद्भगवद्गीता)

**Live Audio-Visual Library:** https://skrssixteen.github.io/bhagavad-gita/

Curated & Presented by **Shubham Kumar Singh**, Assistant Professor, Department of Science & Humanities, S-VYASA Deemed to be University.

An open-source, audio-visual digital library of all **18 chapters and 700 shlokas** of the *Śrīmad Bhagavad Gītā* in the Vedic Granthalaya format—featuring direct shloka jump (`2.47`, `18.66`), synthesized Sacred Tanpura drone with live waveform canvas, Sanskrit & multilingual Web Speech recitation, 9 Indian script transliterations, 32-language Crux & live translation, bilingual English & Hindi explanations, a JSON & CLI Playground, and a Python 3 CLI.

## Features

- **All 18 Chapters & 700 Shlokas**: Devanagari Sanskrit, IAST transliteration, English & Hindi translations, and bilingual explanations (`data/gita_complete.json`, `data/chapters/chapter_01.json`–`chapter_18.json`).
- **Direct Shloka Jump**: Jump directly to any verse (e.g., `2.47`, `4.7`, `18.66`) via the reader jump bar or dropdown.
- **Audio-Visual Studio**: Synthesized Tanpura drone (selectable Shruti pitch & volume), live waveform canvas, shloka-by-shloka recitation, Focus Mode, and saved bookmarks.
- **9 Indian Scripts & 32 Languages**: Live transliteration across Devanagari, Bengali/Assamese, Gujarati, Gurmukhi, Odia, Tamil, Telugu, Kannada, and Malayalam, plus on-demand translation across 22 Constitutional Indian Languages and 10 World Languages.
- **Crux of the Gītā**: Distilled one-sentence essence, 8 core philosophical pillars, and 18 signature shlokas with one-click navigation.

## Python CLI

```bash
python3 scripts/gita_cli.py verse 2.47 --explain
python3 scripts/gita_cli.py chapter 2
python3 scripts/gita_cli.py search "karma" -n 5
python3 scripts/gita_cli.py random
python3 scripts/gita_cli.py crux
```
