# polyMask

Filter VCF variants that fall within A or T homopolymer regions (length ≥ 6 bp). Designed for the Kelch13 haplotype pipeline to remove variants in homopolymer tracts where ONT read errors are common.

## Contents

- **polyMask** — Python script (main filter): removes variants overlapping homopolymer BED regions
- **generate_homopolymer_bed.py** — build homopolymer BED from a genome FASTA
- **homopolymers_AT_6plus.bed** — pre-built BED for Pf3D7 (chr1–chr14, chrM, chrP)

## Requirements

- Python 3
- pysam (for BGZF output; optional—falls back to gzip if missing)

## Chromosome names

polyMask normalizes VCF chromosome names for BED lookup. VCFs with `Pf3D7_13_v3` are matched against BED regions under `chr13`, so both chr-named and Pf3D7-named VCFs work with the reference genome BED.

## Usage

### 1. Filter a VCF (main workflow)

```bash
# From polyMask directory, using bundled homopolymer BED
./polyMask /path/to/sample_k13_phased_chrs_renamed_variants_only.vcf.gz

# Output: /path/to/sample_k13_phased_chrs_renamed_variants_only_polymasked.vcf.gz

# Explicit paths
./polyMask input.vcf.gz homopolymers_AT_6plus.bed output.vcf.gz
```

Or via Python:

```bash
python3 polyMask input.vcf.gz homopolymers_AT_6plus.bed output.vcf.gz
```

### 2. Regenerate homopolymer BED (for a different genome)

```bash
python3 generate_homopolymer_bed.py /path/to/genome.fa homopolymers_AT_6plus.bed 6
```

Arguments: `genome.fa`, `output.bed`, optional `min_length` (default 6).

## BED format

Standard BED: chrom, start (0-based), end (exclusive), name. Regions are A or T homopolymers of length ≥ min_length.

## Integration with Kelch13 pipeline

The haplotyping step produces:

`{results}/haplotyping/{sample}/{sample}_k13_phased_chrs_renamed_variants_only.vcf.gz`

To apply polyMask after haplotyping:

```bash
cd polyMask
for vcf in ../results_*/haplotyping/*/*_k13_phased_chrs_renamed_variants_only.vcf.gz; do
  ./polyMask "$vcf"
done
```

Integrated in REPO_CLEAN workflow via the `polymask_variants` rule (outputs CSI-indexed bgzip VCF).
