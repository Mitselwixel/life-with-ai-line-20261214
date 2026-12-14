import os

LINE = "My AI summarized Mom's 9-minute voice note as 'call her.' It has clearly never met my mother."


def main():
    assert 1 <= len(LINE) <= 140, "line must fit the 140-character gate"
    assert "\n" not in LINE, "entry must stay on one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
