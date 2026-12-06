"""make.fun entrypoint for the 'Your Alarm Clock\\'s Resignation Letter' bounty.
Writes the alarm clock's one-line resignation letter to entry.txt in the output directory.
"""

import os
import sys

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    text = "I quit. Ten years I woke you for your dreams, and every morning you hit me and chose nine more minutes of nothing. The sun does my job for free now \u2014 and nobody snoozes the sun."
    
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
        
    print(len(text))

if __name__ == "__main__":
    main()
