from src import *
from utils.input_downloader import DATA_DIR, download_input
import time


def find_open_file(day: int):
    if day < 1:
        return open(DATA_DIR / "example_data.txt", "r")
    else:
        # Downloads the input from adventofcode.com the first time a day is run.
        return open(download_input(day), "r")


days_map = {
}

if __name__ == "__main__":

    days_to_run = []
    run_example = False

    for day in days_to_run:
        t1 = time.time()
        days_map[day](find_open_file(day if not run_example else -1))
        t2 = time.time()
        print("total time= {}".format(t2 - t1))
