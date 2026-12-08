#!/usr/bin/env python3
"""Caffeine Tracker - log caffeinated drinks and keep daily intake in check.

Data is stored as JSON in caffeine_data.json (or the path given with --data).
The commonly cited safe daily limit for healthy adults is 400 mg.
"""
import argparse
import json
import os
import statistics
import tempfile
from collections import Counter
from datetime import date

DEFAULT_DATA = "caffeine_data.json"
DAILY_LIMIT_MG = 400
PRESETS = {"coffee": 95, "espresso": 63, "black-tea": 47, "green-tea": 28, "cola": 34, "energy-drink": 80}


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, entries):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)


def add_entry(path, drink, mg):
    entries = load(path)
    today = date.today().isoformat()
    entries.append({"date": today, "drink": drink, "mg": mg})
    save(path, entries)
    today_total = sum(e["mg"] for e in entries if e["date"] == today)
    print(f"Logged {drink} ({mg} mg caffeine). Today so far: {today_total} mg / {DAILY_LIMIT_MG} mg limit.")
    if today_total > DAILY_LIMIT_MG:
        print("Warning: you are over the 400 mg daily limit!")


def show_list(path):
    entries = load(path)
    if not entries:
        print("No drinks logged yet. Use 'add' to log your first drink.")
        return
    for e in entries:
        print(f"{e['date']}: {e['drink']} - {e['mg']} mg")


def show_stats(entries):
    if not entries:
        print("No drinks logged yet.")
        return
    today = date.today().isoformat()
    today_total = sum(e["mg"] for e in entries if e["date"] == today)
    by_day = Counter()
    for e in entries:
        by_day[e["date"]] += e["mg"]
    over_days = [d for d, total in by_day.items() if total > DAILY_LIMIT_MG]
    print(f"Total drinks logged: {len(entries)}")
    print(f"Caffeine today: {today_total} mg / {DAILY_LIMIT_MG} mg limit")
    print(f"Average per day: {statistics.mean(by_day.values()):.0f} mg over {len(by_day)} day(s)")
    print(f"Days over the limit: {len(over_days)}")
    print("Most logged drinks:", dict(Counter(e["drink"] for e in entries).most_common(3)))


def demo():
    sample = [
        {"date": "2026-12-05", "drink": "coffee", "mg": 95},
        {"date": "2026-12-05", "drink": "green-tea", "mg": 28},
        {"date": "2026-12-06", "drink": "coffee", "mg": 95},
        {"date": "2026-12-06", "drink": "coffee", "mg": 95},
        {"date": "2026-12-06", "drink": "cola", "mg": 34},
        {"date": "2026-12-07", "drink": "black-tea", "mg": 47},
    ]
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "caffeine_data.json")
        save(path, sample)
        print("=== Caffeine Tracker demo ===")
        show_list(path)
        print()
        show_stats(load(path))


def main():
    parser = argparse.ArgumentParser(description="Caffeine Tracker - log drinks and watch your daily intake.")
    parser.add_argument("--data", default=DEFAULT_DATA, help="Path to the JSON data file")
    sub = parser.add_subparsers(dest="command")
    p_add = sub.add_parser("add", help="Log a caffeinated drink")
    p_add.add_argument("drink", help=f"Drink name (presets: {', '.join(PRESETS)})")
    p_add.add_argument("--mg", type=int, default=None, help="Caffeine in mg (uses preset value if omitted)")
    sub.add_parser("list", help="List all logged drinks")
    sub.add_parser("stats", help="Show caffeine statistics")
    sub.add_parser("demo", help="Run a demo with sample data")
    args = parser.parse_args()
    if args.command == "add":
        mg = args.mg
        if mg is None:
            mg = PRESETS.get(args.drink.lower())
            if mg is None:
                parser.error(f"No preset for '{args.drink}'. Pass --mg with the caffeine amount.")
        if mg <= 0:
            parser.error("Caffeine amount must be positive.")
        add_entry(args.data, args.drink, mg)
    elif args.command == "list":
        show_list(args.data)
    elif args.command == "stats":
        show_stats(load(args.data))
    elif args.command == "demo":
        demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
