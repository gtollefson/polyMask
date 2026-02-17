#!/usr/bin/env python3
"""
Generate BED file of A and T homopolymers of length >= min_length.
Usage: python generate_homopolymer_bed.py <genome.fa> <output.bed> [min_length=6]
"""
import sys
import re
import gzip


def main():
    if len(sys.argv) < 3:
        print("Usage: python generate_homopolymer_bed.py <genome.fa> <output.bed> [min_length=6]", file=sys.stderr)
        sys.exit(1)
    fa_path = sys.argv[1]
    bed_path = sys.argv[2]
    min_len = int(sys.argv[3]) if len(sys.argv) >= 4 else 6

    open_fa = gzip.open if fa_path.endswith(".gz") else open
    mode = "rt" if fa_path.endswith(".gz") else "r"

    regions = []
    chrom = None
    seq = []

    with open_fa(fa_path, mode) as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith(">"):
                if chrom is not None and seq:
                    s = "".join(seq).upper()
                    for base in ("A", "T"):
                        pattern = f"{base}{{{min_len},}}"
                        for m in re.finditer(pattern, s):
                            start_0 = m.start()
                            end_0 = m.end()
                            regions.append((chrom, start_0, end_0, f"{base}_poly_{m.end()-m.start()}"))
                chrom = line[1:].split()[0]
                seq = []
            else:
                seq.append(line)

        if chrom is not None and seq:
            s = "".join(seq).upper()
            for base in ("A", "T"):
                pattern = f"{base}{{{min_len},}}"
                for m in re.finditer(pattern, s):
                    start_0 = m.start()
                    end_0 = m.end()
                    regions.append((chrom, start_0, end_0, f"{base}_poly_{m.end()-m.start()}"))

    regions.sort(key=lambda x: (x[0], x[1]))
    with open(bed_path, "w") as out:
        for chrom, start, end, name in regions:
            out.write(f"{chrom}\t{start}\t{end}\t{name}\n")

    print(f"Wrote {len(regions)} homopolymer regions to {bed_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
