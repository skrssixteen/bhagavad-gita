# Śrīmad Bhagavad Gītā — All 700 Shlokas & Crux

A complete, offline-ready web reader, structured JSON dataset, and Python CLI covering all **18 chapters** and **700 shlokas** of the *Śrīmad Bhagavad Gītā* — with Sanskrit (Devanagari), IAST transliteration, English & Hindi translations, detailed explanations, and a distilled **Crux of the Gītā**.

## Features

- **Complete 18 Chapters / 700 Shlokas**: Devanagari Sanskrit, IAST transliteration, English & Hindi translations, and bilingual explanations.
- **Crux of the Gītā**: Distilled single-sentence essence, 8 core philosophical pillars (*Nishkama Karma*, *Atman*, *Samatva*, *Swadharma*, *Three Yogas*, *Dhyana*, *Three Gunas*, *Saranagati*), and 18 signature verses (one per chapter).
- **Zero-Dependency Web Reader (`index.html`)**: Instant client-side search (including `2.47` / `2:47` lookup), chapter switcher, bookmarks (`localStorage`), random shloka, copy-to-clipboard, language toggles, and Midnight-Gold / Parchment themes.
- **Python 3 CLI (`scripts/gita_cli.py`)**: Read, search, pull a random verse, or view the Crux directly in your terminal.
- **GitHub Pages Ready**: Simply enable GitHub Pages on the `main` branch root `/` to host the live interactive reader.

## Repository Structure

```text
bhagavad-gita/
├── index.html              # Self-contained web app (GitHub Pages ready)
├── data/
│   ├── gita_complete.json  # All 18 chapters + 700 verses (EN/HI/SA/IAST + explanations)
│   ├── chapters.json       # Chapter metadata & bilingual summaries
│   ├── crux.json           # Core pillars & 18 essential verses
│   └── chapters/           # Individual chapter_01.json ... chapter_18.json
├── scripts/
│   └── gita_cli.py         # Zero-dependency Python 3 CLI
├── LICENSE                 # MIT License
└── README.md
```

## Quick Start

### 1. Web App (Local or GitHub Pages)
Open `index.html` in any modern browser — no build step or server required.

To publish live via **GitHub Pages**:
1. Push this repository to GitHub.
2. Go to **Settings → Pages → Build and deployment**.
3. Set Source to **Deploy from a branch**, select `main` / `/ (root)`, and click **Save**.

### 2. Python CLI
```bash
python3 scripts/gita_cli.py verse 2.47 --explain
python3 scripts/gita_cli.py chapter 2
python3 scripts/gita_cli.py search "karma" -n 5
python3 scripts/gita_cli.py random
python3 scripts/gita_cli.py crux
```

## Data Attribution & License

The structured Sanskrit, IAST, Hindi, and English verse dataset is sourced from [deepakrakshit/bhagavad-gita-dataset](https://github.com/deepakrakshit/bhagavad-gita-dataset) (MIT License). All code and curation in this repository are released under the **MIT License**.
