import os

LINE = "Sorry I'm late — I pushed the door open, saw everyone staring, and realised I'd spent ten minutes in the lift rehearsing this entrance."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
