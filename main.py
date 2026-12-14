import os

LINE = "Mrs. Patel, my 7 a.m. alarm drowned in my water glass, so I surfaced at 12:04 fully hydrated and fired."


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o777)
    except OSError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
