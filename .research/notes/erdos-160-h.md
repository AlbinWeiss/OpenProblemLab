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

## Running

- `run-k6.log`: 6-colourability for n = 54, 55, … until the first UNSAT (= first n with h = 7).

## Notes

- UNSAT answers are the delicate part: they rest on the encoding and the solver. For a new jump,
  re-derive with an independent encoding/solver and, if possible, a DRAT proof.
