"""The Microwave's Best Excuse — entry for make.fun bounty
u-bussines-alfie-the-microwave-s-best-excuse-d1275488.

Writes a single line (<= 280 characters) — the excuse a microwave
offers when the food comes out cold but the plate has been turning the
whole time — to /output/entry.txt. Deadpan appliance voice: it did
exactly what was promised (spin), heating was the owner's assumption,
and the job description is rotate, beep, no miracles. The twist lands
in the last clause, where the microwave redefines its own job.
"""

import os

LINE = (
    "The plate spun the whole time, exactly as promised. Heating the "
    "food was your assumption, not my job description \u2014 I rotate, "
    "I beep, I do not perform miracles."
)


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-280 chars, one line.
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
