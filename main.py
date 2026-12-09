import os

LINE = "Don't worry — I wrapped the whole deploy in try/except. Shipping it."


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
