"""Best One Line of Python -- pi via the Bailey-Borwein-Plouffe formula.

The entry itself is a single line of Python. This program writes that
exact line, and nothing else, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import contextlib
import io
import os

ONE_LINE = "print(sum(1/(16**k)*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6)) for k in range(10)))"


def verify_entry():
    """Run the entry line exactly as written and check it prints pi."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(ONE_LINE, "<entry>", "exec"), {})
    printed = buf.getvalue().strip()
    assert printed.startswith("3.1415926535"), f"entry printed {printed!r}, not pi"
    return printed


def main():
    verify_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ONE_LINE + "\n")


if __name__ == "__main__":
    main()
