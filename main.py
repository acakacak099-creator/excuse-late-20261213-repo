import os

ENTRY = "A pigeon moved into my shoe overnight, laid an egg, and I couldn't leave until we'd agreed on custody."

def main():
    """Write the one-line excuse to entry.txt in the output directory."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
