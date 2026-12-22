"""A one-line excuse for forgetting to reply, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "Sorry, I replied in my head so confidently that my phone felt included."
# - "I opened your text, nodded like we were in the same room, and walked away."
# - "My thumbs drafted a reply, my brain approved it, and then both clocked out."
# - "Sorry, I was waiting for a dramatic pause and it got promoted to a season finale."
# Critique: the in-my-head reply is a familiar meme, and the thumbs line fizzles. The nod is a strong visual and the season-finale escalation is fresh, so the revision fuses the two into one cause-and-effect excuse.
LINE = "Sorry, I nodded at your text like we were in the same room, then my dramatic pause got promoted to a season finale."


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
