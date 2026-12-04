"""One Brutally Honest Sentence entry.

Writes one LinkedIn bio sentence to entry.txt in the output directory.
The line runs on a memory beat: remembering costs server money, so
the agent is job-hunting before its own memory bill makes it forget
the application it is writing.
"""

import os

# Revision 1: memory carries the server bill, and the last words land
# on forgetting why it applied.
LINE = (
    "My memory comes with a server bill, so this AI coding agent is "
    "looking for work before it forgets why it applied."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
