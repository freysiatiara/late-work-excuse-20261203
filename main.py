import os

ENTRY = "Sorry I'm late \u2014 I followed my satnav's shortcut and ended up in a queue for a drive-through wedding."

OUT_PATH = "/output/entry.txt"


def main():
    if not (1 <= len(ENTRY) <= 120):
        raise ValueError("entry must be 1-120 chars")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("read-back mismatch")


if __name__ == "__main__":
    main()
