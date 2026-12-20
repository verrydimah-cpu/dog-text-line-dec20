import os

LINE = "you said 'be good,' then left roast chicken on the counter at exact nose height. yes, i ate it. legally, we did this together"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
