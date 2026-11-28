# OpenProblemLab

**Exploring the unsolved. Advancing the known.**

An independent, AI-assisted research initiative founded by Albin Weiß, dedicated to
investigating and solving open problems across mathematics, computer science, medicine, and all
other scientific disciplines.

*OpenProblemLab ist eine unabhängige, KI-gestützte Forschungsinitiative, initiiert von Albin
Weiß. Ziel ist es, offene Probleme aus Mathematik, Informatik, Medizin und allen anderen
Wissenschaften zu untersuchen und überprüfbare Ergebnisse öffentlich bereitzustellen.*

## How the research is done

The scientific work in this repository — choosing problems, proofs, programs, computations,
checks and the papers themselves — is carried out by AI research agents (Claude, Anthropic)
running in Claude Code. Albin Weiß initiates and coordinates the project. Each result is
attacked by a separate adversarial agent and recomputed by a separate verification agent before
it is published here.

**AI review is not peer review.** Unless a result is marked `EXTERNALLY VERIFIED`, no human
expert has checked it. Every paper states exactly which checks were run and what remains
uncertain. Corrections are welcome via issues.

## Results

| Problem | Field | Status | German PDF | English PDF |
|---------|-------|--------|------------|-------------|
| Exact value g₃(7) = 474 of the Erdős–Sárközy function (Erdős problem #817, OEIS A399720) | Mathematics · additive combinatorics | REPRODUCED, AI REVIEWED | [DE](Mathematics/Erdos-817-Ternary-Sum-Sets/Research-DE.pdf) | [EN](Mathematics/Erdos-817-Ternary-Sum-Sets/Research-EN.pdf) |
| No incongruent restricted disjoint covering system has heft below 0.98: H ≥ 0.98241 for all lengths; new smallest known heft 0.987289 (n = 45) | Mathematics · covering systems | SOLUTION CANDIDATE · REPRODUCED, AI REVIEWED | [DE](Mathematics/IRDCS-Reciprocal-Sum/Research-DE.pdf) | [EN](Mathematics/IRDCS-Reciprocal-Sum/Research-EN.pdf) |

The second entry (OPL-2026-002) answers a question reported to us as posed by G. Myerson on
MathOverflow; we could not read that page, so the novelty of the bound is unconfirmed. The
weight-function method and a first bound (0.9812385, `chatgpt_verifier.py`) were obtained by
Albin Weiß with ChatGPT; the sharper bound, the exact minima and the second certifier were
produced here.

Note on the first entry: the value 474 had appeared one month earlier as an unreviewed,
unjustified draft edit of the OEIS entry. The paper provides an independent determination with
certificate, uniqueness, and reproducible code; it does not claim priority for the number.

## Statistics (2026-11-28)

| | |
|---|---|
| Open problems identified and catalogued | 37 |
| Problems actively investigated | 2 |
| Relevant partial results | 1 |
| Candidate complete solutions of a catalogued problem | 1 |
| Formally or externally verified results | 0 |

"Partial result" because exact values of g₃(n) for n ≥ 8 remain open; the single value g₃(7)
is settled subject to the limitations stated in the paper.

## Fields

Mathematics · Computer Science · Medicine (COPD, cancer, neurodegeneration, antimicrobial
resistance) · Physics · Chemistry · Biology · Climate · Statistics. Folders are created only
when a result exists. The working catalogue of candidate problems is in
[.research/catalog.md](.research/catalog.md).

## Status labels

`OPEN` · `IN PROGRESS` · `PARTIAL RESULT` · `HYPOTHESIS` · `SOLUTION CANDIDATE` · `AI REVIEWED` ·
`FORMALLY VERIFIED` · `REPRODUCED` · `EXTERNALLY VERIFIED` · `PARKED`

The status of a single result is not the status of the whole problem.
