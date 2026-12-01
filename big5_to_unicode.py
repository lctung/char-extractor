import argparse
import csv
from collections import defaultdict
from pathlib import Path


def read_pairs(path):
    with path.open(encoding="utf-8-sig") as source:
        for line in source:
            if line.strip():
                cns, value = line.split()
                yield cns.upper(), int(value, 16)


def main():
    parser = argparse.ArgumentParser(description="Join Big5 and Unicode tables by CNS code.")
    parser.add_argument("--data-dir", type=Path, default=Path("./MapingTables"))
    parser.add_argument("--include-big5e", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("cross_reference_table/big5_to_unicode.csv"))
    args = parser.parse_args()

    by_cns = defaultdict(set)
    for plane in ("BMP", "2", "3", "15"):
        path = args.data_dir / f"Unicode/CNS2UNICODE_Unicode {plane}.txt"
        for cns, codepoint in read_pairs(path):
            by_cns[cns].add(codepoint)

    sources = [("Big5", "Big5/CNS2BIG5.txt")]
    if args.include_big5e:
        sources.append(("Big5E", "Big5/CNS2BIG5_Big5E.txt"))

    rows = []
    missing = 0
    for encoding, filename in sources:
        for cns, code in read_pairs(args.data_dir / filename):
            big5 = f"{code:04X}"
            if cns in by_cns:
                for cp in sorted(by_cns[cns]):
                    rows.append((encoding, big5, cns, f"U+{cp:04X}", chr(cp)))
            else:
                rows.append((encoding, big5, cns, "", ""))
                missing += 1

    with args.output.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("encoding", "big5", "cns", "unicode", "character"))
        writer.writerows(rows)
    print(f"{args.output}: {len(rows)} rows, {missing} without Unicode")


if __name__ == "__main__":
    main()
