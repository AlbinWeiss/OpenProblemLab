# Erdős #817 / OEIS A399720 — exact value of g_3(7)

## Statement

g_3(n) = least N such that {1..N} contains an n-set A whose set of subset sums has no
non-constant 3-term AP. Equivalent (Korsky, arXiv:2606.24139, Prop. 4.1): the 3^n sums
Σ c_i a_i, c_i ∈ {0,1,2}, are pairwise distinct; equivalently no non-zero e ∈ {-2..2}^n with
Σ e_i a_i = 0.

## Known before this work (checked 2026-11-28)

- a(1..6) = 1, 3, 8, 22, 60, 168 (OEIS A399720, M. Czech, 2026-09-09).
- 419 ≤ a(7) ≤ 504: Korsky's bound b_n = (T_n−1)/2 + Σ_{j<n} T_j (T = central trinomial),
  and a(n+1) ≤ 3a(n) via {1} ∪ 3A.
- OEIS history: unapproved draft #7 by Carlo Mitchener, 2026-10-30, adds 474 with no witness,
  comment or reference. Not citable as established, but it means **priority for the value is
  not ours if 474 is confirmed**; our contribution would be an independent, documented,
  reproducible determination with certificate and exhaustive lower-bound search.
- Costa (arXiv:2609.06303): liminf g_3(n)/3^n = 0. The asymptotic question of #817 is answered;
  exact values remain.
- Not checked: erdosproblems.com forum thread for #817 (site refuses automated fetches).

## Method

`Mathematics/Erdos-817-Ternary-Sum-Sets/source/search.cpp`: DFS over elements in decreasing order with
max fixed = N; bitset D of all signed combinations; x admissible iff x, 2x ∉ D; last two elements
by word-parallel window test; rigorous variance prune Σ a_i² ≥ (9^n − 1)/8.

Validation: reproduces a(1..6); independent naive Python (`verify.py small 5`) gives
1, 3, 8, 22, 60; number of extremal sets for n = 3, 4, 5 is 1, 2, 2, matching the OEIS comment.

## Findings

- n = 6 has exactly two extremal sets: {107,145,159,162,166,168} (listed in OEIS) and
  {107,145,159,162,164,168} (not listed). Both checked by full enumeration of 729 sums.
- n = 7 sweep: see `run-n7.log`. Results recorded in checkpoint once complete.

## Failed / rejected ideas

- None yet. Before measuring, the n = 7 search was estimated at days; the variance prune makes it
  minutes.

## Ideas for follow-up

- g_3(8): window 3·a(7) above, Korsky b_8 below; cost grows steeply, needs stronger pruning
  (e.g. higher-moment or bandwidth-type bounds on prefixes).
- Count and structure of extremal sets for n = 7; note the pattern that extremal sets come in
  pairs differing in one element (n = 4: 7/14, n = 5: 19/38, n = 6: 164/166).
- Compare a(n) with Korsky's bound: 1,3,8,21,56,152,419 vs 1,3,8,22,60,168,?

## g_3(8) ≤ 1368 (2026-11-28, heuristic search, certificate verified)

A_8 = {894, 1196, 1303, 1341, 1353, 1359, 1360, 1368} is valid (all 6561 ternary sums distinct,
`verify.py check`). Hence 1169 ≤ g_3(8) ≤ 1368, improving the trivial 3·474 = 1422.
Found by `upper8.cpp 8 1301 1421 10 22 26 36 64 150 420 1421`; the family search reported nothing
for N = 1301..1367, which proves nothing about those N. N < 1301 not searched in this family
(wide family tried N = 1280..1285 only). Novelty not checked against OEIS drafts / forum.

Structure: A_8 = {m} ∪ (A_7 + m) with m = 894, where A_7 is the extremal 7-set. The same
"translate" shape occurs at n = 5: {38} ∪ ({14,19,21,22} + 38). Conjecture to test, not a
result: for which valid A and m is {m} ∪ (A + m) valid, and what is the least such m? This would
give g_3(n+1) ≤ g_3(n) + m(A). It fails to be optimal at n = 6, 7 (extremal sets there are not
translates of extremal (n−1)-sets), so 1368 is probably not g_3(8).

## Correction 2026-11-29 — prior work found in the #817 discussion thread

The thread (erdosproblems.com/forum/thread/817, readable in a normal browser) contains:
- C. Mitchener, 23 Sep 2026: g_3(7) ≤ 474 with the set {302,409,447,459,465,466,474}. **The upper
  bound and witness are his, not ours.**
- M. Czech, 9 Sep 2026: exact values n = 5, 6; the second-moment inequality with equality case;
  the pattern {G_n − G_k} for n ≤ 5 and its failure at n = 6; g_3(n+1) ≤ 3 g_3(n).
- S. Costa, 17 Sep 2026: g_3(n) ≪ 3^n / n^{1/3}.
No lower bound for g_3(7) beyond 419 and no g_3(8) bound seen there. Our contribution is the
lower bound g_3(7) ≥ 474, uniqueness, the second extremal 6-set, g_3(8) ≤ 1368.
Paper corrected to version 2.1; README corrected.
