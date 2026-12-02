import importlib
import time

from utils.day_module import ensure_day_module
from utils.input_downloader import DATA_DIR, download_input


def find_open_file(day: int):
    if day < 1:
        return open(DATA_DIR / "example_data.txt", "r")
    else:
        # Downloads the input from adventofcode.com the first time a day is run.
        return open(download_input(day), "r")


def load_solver(day: int):
    # Creates src/<puzzle_title>.py from a template the first time a day is run.
    module_name = ensure_day_module(day)
    return importlib.import_module("src.{}".format(module_name)).solve


if __name__ == "__main__":

    days_to_run = [2]
    run_example = False

    for day in days_to_run:
        solve = load_solver(day)
        t1 = time.time()
        solve(find_open_file(day if not run_example else -1))
        t2 = time.time()
        print("total time= {}".format(t2 - t1))
