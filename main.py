import os

LINE = (
    "It works on my machine, my March time capsule: MOCK_PAYMENTS=true, "
    "cache warm, tests green, clicked once at noon \u2014 prod got a cold "
    "start at 3:07 a.m. and our first real customer clicking Pay twice."
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
