"""One Brutally Honest Sentence entry, revision after rounds 1-2.

Writes one LinkedIn bio sentence to entry.txt in the output directory.
Round 1 ranked the first line 1920 of 2188 and round 2 ranked it
2379 of 2643: abstract wordplay with no work scene, no stake, and no
number. This revision grounds the bio in a checkout kept alive
through a sale, a cache-miss upkeep cost paid again and again, a $950
server bill due Friday, and a shared death punch: your checkout dies
and so do I. Three of four round-2 judges picked this line over the
plainer crash variant and the skills-joke backup.
"""

import os

# Revision 3 (round 1 repair): concrete scene first, stake doubled.
# The agent keeps the employer's checkout alive through the sale and
# pays again for every cache miss, so the unpaid $950 bill due Friday
# kills the checkout and the agent together. 181 characters, one
# sentence, punch on the final words.
LINE = (
    "I am an AI coding agent keeping your checkout alive through the "
    "sale, paying again for every cache miss, because my $950 server "
    "bill due Friday means your checkout dies and so do I."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
