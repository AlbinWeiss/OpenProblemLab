# Problem catalog

Status check date for all entries: **2026-11-28** (problem-discovery subagent, web search).
"doc" = a source states the problem is open or contested. "nsf" = no solution found in our
search only. "gk" = general knowledge, not web-verified. Most sources were read as abstracts or
search snippets, not full text. Scores are heuristics (0-100), not calibrated probabilities:
T = tractability for us, V = scientific/societal value.

Internal status: `CAND` candidate · `ACTIVE` · `PARKED` · `DONE`.

## Mathematics

| # | Problem | Open question | Evidence | Tier | T | V | Status |
|---|---------|---------------|----------|------|---|---|--------|
| M1 | Riemann Hypothesis | All non-trivial zeros of ζ on Re s = 1/2? | gk | fundamental | 1 | 100 | CAND |
| M2 | Lonely Runner | General k; computer-assisted proofs reached k = 8, 9, 10 in 2025. Next: 11 runners. | doc: arXiv 2511.22427, 2512.01912 | medium / hard | 15 | 60 | CAND |
| M3 | Union-closed sets (Frankl) | Element in ≥ 1/2 of the sets? Best proven fraction ≈ 0.382. | doc: EJC v31i3p35; arXiv 2412.03862 | hard | 8 | 65 | CAND |
| M4 | Erdős–Straus (Erdős #242) | 4/n = 1/x + 1/y + 1/z for all n > 2? Verified to 10^18. Unendorsed claim arXiv 2602.11774. | doc: arXiv 2509.00128; DeepMind formal-conjectures #242 | small to contribute, hard to prove | 20 | 50 | CAND |
| M5 | Ramsey R(5,5) | 43 ≤ R(5,5) ≤ 46. | doc: arXiv 2409.15709 | medium / hard | 5 | 60 | CAND |
| M6 | Hadamard conjecture | Order 4n for every n? Caveat: survey arXiv 2610.27175 reports all twelve open orders < 2000 announced Aug 2026; 668 not individually confirmed by us. | doc | small per order | 10 | 55 | CAND |

## Theoretical computer science

| # | Problem | Open question | Evidence | Tier | T | V | Status |
|---|---------|---------------|----------|------|---|---|--------|
| C1 | P vs NP | P = NP? | gk | fundamental | 1 | 100 | CAND |
| C2 | Matrix multiplication exponent | ω = 2? Recent claims ω < 2.371177. | doc: arXiv 2608.16884, 2610.10593 | hard | 5 | 80 | CAND |
| C3 | Log-rank conjecture | D(M) ≤ polylog(rank M)? Upper O(√r), lower ≈ (log r)². | doc: arXiv 2510.02583 | hard | 10 | 70 | CAND |
| C4 | Graph isomorphism in P | Polynomial-time algorithm? | nsf: Wikipedia, CACM 2020 | hard | 3 | 75 | CAND |

## Medicine

| # | Problem | Open question | Evidence | Tier | T | V | Status |
|---|---------|---------------|----------|------|---|---|--------|
| D1 | COPD exacerbation prediction | Do published models keep discrimination and calibration under external validation? Pooled AUC ≈ 0.77, high risk of bias. | doc: PMC12756889; Front. Digit. Health 2025.1641356 | medium | 30 | 80 | CAND |
| D2 | COPD lung-function trajectories | Share of COPD from low peak function vs accelerated FEV1 decline; separable from sparse spirometry? | doc (unsettled): ERR 10.1183/16000617.0243-2024 | medium | 40 | 80 | CAND |
| D3 | COPD endotype reproducibility | Do transcriptomic/clinical clusters replicate across cohorts or is heterogeneity continuous? | nsf: Thorax 72(11):998 (2017) | medium | 40 | 75 | CAND |
| D4 | PRISm as COPD precursor | Stable precursor or unstable, definition-dependent category? | doc: ERJ Open 10.1183/23120541.01129-2025 | small / medium | 45 | 70 | CAND |
| D5 | Tumour growth laws | Which law describes human tumour volume, and are the laws distinguishable at clinical sampling density? Contradictory studies. | doc: PMC8903251 vs arXiv 2502.07964 | small / medium | 55 | 65 | CAND |
| D6 | Adaptive therapy vs MTD | Under which measurable conditions does adaptive therapy extend time to progression? | doc: eLife 84263; arXiv 2502.09392 | medium | 40 | 80 | CAND |
| D7 | TMB predictive vs prognostic | Does TMB ≥ 10 predict checkpoint-inhibitor benefit across histologies? | doc: PMID 39777634 | medium | 30 | 80 | CAND |
| D8 | Amyloid lowering as surrogate (Alzheimer's) | Does trial-level amyloid-PET reduction predict cognitive benefit? Meta-analyses disagree. | doc: PMC11520896 | medium | 45 | 85 | CAND |
| D9 | Antibiotic cycling vs mixing vs combination | Which deployment strategy minimises resistance; why do models and trials disagree? | nsf: PMC5400377 (2017) | medium | 40 | 80 | CAND |

## Physics

| # | Problem | Open question | Evidence | Tier | T | V | Status |
|---|---------|---------------|----------|------|---|---|--------|
| P1 | Hubble tension | Systematics or new physics? | doc: arXiv 2601.00650, 2602.06293 | fundamental | 5 | 90 | CAND |
| P2 | Cuprate pairing mechanism | What mediates pairing? | doc: arXiv 2606.29249 | fundamental | 2 | 85 | CAND |

## Other

| # | Problem | Field | Open question | Evidence | Tier | T | V | Status |
|---|---------|-------|---------------|----------|------|---|---|--------|
| O1 | Biological homochirality | Chemistry | Mechanism of origin and amplification? | doc: Symmetry 17(3):473 | fundamental | 5 | 70 | CAND |
| O2 | Peto's paradox | Evolutionary biology | How does cancer prevalence scale with body size and lifespan? Contested 2025. | doc: PMC11892590, PMC12002202 | medium | 40 | 65 | CAND |
| O3 | Equilibrium climate sensitivity | Climate | ECS value; low-cloud feedback and pattern effect. | doc: ACP 26, 4289 (2026) | hard | 10 | 90 | CAND |
| O4 | Berry–Esseen constant | Statistics | Optimal constant in [0.4097, ≈0.469]; equals Esseen's value? Preprint arXiv 2609.06358 claims large n only. | doc: teorth.github.io/optimizationproblems/constants/19a.html | medium | 20 | 50 | CAND |

## Small computational targets (second discovery pass, 2026-11-28)

All documented open via OEIS keyword `more` or explicit bounds in the entry; OEIS pending drafts
were **not** checked for S2–S11 (lesson from S1: check `oeis.org/history?seq=...` first).

| # | Target | Open question / known | Approach | T | Status |
|---|--------|-----------------------|----------|---|--------|
| S1 | A399720, Erdős #817: g_3(n) | a(7) = 474 determined here (OPL-2026-001). Open: a(8), 1169 ≤ a(8) ≤ 1422. | exhaustive DFS + second-moment prune | 35 for a(8) bound | **ACTIVE** |
| S2 | A402186, Erdős #160: h(n) | **h(54) = 7 determined (OPL-2026-003, 2026-11-29).** Open: largest n with a valid 7-colouring. OEIS re-checked 2026-11-29: 53 terms, no draft. | cube-and-conquer SAT (`cnc.py`) | 40 for the next jump | DONE for a(54); follow-up CAND |
| S3 | A401861, Erdős #272: a(13) | 12 terms; lower bound C(n,2)+⌊(n−1)/4⌋+1 (Szabó) | max clique / MaxSAT on 8191 subsets | 40 | CAND |
| S4 | A395821: no four on a circle or line, n×n grid | a(11) ≥ 21; arXiv 2607.05255 | SAT / local search | 15 | CAND |
| S5 | A245762, Erdős #86: C4-free subgraphs of Q_7 | 304 ≤ a(7) ≤ 308 (arXiv 2603.29127) | local search, ILP | 15 | CAND |
| S6 | A402762, Erdős #525-related | 31 terms; ±1 polynomials with \|f\| ≥ 1 on the unit circle | brute force + exact arithmetic for borderline cases | 70 | CAND |
| S7 | A398541, Erdős #176: N(k,2) | first open a(19) | cube-and-conquer SAT | 5 | CAND |
| S8 | A393584, Erdős #36 finite minimum overlap | 33 terms | branch and bound | 10 | CAND |
| S9 | A389646, Erdős #23: a(24) | to a(23) = 20 | triangle-free graph enumeration | 5 | CAND |
| S10 | A392461: 2-Golomb rulers a(20) | 19 terms | existing public code, heavy | 10 | CAND |
| S11 | A399605: Grünbaum line-intersection counts a(14) | 65 ≤ a(14) ≤ 67 | realizability | 10 | CAND |

Avoid: degree–diameter table and the Erdős #36 continuous constant (saturated by AI-assisted
record hunting in 2026).

## Proposed by the project founder

| # | Problem | Open question | Evidence | Tier | T | V | Status |
|---|---------|---------------|----------|------|---|---|--------|
| F1 | IRDCS heft (Myerson–Poon–Simpson systems): is H = Σ1/m < 0.98 possible? | **SOLUTION CANDIDATE: no.** H ≥ 0.98232 for all n (own weight + certifier); ChatGPT certificate H ≥ 0.9812385 verified two ways. New record H = 0.987289 (n = 45). inf H ∈ [0.98232, 0.98729] open. | 0.987952 from Emanuel (Integers 12A #A8, citing thesis); MathOverflow source not readable by us | small | – | – | ACTIVE — see notes/irdcs-heft.md |

## Notes

- erdosproblems.com returned HTTP 403 to the discovery agent on 2026-11-28; Erdős-problem
  statuses rest on mirrors and preprints.
- No neuroscience item verified yet.
- Looked at, not yet catalogued: COPD blood-eosinophil threshold stability (PMC7462391);
  ALS progression prediction on PRO-ACT (arXiv 2506.02076).
- Computationally tractable small candidates: see the section appended below once the second
  discovery pass has reported.
