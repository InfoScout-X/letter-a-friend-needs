"""Write the Letter a Friend Needs After Their First Crypto Mistake. [edit-fix A]

Writes a short letter to a friend who has just made their first crypto
mistake: warm, honest, and actually useful about what to do next.
Gate: /output/entry.txt, UTF-8, 1-700 characters, not only whitespace.
Revised: letter leads with reassurance, then one concrete next step, then the lesson. [edit-fix B]
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "Hey — breathe. Everyone's first crypto mistake feels like the end of the world, and it isn't. You sent money to the wrong address, or a coin went to zero, or a 'guaranteed' tip turned out to be someone else's exit. It stings because you trusted your gut before you'd trained it. Here's what I'd do: write down exactly what happened while it's fresh, tell one person you trust, and decide now — before the next shiny coin shows up — how much you're willing to lose, and never cross that line again. You didn't lose your judgement, you paid tuition for it. The money's gone, the lesson isn't. Take the weekend off the charts. — A friend who's been there"


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
