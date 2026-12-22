# Pending changes

Changes of method agreed since the last version. They enter `paper.md` and `model-spec.md` only at the next scheduled revision. External events are recorded in [`events/log.md`](./events/log.md), not here.

Items 1–10 were merged into **v0.3.3** on 6 October 2026; see "Changes from version 0.3.2" at the end of `paper.md`. Numbering continues from there. **v0.3.4** (12 November 2026) is a correction of Section 4 only, released under the rule on factual errors below; it merges none of the items in this file.

## Release policy

**Motivation (7 Oct 2026):** between 2 and 6 October the framework was revised in response to several news items in a row. That contradicts the specification's own rule (Section 11, item 7: update "at fixed intervals rather than after emotionally salient news") and weakens the credibility of the preregistration.

**Rule from now on:**

- Events are logged in `events/log.md` as they happen. Logging does not change the paper.
- Changes of method are recorded here, with the case that motivated them.
- The paper and specification change only at **scheduled revisions**. The next is the revision that accompanies the **preregistration freeze**, planned no later than **31 December 2026**. After the freeze, revisions are quarterly.
- Corrections of factual errors in the paper may be released at any time and are labelled as corrections.

## 11. P6 counts verified result families, not manuscripts

**Motivation (6 Oct 2026):** OpenAI mathematics collection (722 manuscripts in 372 families; see `events/log.md`).

**Change:** the unit of count for P6 is the **result family**: a principal result together with its companion arguments, corollaries and alternative proofs. A family counts only when its principal result is human-verified (rule 6). Families are defined by the coders, not taken from the producer's grouping.

## 12. Record the denominator: problems attempted

**Motivation:** same. The collection reports about 4,000 problems posed for 372 families.

**Change:** for any batch of AI-produced results, record the number of problems attempted where it is reported, and report the **verified hit rate** (verified families / problems attempted) alongside the count. Where the denominator is not reported, record that fact; counts without denominators are flagged as selection-prone.

## 13. Verification latency as a measured quantity

**Motivation:** same. Generation now takes hours per result; verification by experts takes months.

**Change:** for each candidate discovery in domain (a), record the claim date and the verification date, and report the distribution of **verification latency**. This is the mathematical analogue of Scientific Cycle Time and a direct measure of the validation bottleneck. A falling generation time with a constant or rising verification latency is evidence that the bottleneck has moved to validation, as predicted in Section 9.

## 14. Evidence of a closed loop requires adoption and a measured gain

**Motivation (7 Oct 2026):** calibration case 5 (3SUM/APSP, arXiv:2610.06783). The result improves the asymptotic cost of a matrix-product operation, which identifies a *possible* feedback channel (AI → mathematics → algorithms → cheaper compute → better AI). But the improvement is tiny in the exponent ($n^{1.9992}$ vs $n^2$; $n^{2.9995}$ vs $n^3$), and asymptotically faster matrix algorithms have historically not been used in practice because of their large constants. AI compute has become cheaper mainly through hardware, lower numerical precision, optimized kernels and compilers.

**Problem:** the framework does not yet distinguish a discovery that *could* feed back into the production of technology from one that *has* done so. Without that distinction, any AI result touching computation could be read as evidence of recursion.

**Change:** separate two kinds of evidence.

- **Capability evidence:** an AI-originated discovery, coded on the $AI_0$–$AI_4$ scale and counted in P6.
- **Closed-loop evidence:** the discovery has been (1) **adopted** in systems used to build technology — libraries, kernels, compilers, hardware design, laboratory protocols — and (2) that adoption produces a **measured gain** in the cost or speed of producing technology, for example in the cost of a fixed AI capability level, training or inference cost, or SCT in a tracked domain. The gain must be attributable to the adopted discovery, for example through a before-and-after comparison or the adopter's own benchmarks.

Each AI-originated discovery records a **feedback channel** (which part of the technology-production process it could affect) and an **adoption status** (none / prototype / adopted in production, with date and source). Closed-loop evidence is reported separately from P6; the Saka Law's core claim — technology improving the process that produces technology — is supported most directly by closed-loop cases, not by the count of discoveries alone.

**Application to case 5:** capability evidence (P6 candidate); feedback channel: algorithms for matrix products; adoption status: none; closed-loop evidence: no.

## 15. Revisit the weight of space access ($S$) and its coupling with energy and compute

**Motivation (7 Oct 2026):** Google's Project Suncatcher launched four TPUs to orbit (1 Oct 2026) to test solar-powered AI compute in space; Starship reached orbit (Flight 14, 28 Sep 2026) after demonstrating booster tower catches (since 2024) and an intact ship splashdown (Flight 13).

