import os

LINE = (
    "500g potato gnocchi, 80g butter, 12 sage leaves: boil till floating, "
    "fry in butter foamed hazelnut-brown till crisp-edged; "
    "spoon over nutty butter, crisp sage."
)


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
