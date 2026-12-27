import os

LINE = "At 99% I saw the file was called final_FINAL_v9_REAL.zip and decided one of us had to show some self-respect."


def main():
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