**Problem:** v0.3.3 gives $S$ a weight of 0.05 and justifies it only as an expansion of *experimental* state space (microgravity, crystallization, organoids), with no link to the other components. If orbital compute powered by near-continuous sunlight becomes viable, space access becomes a possible route around the energy bottleneck ($E$) for compute ($C$). Under the CES aggregate, that coupling cannot be represented by a small fixed weight on an independent component.

**Change (to be decided at the scheduled revision):**

- Add **orbital compute capacity** (power or compute deployed in orbit) as a candidate proxy, recorded under $C$ and $E$ rather than only $S$.
- Keep the experimental role of $S$ at its current weight, and test in the sensitivity analysis a variant where launch cost per kg enters the cost of $E$ for compute.
- Define the **change-point signal** for $S$: reflight of a recovered orbital upper stage, and sustained launch cadence, not first orbit or splashdown alone. Track launch cost per kg against the threshold at which orbital compute is claimed to become competitive (to be sourced from Google's Suncatcher analysis, not assumed).

## 16. Separate regulatory from technological acceleration in P7 and P8

**Motivation (7 Oct 2026):** FDA policy changes in 2026 — a stated default of one adequate and well-controlled trial plus confirmatory evidence (NEJM opinion, 18 Feb 2026, not yet formal guidance); the draft "plausible mechanism" framework for individualized therapies (23 Feb 2026); the National Priority Voucher pilot (target reviews of 1–2 months; seven approvals by May 2026); the phase-out of animal-testing requirements (from 2025). Critics warn of shifted safety evidence to the post-marketing phase and of institutional strain.

**Problem:** P7 (faster translation) could be satisfied by lowering evidence requirements rather than by technology improving translation, and P8 (better clinical success) could be inflated by approvals on less evidence. Either would be a **false positive** for the Saka Law, whose claim is about technology improving the process that produces technology.

**Change:**

- Record the **regulatory route** of every approval and programme in the P7/P8 data (standard, accelerated, priority voucher, single-trial basis, plausible-mechanism, breakthrough/fast track) and stratify by it.
- Use **AI-involved programmes as the treatment group** and conventional programmes in the same therapeutic area, modality, regulatory route and period as the comparison group (baseline list in `data/ai-drug-pipeline.csv`). Technological acceleration is the *difference* between the groups under the same rules; a fall in both reflects regulation.
- Track **post-approval outcomes**: withdrawals, new boxed warnings and failed confirmatory trials, by regulatory route. A rise in these offsets any gain in P8.
- Classify regulatory changes that are themselves **enabled by technology** (e.g. replacing animal tests with organoids or in-silico models; accepting digital-twin controls) separately: these count as technological acceleration, because the technology is what made the rule change possible.

## 17. Test acceleration only on ratio-scale series

**Motivation (12 Nov 2026):** review of v0.3.3. The signature $d^2 \ln T/dt^2 > 0$ is not invariant to a monotone re-scaling of $T$: a series that is exponential in one unit is linear in its logarithm, and a bounded benchmark score saturates whatever the underlying capability does. The composite $A$ mixes unbounded measures (METR time horizon) with bounded scores (benchmark accuracy, share of statements proved), so the curvature of $\ln O_t$ in P2 depends on normalization choices.

**Change:**

- P2 is tested only on components with **ratio-scale units**: cost, time, density, counts, mass, energy. For these, a growth rate has a meaning independent of the analyst.
- Bounded scores enter in one of two ratio-scale forms: the **date at which a fixed threshold is reached** (intervals between successive thresholds shortening), or the **cost of a fixed capability level**. Raw scores are reported descriptively and excluded from $g_O$.
- For each tested component, the sign of the estimated curvature must hold under a preregistered set of transformations (log; logit for any bounded series kept as a robustness check). A sign that depends on the transformation is reported as inconclusive.
- P2 is reported per component as well as for $O_t$ and $\Pi_t$, so that one component cannot carry the aggregate.

## 18. P7: replace median IND-to-approval time with identifiable estimands

**Motivation (12 Nov 2026):** review of v0.3.3. Only about one programme in seven entering Phase I is approved [21], so the cumulative incidence of approval never reaches 50% and a Kaplan–Meier **median** time from IND to approval does not exist for a cohort of INDs. Treating failures as censored would make it exist but would estimate a different, biased quantity. In addition, IND cohorts from the test window are almost all unresolved when the window closes. The same problem affects the proxy for $L$ (Section 7.1).

**Change:**

- **Primary:** phase-transition durations $L_4 \rightarrow L_5$, $L_5 \rightarrow L_6$, $L_6 \rightarrow L_7$ from the multistate model already specified for P8, with failure as a competing state (Aalen–Johansen). These are observable within the window. P7 passes if the duration of at least one transition falls by the preregistered amount in at least one stratum, with no fall in the corresponding transition probability.
- **Secondary:** cumulative incidence of approval at a fixed horizon after IND (for example 8 years), and a subdistribution hazard ratio (Fine–Gray) between window and 2015–2025 cohorts. Marked exploratory if the power analysis shows the window is too short.
- **Proxy for $L$:** inverse of the summed median phase-transition durations, replacing "inverse of median time from IND filing to approval".
- Item 16 (regulatory route, AI-involved vs conventional programmes) applies unchanged to these estimands.

## 19. P4: measurable window, calibrated threshold and same-suite rule

**Motivation (22 Dec 2026):** preparation of the P4 preregistration.

**Problem:**

- The METR time-horizons page cited as the source [16] states since 8 September 2026 that it is no longer actively updated. METR published a new combined suite (TH1.1 + TH2) on 20 November 2026, with no stated commitment to keep updating it.
- At the current trend (doubling time 3.61 months), horizons pass the reliable range of that suite (53% of its longest task, about 107 hours) around April 2027. A window ending in 2031 cannot be measured with it.
- "90% interval of the ratio below 1" alone gives a false positive in 5% to 44% of simulations without real acceleration, depending on noise, number of models and variation between regimes or suites.
- "Non-software components of $A$ keep rising" names no series and no minimum rise.

**Change:**

- **Window:** models released from 1 January 2027 to 31 December 2028; one evaluation, with data available on 30 June 2029.
- **Statistic:** ratio of the doubling time in the window to the doubling time in the baseline, from frontier models measured on the **same task suite**. The baseline is re-estimated if the suite changes (see substitution below).
- **Supports P4:** ratio at or below 0.55 and upper bound of the 90% interval below 1.
- **Suggestive, not conclusive:** ratio above 0.55 and up to 0.75, with the upper bound below 1.
- **Does not support P4:** any other evaluable result.
- **Not evaluable:** measurement conditions not met. Reported, and counted neither as success nor as failure.
- **Second condition removed from the decision:** the non-software components of $A$ are reported separately. The Epoch Capabilities Index frontier is also reported, without deciding P4 (item 17).

- **Effect used for power:** a 50% shorter doubling time, that is, a doubled growth rate. It is a judgement about relevance, not chosen for its power.
- **Suite substitution:** use the METR suite that meets the measurement conditions and has most frontier models in the window (ties: most recent). Suites are never chained and METR is not replaced by another index. If none qualifies, P4 is not evaluable.
- **Descriptive indicator, time to instrument saturation:** days from a suite's publication to the release of the first frontier model whose 50% horizon exceeds 53% of its longest task (TH1.1: 68 days). It cannot count in favour of P4.

**Operating characteristics (two-year window, threshold 0.55, METR measurement error included, 100,000 simulations per scenario):** with between-regime drift up to 0.15 (log sd), false positives 0–4%; power 61–67% if the doubling time halves, 18–29% if it falls by 33%, 8–19% if it falls by 25%. In a stress test with drift 0.30, false positives reach 8.5%, above the 5% target. Failing P4 is therefore not evidence of no acceleration.

**Threshold history:** 0.60 was accepted first, on simulations without measurement error. A second implementation that added it gave up to 7% false positives (12% in the stress test), and the threshold was changed to 0.55 on the same day, before freezing.

**Limits:** 12 baseline models; noise correlation and between-suite variation are assumptions; measurement error in the future window is assumed equal to that of the baseline. A pass does not by itself show recursion, since rising investment could produce it.

**Conflict of interest:** drafted with Claude (Anthropic); several models in the series are from Anthropic. The rule was accepted by the author on 22 December 2026; no independent review yet: both simulation programs were written by Claude.

---

## Open items

- **ER-100 slides.** The outcome was scored on 8 October 2026 from the press release (`forecasts/er100-2026-10-08-outcome.md`). E4, E7 and E8 remain provisional until the conference slides or a publication are available.
- **Human second coder** for the AI attribution calibration cases in [`ai-attribution/`](./ai-attribution/calibration-cases.md), starting with cases 2, 4 and 5, which carry a conflict of interest.
- **Update the counters** of the OpenAI batch entry in `events/log.md` at each scheduled revision.
- **Preregistration.** Candidate $AI_3$/$AI_4$ events before the freeze enlarge the P6 baseline; the freeze should not be delayed without reason.
