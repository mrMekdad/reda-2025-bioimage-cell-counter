import argparse
from bioimage_cell_counter.core import build_snapshot


def main() -> None:
    parser = argparse.ArgumentParser(description="Bioimage analysis prototype around cell-count summaries and traceable thresholds.")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    if args.summary:
        print(build_snapshot())


if __name__ == "__main__":
    main()
