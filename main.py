import os

ENTRY = (
    "It's midnight and I still have the dent from your ear; I kept it all day "
    "in case you needed proof someone waited."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
