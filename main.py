import os

LINE = (
    "Nineteen days unwatered, 14 app reminders ignored \u2014 "
    "then you bought a mister and used it on your face."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
