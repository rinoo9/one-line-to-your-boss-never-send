"""Write the one unsendable line to the boss into entry.txt."""

import os

ENTRY = (
    "You renamed final_v7_REAL.xlsx to final_v8 at 11:47pm on Sunday, "
    "so my resignation letter is now the only document in this company "
    "with an honest name."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
