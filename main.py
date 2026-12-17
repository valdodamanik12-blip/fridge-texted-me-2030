"""Write one funny, realistic one-line prediction about the world in 2030."""

import os

LINE = (
    'In 2030, my fridge will text "we need milk" at 7:04 a.m., '
    'and I\'ll reply "new phone, who dis?" to my own kitchen.'
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 160 characters.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
