#!/usr/bin/env python3
"""Draw places from SKY.md, so you don't pick the ones that agree with you.

    python3 draw.py [light|common|heroic|N] [--seed S]
"""
import argparse
import random
import re
from pathlib import Path

DOSES = {"light": 1, "common": 3, "heroic": 7}


def main():
    ap = argparse.ArgumentParser(description="Draw places from SKY.md")
    ap.add_argument("dose", nargs="?", default="common",
                    help="light, common, heroic, or a number of places")
    ap.add_argument("--seed", type=int, help="repeat an earlier draw")
    args = ap.parse_args()

    sky = (Path(__file__).resolve().parent / "SKY.md").read_text(encoding="utf-8")
    places = re.findall(r"^\d+\. .+$", sky, re.M)

    if args.dose in DOSES:
        n = DOSES[args.dose]
    elif args.dose.isdigit() and 1 <= int(args.dose) <= len(places):
        n = int(args.dose)
    else:
        ap.error(f"dose is light, common, heroic, or 1 to {len(places)}")

    seed = args.seed if args.seed is not None else random.SystemRandom().randrange(10**6)
    print(f"seed {seed}\n")
    print("\n\n".join(random.Random(seed).sample(places, n)))


if __name__ == "__main__":
    main()
