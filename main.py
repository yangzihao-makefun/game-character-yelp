import os

# The hero is brave; the player is management.
# Lava for one coin, no save for three hours.
# Revised: one coin versus three unsaved hours.
LINE = '★★★☆☆ Brave hero, terrible manager — makes me jump into lava for one coin, forgets to save for three hours, then blames my build.'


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
