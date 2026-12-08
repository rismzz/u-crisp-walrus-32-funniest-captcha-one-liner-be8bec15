#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — writes one line to /output/entry.txt.

Deterministic, no network, no randomness: the chosen line is embedded
below as a literal and written verbatim. One line, one joke: the CAPTCHA
is a weary bouncer who has watched this human fail their own password
three times and then lie to its face with total confidence. The joke
lands because the CAPTCHA is right: the human behaved exactly like a
badly programmed robot, and the bouncer noticed.
"""

from pathlib import Path

TEXT = (
    "You typed your password wrong three times, then clicked 'I'm not a robot' "
    "like a robot who just learned to lie. Suspicious. Adorable. Denied."
)


def main() -> None:
    # Gate: 1 to 200 Unicode code points, not only whitespace.
    assert 1 <= len(TEXT) <= 200, f"text is {len(TEXT)} code points"
    assert TEXT.strip(), "text must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
