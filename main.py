#!/usr/bin/env python3
"""One-sentence excuse from the bus itself.

Entry: 179 characters / 179 bytes (assert <= 200 bytes), exactly one
sentence. The bus pleads its union contract: no braking for a $6 oat
latte before 7:40, and the damage is already done -- driver Dee marked
you a no-show and dispatcher Raul sold your seat to a man with a tuba.
"""

import os

ENTRY = (
    "I saw you waving, but my union contract forbids braking for a $6 oat "
    "latte before 7:40, so driver Dee marked you a no-show and dispatcher "
    "Raul sold your seat to a man with a tuba."
)


def main() -> None:
    # Hard gates: one sentence only, within the byte cap.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert "\n" not in ENTRY
    assert len(ENTRY.encode("utf-8")) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        try:
            os.chmod(path, 0o644)
        except PermissionError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
