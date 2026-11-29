"""Validate the release and reproduce selected counts from archived TSVs."""
import csv
import hashlib
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]

def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def evidence(name):
    return read(root / "data" / "evidence" / name)

for record in read(root / "SHA256.tsv"):
    path = root / record["path"]
    assert path.stat().st_size == int(record["bytes"]), path
    assert hashlib.sha256(path.read_bytes()).hexdigest() == record["sha256"], path
assemblies = evidence("S1_ACCESSION_RECORDS.tsv")
assert len({row["Accession"] for row in assemblies}) == len(assemblies) == 507
print("Assemblies", len(assemblies), Counter(row["Study_group"] for row in assemblies))
groups = evidence("S2_SA1_MEMBERSHIP.tsv")
assert len(groups) == 1822
print("SA1 loci by cohort", Counter(row["cohort"] for row in groups))
for row in evidence("S4_RANKING_OUTCOMES.tsv"):
    counts = [int(row[key]) for key in ("D330", "ALT332", "tie", "no_eligible")]
    assert sum(counts) == int(row["denominator"]) == 75
    print(row["ranking_rule"], row["minimum_bilateral_span_pct"], *counts)
pairs = evidence("S5_STRUCTURAL_COMPARISON_6_PAIRS.tsv")
assert len(pairs) == 6
print("Global structure pairs", len(pairs))
census = evidence("S6_FUNCTIONAL_RESIDUE_CENSUS.tsv")
assert len(census) == 620
assert sum(row["mapping_status"] == "ACCEPTED" for row in census) == 611
print("Residue maps", 611, "accepted of", len(census))
geometry = evidence("S7_INTEGRATED_13_PROTEIN_SUMMARY.tsv")
assert len({row["sequence_id"] for row in geometry}) == len(geometry) == 13
print("Rank-1 local geometry proteins", len(geometry))

legacy = evidence("S2_LOCUS_ANNOTATION_AUDIT.tsv")
priority = [r for r in legacy if r["historic_priority"] == "1"]
assert len(priority) == 468 and len({r["protein_sha256"] for r in priority}) == 75
print("PEC loci and exact proteins", len(priority), len({r["protein_sha256"] for r in priority}))
endpoints = evidence("S4_COMPARISON_ID_MAP.tsv")
assert len({r["sequence_sha256"] for r in endpoints}) == 162
pairs = evidence("S4_KJS_SA1_PAIRWISE_RESULTS.tsv")
scoped = [r for r in pairs if {r["query_group"], r["subject_group"]} in ({"PEC", "D330"}, {"PEC", "ALT332"})]
assert len(pairs) == 13041 and len(scoped) == 6000
print("Unordered pairs", len(pairs), "focal", len(scoped))
neighbors = evidence("S4_KJS_NEAREST_NEIGHBORS.tsv")
for row in evidence("S4_RANKING_OUTCOMES.tsv"):
    selected = [r for r in neighbors if r["comparison_universe"] == "SA1-only"
                and r["ranking_rule"] == row["ranking_rule"]
                and r["minimum_bilateral_coverage_pct"] == row["minimum_bilateral_span_pct"]]
    observed = Counter(r["leading_group_or_tie"] for r in selected)
    labels = ("D330", "ALT332", "ALT332+D330", "NO_ELIGIBLE_MATCH")
    assert [observed[k] for k in labels] == [int(row[k]) for k in ("D330", "ALT332", "tie", "no_eligible")]
series = defaultdict(list)
extension = evidence("S7_EXTENSION_GEOMETRY.tsv")
for row in extension:
    if row["status"] == "PASS":
        series[row["metric"]].append(float(row["value"]))
for metric, n, low, high in (("Glu_His_min_A",40,2.63,3.30),("Arg_His_min_A",12,3.05,4.78),("Arg_Glu_min_A",0,4.90,6.66)):
    xs = series[metric]
    assert len(xs)==40 and sum(x<=3.5 for x in xs)==n
    assert (round(min(xs),2),round(max(xs),2))==(low,high)
    print(metric, n, "within 3.5 A of 40 ranks")
