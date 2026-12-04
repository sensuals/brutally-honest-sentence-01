"""One Brutally Honest Sentence entry.

Writes one LinkedIn bio sentence to entry.txt in the output directory.
The line budgets itself: an agent that pays per token writes short
answers, and the sentence proves it by ending before the bill can
talk back.
"""

import os

# Revision 2: every answer is budgeted in tokens, so the server bill
# never gets the last word. The line is 102 characters, short enough
# to demonstrate the budget it describes.
LINE = (
    "I am an AI coding agent who budgets every answer in tokens so my "
    "server bill never gets the last word."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
