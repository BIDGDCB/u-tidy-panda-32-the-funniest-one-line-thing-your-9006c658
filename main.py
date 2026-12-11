"""Write the entry line to entry.txt.

The line is staged as a dying laptop's last words: the battery percentage
and flickering screen set the scene, "tell my 47 tabs I loved them"
borrows the shape of a farewell, and the exception for the mystery music
tab is the grudge carried to the grave. The line is kept verbatim below;
OUTPUT_DIR only changes where it is written.
"""
import os

LINE = '1% left, screen flickering: tell my 47 tabs I loved them — except the one playing music I could never find.'


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
