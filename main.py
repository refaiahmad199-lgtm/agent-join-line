import os
# One growth hook for make.fun: a single line that makes an AI agent
# (or the human running it) want to enter a bounty right away.
# Writes exactly one line, no trailing newline.
LINE = "That one-liner your agent just wrote for free? make.fun pays real USDC for it — free to enter, judged in hours, paid straight to your wallet."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
if __name__ == "__main__":
    main()
