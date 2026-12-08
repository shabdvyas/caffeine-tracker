# Caffeine Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Made by Shabd Vyas](https://img.shields.io/badge/Made%20by-Shabd%20Vyas-orange)

A simple command-line tool to log caffeinated drinks and keep your daily intake under the commonly cited 400 mg limit. All data is saved locally in JSON.

## Features

- Log drinks with built-in caffeine presets: coffee (95 mg), espresso (63 mg), black tea (47 mg), green tea (28 mg), cola (34 mg), energy drink (80 mg)
- Pass a custom amount with `--mg` for any other drink
- Warns you when you pass the 400 mg daily limit
- Statistics: today's intake, daily average, days over the limit, and your most logged drinks
- JSON persistence — your data stays on your own machine
- Built-in `--demo` mode with sample data (no setup needed)

## How to Run

```bash
python3 caffeine_tracker.py add coffee
python3 caffeine_tracker.py add "matcha latte" --mg 70
python3 caffeine_tracker.py list
python3 caffeine_tracker.py stats
python3 caffeine_tracker.py demo
```

Use `--data <file.json>` to store entries in a different file.

## Example Output

```
$ python3 caffeine_tracker.py demo
=== Caffeine Tracker demo ===
2026-12-05: coffee - 95 mg
2026-12-05: green-tea - 28 mg
2026-12-06: coffee - 95 mg
2026-12-06: coffee - 95 mg
2026-12-06: cola - 34 mg
2026-12-07: black-tea - 47 mg

Total drinks logged: 6
Caffeine today: 47 mg / 400 mg limit
Average per day: 131 mg over 3 day(s)
Days over the limit: 0
Most logged drinks: {'coffee': 3, 'green-tea': 1, 'cola': 1}
```

## Author

**Shabd Vyas**
