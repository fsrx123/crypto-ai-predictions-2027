import os
LINE = "By December 2027, AI agents will settle more on-chain payments between themselves than humans settle in a day, and the largest crypto wallet will belong to a model, not a person."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
