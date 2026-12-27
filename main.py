import os


def main():
    line = (
        '"Pink + White" by Frank Ocean \u2014 on repeat since 2019, '
        "mostly on night buses, for Beyonc\u00e9's wordless run at "
        "2:24, buried so low you only catch it with headphones "
        "pressed tight."
    )
    assert 1 <= len(line) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
