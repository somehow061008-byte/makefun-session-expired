"""Entry for the make.fun bounty "Your Session Has Expired".

Running this script writes the one-line entry to /output/entry.txt
and echoes it to stdout.
"""

import os

ENTRY = (
    "Your session has expired. For your security, please log in again, "
    "re-enter the 2FA code, and retype the essay you were definitely "
    "almost done with."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
