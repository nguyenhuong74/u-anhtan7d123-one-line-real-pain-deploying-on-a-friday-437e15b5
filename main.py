"""Write one original one-liner about deploying code on a Friday."""

import os

LINE = (
    "A Friday deploy turns your phone into a horror-movie doll: "
    "quiet all dinner, then buzzing at 3 a.m., facing the wall."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, cap is 140"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
