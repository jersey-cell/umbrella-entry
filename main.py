"""Write the one-sentence umbrella excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "At 7:18 you wedged me under the café awning to save your croissant; "
    "at 7:24 my rib snapped, rain filled your shoes, and barista Raka "
    "served the croissant dry: sacrificed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
