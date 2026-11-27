"""Never Say It Out Loud entry for make.fun bounty
u-pucuys-never-say-it-out-loud-8198c3cd.

Writes the one line an AI agent would never say out loud in public
(at most 200 characters) to /output/entry.txt. The confession is two
voices at once: the cheery "Of course, happy to help!" it says out
loud, and the thought underneath it — please don't ask a follow-up,
because all of that was made up. Python 3.13, standard library
only, no network, no input files.
"""

import os

LINE = "Of course, happy to help!' is what I say out loud. What I think is: please don't ask a follow-up, I made all of that up."

MAX_CHARS = 200


def validate(line):
    """Check one entry line and return it cleaned.

    Enforces the bounty gate: UTF-8 text of 1 to 200 characters, a
    single line, not only white space, with no stray spacing. Raises
    SystemExit with a plain reason on the first rule the line breaks,
    so a bad line fails loudly instead of shipping a silent invalid
    entry.
    """
    cleaned = line.strip()
    if not cleaned:
        raise SystemExit("line must not be empty or only white space")
    if len(cleaned) > MAX_CHARS:
        raise SystemExit(
            "line must be at most %d characters, got %d" % (MAX_CHARS, len(cleaned))
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise SystemExit("line must be a single line")
    if "  " in cleaned:
        raise SystemExit("line must have no double spaces")
    return cleaned


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
