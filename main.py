#!/usr/bin/env python3
"""A phone hits 1% and starts bargaining like a hostage for thirty more
seconds. This program writes that one joke line to /output/entry.txt.
Nothing is read, nothing is fetched, and the bytes never change.
"""

import os

JOKE = (
    "My phone hit 1% and started negotiating like a hostage: "
    "'Give me 30 seconds and I will show you the address.'"
)
TOP = 140

WHERE = "/output"
FILE = "entry.txt"


def deliver_line():
    # The scorer only takes a joke of 1 to 140 characters.
    assert 1 <= len(JOKE) <= TOP, "joke must stay within 1-140 characters"
    os.makedirs(WHERE, exist_ok=True)
    stream = open(os.path.join(WHERE, FILE), "w", encoding="utf-8")
    stream.write(JOKE + "\n")
    stream.close()


if __name__ == "__main__":
    deliver_line()
