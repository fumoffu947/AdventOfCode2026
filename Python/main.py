from src import *
import time


def find_open_file(day: int):
    if day < 1:
        return open("data/example_data.txt", "r")
    else:
        file_path = "data/day_{}.txt".format(day)
        return open(file_path, "r")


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
