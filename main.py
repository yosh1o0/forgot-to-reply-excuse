"""One-line excuse for forgetting to reply to a text (<= 200 characters).

Draft candidates:
  1. Sorry, I saw your text and thought 'two minutes' -- those two
     minutes now have a job and a mortgage.
  2. Sorry -- I read it, drafted a perfect reply in my head, and my
     brain filed it under 'sent.' It never made it to my thumbs.
  3. I opened your text, got distracted by my own lock screen, and
     emerged three days later with no memory of the mission.
"""

import os
from pathlib import Path

# Revision: candidate 1's mortgage gag is a stock time joke. Candidate 2
# is more specific -- everyone has mentally sent a reply -- and the
# thumbs punchline lands the physical failure. Switched to candidate 2.
TEXT = (
    "Sorry — I read it, drafted a perfect reply in my head, and my "
    "brain filed it under 'sent.' It never made it to my thumbs."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
