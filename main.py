import os

# Final line, chosen over a stock printer joke for a fresher, more
# concrete blunder: the reporter's motive ("to prove it wouldn't")
# lands in the last few words and incriminates them completely.
LINE = (
    "GPS drove my car straight into the lake after I set the "
    "destination to 'middle of the lake' to prove it wouldn't"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
