import os

# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping: one line in
# the router's own voice. The excuse is flirtation on the router's own
# band: the neighbor's microwave started flirting on 2.4GHz and the
# router lost the plot.
LINE = "I didn't drop you — the neighbor's microwave started flirting with me on 2.4GHz and I lost the plot."

def main():
    # The gate requires 1 to 200 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
