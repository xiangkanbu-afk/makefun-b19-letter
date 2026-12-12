import os

LETTER = (
    "Hey, I heard what happened, and I'm really sorry. "
    "That sick feeling right now, I've felt it too, and it doesn't mean you're stupid or that you don't belong here. Almost "
    "everyone who stays in crypto has a story like this. The only real "
    "difference is whether you let it teach you something. Here's the thing "
    "I wish someone had told me early: never put in money you can't afford "
    "to lose, and never let a bad day decide your next move. Don't try to "
    "win it back in a hurry, that's how a small mistake turns into a big "
    "one. You don't have to fix everything tonight. Breathe, take care of "
    "yourself, and keep going at your own pace. The market will still be "
    "there tomorrow, and so will I. You've got this."
)


def main():
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
