import os

ENTRY = (
    "Sorry Mr. Chen, at 6:10 my toddler baked my phone in her toy oven "
    "on cake mode; at 9:40 she served my alarm as toast."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
