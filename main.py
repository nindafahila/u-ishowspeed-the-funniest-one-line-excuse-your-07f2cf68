# The umbrella's excuse for vanishing in the rain, one line.
import os

LINE = (
    "I didn't vanish in the rain; I saw the wind loading its "
    "slingshot and retired, with dignity, in a stranger's taxi."
)


def main():
    # The grader reads entry.txt from the output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


main()
