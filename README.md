# 🎄 Advent of Code 2026

My solutions for [Advent of Code 2026](https://adventofcode.com/2026), written in Python 3.

Every December, Advent of Code hands out a new two-part programming puzzle each day until Christmas.
This repository is where I unwrap them, one star at a time. ⭐

## Project layout

```
Python/
├── main.py              # Runs the selected days and times each one
├── requirements.txt     # Python packages (numpy, scipy)
├── utils/
│   ├── day_module.py       # Creates each day's solution file from a template
│   └── input_downloader.py # Downloads puzzle inputs from adventofcode.com
├── src/                 # One module per day's puzzle
│   └── __init__.py      # Picks up every module in src/ automatically
└── data/
    ├── example_data.txt # Small example input for testing
    └── day_N.txt        # Puzzle input for day N
```

## Setup

Uses Python 3.14 with numpy and scipy. From the `Python` folder, create the virtual environment and activate it:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running

From the `Python` folder, with the virtual environment activated:

```sh
python main.py
```

Configure what runs in `main.py`:

- `days_to_run`: the days to solve, for example `[1, 2, 3]`
- `run_example`: set it to `True` to use `data/example_data.txt` in place of the real input

Each day prints its answers followed by the time it took.

## Puzzle inputs

Inputs are downloaded automatically the first time a day runs, and saved as `data/day_N.txt`.
Each input is only downloaded once.

Downloading needs your adventofcode.com `session` cookie (find it in your browser's developer tools under Cookies after logging in). Provide it in one of these ways:

- Set the environment variable `AOC_SESSION`
- Save it in `Python/.aoc_session`, which git ignores

To fetch inputs without running anything, use the following from the `Python` folder:

```sh
python -m utils.input_downloader 1 2 3
```

Inputs are not committed, because Advent of Code asks that they are not shared.

## Adding a new day

1. Add the day number to `days_to_run` in `main.py` and run it.
2. The first run creates a solution file in `src/` named after the puzzle title (for example, "Secret Entrance" becomes `src/secret_entrance.py`). It also downloads the input to `data/day_N.txt`.
3. Fill in `solve(file)` in the new file.

Each solution file has a `DAY = N` line, which is how `main.py` finds it, so you can rename the file freely. Existing files are never overwritten.

## Progress

| Day | Puzzle | Part 1 | Part 2 |
|----:|--------|:------:|:------:|
| 1   |        |        |        |

## License

[MIT](LICENSE)
