"""Write a short letter to a friend after their first crypto mistake."""

from pathlib import Path

LETTER = """Hey friend,

I know that hollow feeling: refreshing the app, hoping the number changed, sure everyone else knew something you didn't. They didn't. I did the same, buying while a chat was cheering, then selling in fear. The shame hurt more than the loss.

Keep one thing: before tapping buy or sell, write one plain sentence saying why, and what would make you stop. If it reads "because it's moving" or "because I'm scared," close the app and sleep on it. Morning won't fix the price, but it returns your judgment.

One bad first step doesn't make you careless, and it doesn't get the last word. When you're ready, we'll look at it together. Coffee's on me, no lecture.

In your corner,
Me
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
