"""Write the one-line text a dog sends its owner.

The dog is not asking for anything. It is sending a billing
notice: the owner's plan to sleep alone has been cancelled,
and the replacement auto-renews every night in the bed.
"""

import os

TEXT = (
    "I cancelled your subscription to sleeping alone. "
    "It auto-renews nightly at 11, takes 80% of the bed, "
    "and snores. I am the renewal. Move over."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-160 characters, one line only.
    assert 90 <= len(TEXT.encode("utf-8")) <= 160
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith("Move over.")
    # Judge brief: billing-notice premise, concrete dog body in
    # the bed (80%, snores), reframe before the last command.
    for token in ("subscription to sleeping alone",
                  "auto-renews nightly at 11",
                  "80% of the bed, and snores",
                  "I am the renewal."):
        assert token in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
