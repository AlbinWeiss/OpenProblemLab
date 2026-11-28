# Checkpoint

Last updated: 2026-11-28 (run OPL-RUN-2026-11-28-01)

## State

- Project initialised: CLAUDE.md, README, 7 subagent definitions, catalog (37 entries), `.venv`.
- **OPL-2026-001 published locally**: g_3(7) = 474 (Erdős #817 / OEIS A399720), unique extremal
  set {302,409,447,459,465,466,474}; two extremal sets for n = 6. Status REPRODUCED, AI REVIEWED.
  Adversarial agent found no error; independent agent reproduced with its own program.
  Notes: `.research/notes/erdos-817-g3.md`.
- Git: local repository only. **No GitHub remote, nothing pushed** — `gh` is not installed and
  creating the public repo needs the founder's approval.
- Daily automation: not set up (see `.research/README.md`).
- LICENSE: not chosen (founder's decision).

- **F1 IRDCS heft**: SOLUTION CANDIDATE — no IRDCS with H < 0.98 (H ≥ 0.98232); record
  H = 0.987289 at n = 45. Adversarial + independent agents were still running when this was
  written; their verdicts must be added to notes/irdcs-heft.md and the log. No paper yet.

## Next concrete steps

0. **IRDCS**: (a) record the two agents' verdicts; (b) exact-rational certificate for our own
   weight; (c) collect n = 65..124 minima (scratch/irdcs-65-124.txt); (d) write OPL-2026-002
   (DE/EN), crediting the weight-function idea and first bound to Albin Weiß with ChatGPT;
   (e) Albin to read the MathOverflow thread and, after checks, contact Gerry Myerson.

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
- erdosproblems.com refuses automated access; do not work around it. Ask the founder to read a
  thread manually when it matters.
- Measure before estimating: the n = 7 search was estimated at days and took 30 minutes.
- Do not run CPU-heavy searches while verification agents are computing; the machine has 10
  cores and everything slowed by 5–10×.
