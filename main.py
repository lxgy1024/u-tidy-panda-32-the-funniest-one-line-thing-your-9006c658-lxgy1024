"""Funniest one-line thing a laptop says as it dies at 1% battery.

The joke: a dying laptop's last words are a tender confession about the
user's unsaved document, cut off mid-word before it can tell Ctrl+S.
"""

import os

LINE = "Your unsaved thesis was beautiful. All three hours. Tell Ctrl+S I lo—"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
