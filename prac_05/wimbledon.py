""""
CP1404 Practicals"""

from collections import Counter
import csv


def load_wimbledon_data(filename):
    """Load rows from the CSV as a list of lists (skip header)."""
    with open(filename, "r", encoding="utf-8-sig") as in_file:
        reader = csv.reader(in_file)
        _ = next(reader, None)  # header
        rows = [row for row in reader if row]  # list of lists
    return rows


def count_champions(rows):
    """Return a dictionary mapping champion name -> number of titles."""
    # Champion is column index 2
    champion_counts = Counter(row[2] for row in rows)
    return dict(champion_counts)


def get_champion_countries(rows):
    """Return a set of unique country codes for champions (alphabetical later)."""
    # Country of champion is column index 1
    return {row[1] for row in rows}


def main(filename="wimbledon.csv"):
    rows = load_wimbledon_data(filename)              # list of lists
    champion_to_count = count_champions(rows)         # dict
    champion_countries = get_champion_countries(rows) # set

    # 1) Champions and how many times they have won (sorted by name)
    print("Wimbledon Champions:")
    for champion in sorted(champion_to_count):
        print(f"{champion:25} : {champion_to_count[champion]}")
    print()

    # (Optional) also show by most titles (descending)
    print("Most Titles (descending):")
    for champion, count in sorted(champion_to_count.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"{champion:25} : {count}")
    print()

    # 2) Countries of the champions in alphabetical order (single string)
    countries_line = ", ".join(sorted(champion_countries))
    print(f"Countries: {countries_line}")


if __name__ == "__main__":
    main()