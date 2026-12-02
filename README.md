# 🎄 Advent of Code 2026

My solutions for [Advent of Code 2026](https://adventofcode.com/2026), written in Python 3.

Every December, Advent of Code hands out a new two-part programming puzzle each day until Christmas.
This repository is where I unwrap them, one star at a time. ⭐

## Project layout

```
Python/
├── main.py              # Runs the selected days and times each one
├── src/                 # One module per day's puzzle
│   └── __init__.py      # Picks up every module in src/ automatically
└── data/
    ├── example_data.txt # Small example input for testing
    └── day_N.txt        # Puzzle input for day N
```

## Running

From the `Python` folder:

```sh
python main.py
```

Configure what runs in `main.py`:

- `days_to_run`: the days to solve, for example `[1, 2, 3]`
- `run_example`: set it to `True` to use `data/example_data.txt` in place of the real input

Each day prints its answers followed by the time it took.

## Adding a new day

1. Create a module in `src/`, for example `src/my_puzzle.py`, with a function that takes the open input file.
2. Save the puzzle input as `data/day_N.txt`.
3. Register the function in `days_map` in `main.py`, for example `1: my_puzzle.solve,`.
4. Add the day number to `days_to_run`.

## Progress

| Day | Puzzle | Part 1 | Part 2 |
|----:|--------|:------:|:------:|
| 1   |        |        |        |

## License

[MIT](LICENSE)
