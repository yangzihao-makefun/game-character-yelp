import os

# Game-character Yelp entry: three stars for the hero's manager.
# The lava jump was for one coin. The save file is three hours old.
# Somehow the build is still the one getting blamed.
# Revision: one coin versus three unsaved hours.
# The hero would still respawn and do it all again.
# Three stars is, honestly, generous management feedback.
LINE = (
    "\u2605\u2605\u2605\u2606\u2606 Brave hero, terrible manager \u2014 makes me jump "
    "into lava for one coin, forgets to save for three hours, "
    "then blames my build."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
