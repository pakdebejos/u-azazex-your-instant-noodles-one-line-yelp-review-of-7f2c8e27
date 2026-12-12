"""Great Broth, Terrible Manager: one-line entry for make.fun.

The program writes exactly one line - a Yelp-style one-line review from a pack of instant noodles rating its owner's 2 a.m. life choices - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 146 UTF-8 characters, inside the 1-199 gate.
"""
import os

LINE = "★★★☆☆ Great broth, terrible manager: boiled at 2 a.m. for the third time this week in Tuesday's mug — and somehow I'm the one with an expiry date."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
