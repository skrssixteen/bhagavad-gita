#!/usr/bin/env python3
"""
Shrimad Bhagavad Gita CLI
Explore all 18 chapters, 700 shlokas, and the Crux of the Gita from your terminal.
"""
import argparse
import json
import os
import random
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "gita_complete.json")
CRUX_PATH = os.path.join(BASE_DIR, "data", "crux.json")


def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_crux():
    with open(CRUX_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def format_verse(v, show_explanation=False):
    lines = [
        f"\n=== Bhagavad Gita {v['chapter']}.{v['verse']} (Speaker: {v['speaker']}) ===",
        "",
        v["sanskrit"],
        "",
        f"IAST: {v['iast']}",
        "",
        f"EN: {v['english']}",
        f"HI: {v['hindi']}",
    ]
    if show_explanation:
        lines.append(f"\nExplanation (EN): {v['english_explanation']}")
        lines.append(f"Explanation (HI): {v['hindi_explanation']}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Read & search all 700 Bhagavad Gita shlokas and the Crux of the Gita.")
    sub = parser.add_subparsers(dest="cmd")

    p_verse = sub.add_parser("verse", help="Show a specific verse, e.g. 2.47")
    p_verse.add_argument("ref", help="Chapter.Verse reference (e.g. 2.47 or 2:47)")
    p_verse.add_argument("-e", "--explain", action="store_true", help="Include full explanations")

    p_ch = sub.add_parser("chapter", help="Show summary and verses for a chapter (1-18)")
    p_ch.add_argument("number", type=int, help="Chapter number (1-18)")
    p_ch.add_argument("--list", action="store_true", help="Print all verses in the chapter")

    p_search = sub.add_parser("search", help="Search across all 700 verses")
    p_search.add_argument("query", help="Keyword to search (EN, HI, Sanskrit, or IAST)")
    p_search.add_argument("-n", "--limit", type=int, default=10, help="Max results (default: 10)")

    p_rand = sub.add_parser("random", help="Display a random shloka")
    p_rand.add_argument("-e", "--explain", action="store_true", help="Include full explanations")

    sub.add_parser("crux", help="Display the Crux of the Gita (8 pillars + 18 key verses)")

    args = parser.parse_args()
    data = load_data()

    if args.cmd == "verse":
        sep = "." if "." in args.ref else ":"
        if sep not in args.ref:
            sys.exit("Please provide reference as chapter.verse (e.g., 2.47)")
        c, v = map(int, args.ref.split(sep, 1))
        match = next((x for x in data["verses"] if x["chapter"] == c and x["verse"] == v), None)
        if not match:
            sys.exit(f"Verse {c}.{v} not found.")
        print(format_verse(match, show_explanation=args.explain))

    elif args.cmd == "chapter":
        ch = next((c for c in data["chapters"] if c["chapter"] == args.number), None)
        if not ch:
            sys.exit(f"Chapter {args.number} not found (must be 1-18).")
        print(f"\n=== Chapter {ch['chapter']}: {ch['title_english']} ({ch['title_sanskrit']}) ===")
        print(f"Total verses: {ch['total_verses']}")
        print(f"\nSummary (EN): {ch['summary_english']}")
        print(f"\nSummary (HI): {ch['summary_hindi']}")
        if args.list:
            for v in data["verses"]:
                if v["chapter"] == args.number:
                    print(format_verse(v))

    elif args.cmd == "search":
        q = args.query.lower()
        hits = [
            v for v in data["verses"]
            if q in v["english"].lower()
            or q in v["hindi"].lower()
            or q in v["sanskrit"].lower()
            or q in v["iast"].lower()
        ]
        print(f"Found {len(hits)} matches for '{args.query}' (showing up to {args.limit}):")
        for v in hits[: args.limit]:
            print(format_verse(v))

    elif args.cmd == "random":
        print(format_verse(random.choice(data["verses"]), show_explanation=args.explain))

    elif args.cmd == "crux":
        crux = load_crux()
        print(f"\n=== {crux['title']} ===")
        print(f"Essence: {crux['one_sentence_essence']}\n")
        print("--- 8 Core Pillars ---")
        for i, p in enumerate(crux["pillars"], 1):
            print(f"{i}. {p['title']} ({p['sanskrit']}) [{', '.join(p['key_refs'])}]")
            print(f"   {p['summary']}")
        print("\n--- 18 Key Verses (1 per Chapter) ---")
        for item in crux["key_verses_by_chapter"]:
            print(f"Ch {item['chapter']:2d}.{item['verse']:<2d} — {item['theme']}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
