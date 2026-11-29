# Erdős #160 / OEIS A402186 — h(n), 4-term APs with at least three colours

## Statement

h(n) = least k such that {1..n} can be k-coloured with every 4-term arithmetic progression
receiving at least three distinct colours.

## Known (checked 2026-11-28, OEIS JSON + history page)

- A402186, S. Manyama, created 2026-11-14, revision 9, keywords nonn, more, hard, new.
- 53 terms: h = 1 (n ≤ 3), 3 (4..12), 4 (13..22), 5 (23..35), 6 (36..53).
- History shows no pending draft with further terms (latest entry #9, approval).
- No program, no witness colourings in the entry.
- erdosproblems.com/160 not read (site refuses automated access).

## Method

`Mathematics/Erdos-160-AP-Colorings/source/hsat.py`: SAT. One-hot colour variables, auxiliary
"same colour" variables per pair, and for every 4-AP at most one monochromatic pair among its six
(two monochromatic pairs leave ≤ 2 colours; one leaves exactly 3). Symmetry breaking: colour of
element i is at most i − 1. Every SAT answer is re-checked directly on the colouring.

Validation: reproduces all four known jumps — UNSAT at (n,k) = (4,2), (13,3), (23,4), (36,5) and
SAT at (12,3), (22,4), (35,5). (36,5) UNSAT took 50 s with CaDiCaL.

## Result (2026-11-29) — candidate, verification pending

`source/cnc.py 54 6 8 100000 10`: **{1..54} has no valid 6-colouring** — 557 initial cubes
(8 central elements, restricted growth strings, one of each mirror pair), split adaptively to
11 839 leaf cubes, every one refuted by Glucose 4; 985 s wall on 10 cores (2.4 CPU-hours).
Hence **h(54) = 7**, the first n with h(n) = 7. (Upper bound: explicit 7-colouring, see the
independent agent's section — NOT the argument "new colour for 54", which is wrong in general.) Control: (53,6) gives a colouring in 15 s; all known jumps reproduced.

The single-solver sweep (`hsat.py`) ran > 6 h on (54,6) without an answer; splitting on the
central elements is what makes it feasible ((36,5) UNSAT: 0.3 s instead of 50 s).

Verification agents (independent re-derivation; adversarial review of the cube machinery)
were running when this was written. Until their verdicts are recorded here, h(54) = 7 is a
candidate, not a result.

### Adversarial agent (2026-11-29): no error found

- Re-derived the n = 54 case tree without our code: 1051 depth-8 cubes, 557 after mirror; 622
  split nodes; 11 839 leaves (lengths 8/10/12: 136/7389/4314); 0 uncovered, 0 duplicates.
- Re-solved **all 11 839 leaves** with CaDiCaL 1.9.5, fresh solver per cube, direct encoding
  (no equality variables), cube literals only: all UNSAT (11 575 s summed). 200 more with
  MiniSat: UNSAT.
- Brute-force coverage test of the symmetry breaking on 15 small (n,k), all depths: no colouring
  class lost. Encoding model counts equal brute force for six (n,k).
- (53,6) SAT in six different settings; known UNSAT cases confirmed at several depths.
- OEIS A402186 re-checked 2026-11-29: 53 terms, no draft.
- Gaps to state in the paper: no DRAT/LRAT certificate (trust in SAT solvers); original run not
  bit-reproducible (the logged tree is, and was checked); log opened in append mode; possible
  non-termination if a full-length cube ran out of budget (irrelevant here).

### Independent agent (2026-11-29): REPRODUCED — and one error of ours corrected

- Own cube-and-conquer (own encoding, CaDiCaL 1.5.3, depth 10, 20 000-conflict budget):
  33 023 nodes = 17 606 UNSAT + 8 854 invalid + 909 mirror-pruned + 5 654 split, 0 SAT; tree
  checked exhaustive by a separate script; all 17 606 UNSAT leaves re-solved with Glucose 4 and a
  second encoding: all UNSAT. 37 min wall.
- **Our justification of the upper bound was wrong.** "h(n+1) ≤ h(n)+1 by giving n+1 a new
  colour" is false in general (h(3) = 1, h(4) = 3): the triples {a, a+d, a+2d} with a ≤ d and
  a+3d = n+1 are not forced to be non-monochromatic. Correct upper bound: explicit 7-colouring of
  {1..54}, verified directly (459 APs):
  `126355403556312310602246420135644105032431524553661461`
- Monotonicity h(n) ≤ h(n+1) is correct (restriction).
- Files: scratch/h160-verify/ (core.py, cnc.py, treecheck.py, recheck_all.py, chk.py, logs).

**Status: REPRODUCED, AI REVIEWED. No DRAT/LRAT certificate. Paper OPL-2026-003 (DE/EN) written 2026-11-29.**

## Next

- Record the agents' verdicts; if confirmed, find where h jumps to 8 is far away — instead
  extend the sequence: h(55), h(56), … are 7 until 7 colours fail (expect n in the 70s–80s; each
  step needs only a 7-colouring, the final UNSAT will be much harder than (54,6)).
- Write OPL-2026-003 only after verification.

## Discussion thread read 2026-11-29

erdosproblems.com/160 and its thread contain only asymptotic bounds (exp(c (log N)^{1/9}) ≤ h(N)
≤ N^{log 3/log 22 + o(1)}, later claims N^{1/4+o(1)} and exp(c (log N)^{1/6−o(1)})); no exact
values. Novelty of h(54) = 7 stands as far as visible. Paper 2.1 cites this.

## Further terms (2026-11-29, not yet independently checked)

`extend7.py`: admissible 7-colourings found and checked for every n = 55..72 (see
scratch/h160/k7.txt), so h(n) = 7 for 54 ≤ n ≤ 72 at least. Search continues.

## h(n) = 7 for 54 ≤ n ≤ 74 (2026-11-29)

`localsearch.cpp` (tabu search): admissible 7-colouring of 1..74, checked with the independent
checker; none found for n = 75 in 600 s × 10 threads. Control: with 6 colours the search stops
exactly at 53, with 5 at 35. Conjecture h(75) = 8 — would need a (75,7) UNSAT proof, far harder
than (54,6). In paper 2.2 as Proposition. **Per Rechnung entschieden, nicht formal.**
