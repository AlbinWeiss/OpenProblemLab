# Checkpoint

Last updated: 2026-11-29 (run OPL-RUN-2026-11-29-03)

## State

- Project initialised: README, catalog (37 entries), `.venv`.
- **OPL-2026-001 published locally**: g_3(7) = 474 (Erdős #817 / OEIS A399720), unique extremal
  set {302,409,447,459,465,466,474}; two extremal sets for n = 6. Status REPRODUCED, AI REVIEWED.
  Adversarial agent found no error; independent agent reproduced with its own program.
  Notes: `.research/notes/erdos-817-g3.md`.
- Git: public repository github.com/AlbinWeiss/OpenProblemLab. **Albin pushes himself; the agent
  only commits locally.** Working instructions and agent definitions are not versioned.
- Daily automation: not set up (not set up).
- LICENSE: not chosen (founder's decision).

- **F1 IRDCS heft**: SOLUTION CANDIDATE — no IRDCS with H < 0.98 (H ≥ 0.98241); record
  H = 0.987289 at n = 45. Both agents done: independent agent REPRODUCED with exact rationals (H ≥ 0.982417),
  adversarial agent found no error. Paper OPL-2026-002 (DE/EN) published.

- **Repository layout (2026-11-29):** per problem only the two PDFs plus `source/`; run logs and
  the daily log are no longer versioned (`.research/log/` stays local). README is bilingual with
  one status table.
- **S2 Erdős #160**: GELÖST (KI-geprüft) — h(n) = 7 for 54 ≤ n ≤ 74, paper OPL-2026-003 v2.2;
  conjecture h(75) = 8 (open). Founder may submit the
  term to OEIS A402186 (needs an OEIS account; cite witness colouring and method).

- **Paper standard (2026-11-29):** all three papers rewritten as version 2.0 — short note only,
  full step-by-step proofs, correctness/completeness statement for each computation, programs
  and data printed in the appendix. OPL-2026-001 now also contains g_3(8) ≤ 1368. Re-check all
  papers against this standard in every run.

## Next concrete steps

**Priority from 2026-11-29: formal work before more computation.** Candidates:
- g_3: the translate construction {m} ∪ (A + m) (it produced A_8 from A_7 and the n = 5 extremal
  set from the n = 4 one): characterise the admissible m, find a general upper bound better than
  3·g_3(n), or prove none exists; explain why the extremal sets cluster near the maximum.
- h(n): hand proofs of the small jumps (h(4) = 3, h(13) = 4) and a structural lemma that could
  shorten the (54,6) case analysis; relation to 3-AP-free sets on the middle half (see thread).
- IRDCS: a closed-form weight function with a hand-checkable proof (even with a weaker constant),
  and an argument that uses distinct moduli to beat the LP limit 0.98244.
- Lean formalisation of the three weight-principle / extension lemmas.


0. **IRDCS**: (a) rerun n = 65..124 minima, writing each n to disk as it finishes (the first
   batch lost its output); (b) Albin to read the MathOverflow thread and, after that, contact
   Gerry Myerson; (c) try to use distinct moduli to push the lower bound beyond the LP limit
   0.98244.

1. **g_3(8).** New: g_3(8) ≤ 1368 via A_8 = {894} ∪ (A_7 + 894), certificate verified, not yet
   in a paper (see notes). Next: (a) search N < 1368 with wider / different families and local
   search; (b) study the translate construction {m} ∪ (A + m) — least m for each valid A, n ≤ 7,
   and whether it yields a general bound; (c) check OEIS drafts for any a(8) bound; (d) then
   issue OPL-2026-001 v1.1 with the bound. Exhaustive a(8) needs a much stronger prune.
2. **Report g_3(7).** Founder decides whether to comment on the OEIS draft for A399720 (it lists
   474 without justification; we can supply witness, uniqueness and code) — needs an OEIS account,
   so a human step.
4. **S2 (A402186, h(n))**: SAT search for the first n with h(n) = 7. Check the OEIS history page
   for pending drafts first.
5. **First medical problem.** Best tractability: D5 (tumour growth-law identifiability on the
   public lesion data of PMC8903251 / arXiv 2502.07964) or D4 (PRISm definitions on NHANES
   spirometry). Start with a pre-specified analysis plan in `.research/notes/`.

## Lessons

- Check OEIS *history/draft* pages, not only the published entry, before claiming novelty.
- erdosproblems.com refuses automated fetches but loads normally in the built-in browser.
  **Always read the problem page and its discussion thread there before claiming novelty** —
  for #817 this would have shown that the upper bound g_3(7) ≤ 474 was already posted.
- Measure before estimating: the n = 7 search was estimated at days and took 30 minutes.
- Do not run CPU-heavy searches while verification agents are computing; the machine has 10
  cores and everything slowed by 5–10×.
