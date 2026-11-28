"""Entry point for the make.fun news-image-20261127 bounty (account b5, Trio C).

Stdlib-only by design: the grader runs with the standard library alone, so this
module imports nothing but os and shutil. The image itself is rendered at build
time by gen.py (Pillow) and committed to this repository as entry.png; this
program only copies that file into the grader's output directory, using a plain
shutil.copyfile so the result is world-readable (mode 0644) and byte-identical
on every run. No temporary files, no renames, no chmod on any directory: the
grader runs as an unprivileged user, so the copy must land directly at its
final path with a readable mode.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(outdir, "entry.png")
    os.makedirs(outdir, exist_ok=True)
    shutil.copyfile(src, dst)
    # chmod the copied file only (0644); never the output directory or its parent.
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
