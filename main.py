import os

SENTENCE = (
    "At midnight I moved the milk aside twice to check behind it, "
    "as if the fridge were hiding a second, better fridge."
)


def destination():
    target = (
        os.environ.get("ENTRY_OUT")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output/entry.txt"
    )
    if os.path.isdir(target):
        target = os.path.join(target, "entry.txt")
    return target


def main():
    path = destination()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
