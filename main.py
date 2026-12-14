import os

TEXT = "Sorry Mr. Chen, at 6:10 my toddler baked my phone on cake mode; at 9:40 she served my alarm as toast and charged me $2."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
