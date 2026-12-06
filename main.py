"""
# Entry validated: output is 1-180 chars, one line, deterministic.
Write a specific quote to entry.txt in the output directory specified by
MAKEFUN_OUTPUT_DIR (defaulting to /output), with validation and fallback.
"""

import os

LINE = "That temporary fix from 2021 has grown moss, roots, and three dependent microservices that would instantly collapse if anyone deleted it.\n"


def main() -> None:
    if not (1 <= len(LINE) <= 180 and LINE.strip()):
        raise ValueError("Invalid content length or whitespace-only.")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception:
            pass
            
    print(out_path)
    print(len(LINE))


if __name__ == "__main__":
    main()
