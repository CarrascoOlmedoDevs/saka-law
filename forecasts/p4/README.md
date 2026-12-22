# P4 preregistration draft

**Status: draft. The rule was accepted by the author on 22 December 2026; it is not frozen.** P4 as published in v0.3.4 is unchanged until the next scheduled revision.

- `p4-preregistration-draft.json`: the decision rule, in machine-readable form, with file hashes.
- `P4-borrador.md`: explanation of the rule and its limits (Spanish).
- `p4_analysis.py`: baseline, suite ceiling, false-positive rate and power. Needs only numpy; writes `p4_results.json`.
- `p4_crosscheck.py`: second implementation, with METR measurement error (100,000 simulations per scenario, about two minutes); writes `p4_crosscheck.json`. It sets the 0.55 threshold.
- `data/`: source data, unmodified.

The method change is item 19 of [`pending-changes.md`](../../pending-changes.md).

## Data sources

- `metr_q4_2026_combined.json`, `metr_q4_2026_by_suite.json`: figure data from METR, [Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) (20 November 2026).
- `epoch_eci_2026-12-22.csv`: Epoch AI, [Epoch Capabilities Index](https://epoch.ai/eci), downloaded 22 December 2026, CC BY.

These files belong to their authors and keep their own terms.
