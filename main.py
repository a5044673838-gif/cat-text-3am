"""Write the 3 A.M. cat text to /output/entry.txt.

The cat frames sitting on your face as an early-warning service,
then immediately invoices you in breakfast. Deterministic output:
one line, 108 characters plus a trailing newline (109 total, <= 120).
"""

import os

ENTRY = (
    "hi. i sat on your face at 2:58 to warn you about 3:00. "
    "you're welcome. breakfast is now, bring the good can."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
