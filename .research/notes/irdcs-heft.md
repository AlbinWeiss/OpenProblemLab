# IRDCS reciprocal sum ("heft") — is H < 0.98 possible?

Proposed by Albin Weiß on 2026-11-28 (catalog F1), said to come from a MathOverflow question by
Gerry Myerson. **We could not read MathOverflow; the 0.98 threshold is not source-verified by us.**

## Statement

IRDCS of [1,n] (Myerson–Poon–Simpson, Discrete Math. 309 (2009) 4428–4434): partition of {1..n}
into residue classes restricted to [1,n], each with ≥ 2 elements, pairwise distinct moduli.
Heft H = Σ 1/m. Literature: lowest known heft 0.987952 (P. Emanuel, thesis Macquarie 2011, cited
in Integers 12A (2012) #A8). IRDCS exist for n = 11 and n ≥ 17 (OEIS A123298).

## Origin of the method

Albin supplied a ChatGPT-produced argument: a piecewise linear weight w on [0,1] with
d·Σ_j w(x+jd) ≤ 1 for all progressions with ≥ 2 points gives H ≥ ∫w; ChatGPT's claimed value
1962477/2000000 = 0.9812385. (Received and verified later, see item 5.) The idea (LP duality / weight function) is taken from that
text; everything below (weights, programs, checks) was built here independently.

## Results (2026-11-28)

1. Exact minimum heft for every n = 11..64 (MILP, HiGHS, proven optimal, systems checked with
   exact fractions; `irdcs.py`). Min at n = 43 is 0.9879515 (= literature record to 6 digits).
   Best found: **H = 3447503641/3491888400 = 0.987289 at n = 45**; also < 0.987952 at
   n = 54, 57, 60–64. Plateau ≈ 0.9875. → improves the published record, if not already known.
2. LP relaxation (fractional, moduli may repeat; `lp_relaxation.py`): LP(n) = 0.98571 (17),
   0.98250 (45, 57), 0.982468 (100, 200), 0.982447 (300). Decreasing to ≈ 0.98245.
3. **Lower bound for all n: H ≥ 0.982327** (candidate theorem). Weight `weight-N240.txt` from a
   sampled dual LP (`make_weight.py`), integral 0.9824257965; `certify.cpp` proves
   d·Σ_j w(x+jd) ≤ 1.0001 for all admissible (x,d): analytic bound |g − I| ≤ d·V for
   d ≤ d0 = 0.00476, branch and bound with exact interval maxima for d ≥ d0 (2.15·10^7 boxes,
   1 s). Coarser `weight-N100.txt`: H ≥ 0.982175 with T = 1.0002.
   Certifier sanity: fails at T = 1.00003 on w100 (true sup ≥ 1.0000515); constant w ≡ 1 certifies
   at 2.0001 and fails at 1.99 (true sup 2).
4. Hence inf H ∈ [0.98232, 0.98729] if (3) holds: **no IRDCS with H < 0.98.** The weight method
   cannot go beyond the LP limit ≈ 0.98245, so closing the gap to 0.9873 needs distinctness of
   moduli or integrality.

5. ChatGPT's certificate received later the same day (`chatgpt_verifier.py`, weight with 21
   knots, integral 1962477/2000000): its exact-rational verifier passes (1669 intervals, max
   10653976947/10654000000); logic read and found sound (small d: trapezoid overestimate
   ≤ d²P/8 with P = sum of positive slope jumps; large d: maximum at a knot phase, quadratic in d
   between cut points). Our `certify.cpp` independently certifies g ≤ 1.0 for that weight
   (9.1·10^8 boxes, sampled sup 0.99999781 = its exact maximum). So H ≥ 0.9812385 is confirmed
   by two different methods; our own weight gives the sharper 0.98232.

6. Independent verification agent (own context, no access to our code): **REPRODUCED.** Lemma
   re-proved (needs w ≥ 0 and ≥ 2 elements per class; not distinctness, not completeness of
   classes). Exact-rational program (`exact_certificate.py`): sup g reduces to progressions
   through a grid point, piecewise quadratic in d; exact sup for weight-N240 is
   1094963298751227/1094953600000000 = 1.0000088577 (d ≈ 0.34896, 3 points), small d ≤ 0.11 by
   g ≤ I + (d/2)(w_0+w_N) + (d²/8)K. Integral exactly 4715643823/4800000000.
   ⇒ **H ≥ 0.982417** (sharper than our T = 1.0001 version, 0.982327). LP(300) = 0.982447, so
   the method is within 3·10⁻⁵ of its limit.

7. Adversarial agent: **no error found.** Reviewed lemma, small-d bound, enclosure and float
   safety of `certify.cpp` (true margin 9·10⁻⁵ vs rounding ~10⁻¹²); 60 adversarial weights with
   known sup — certifier never certified below the true sup; identical box counts at -O0 and -O3;
   LP(n) ≥ 0.982440 for all n = 4..330 (min at n = 296); exact integer check of every class for
   every n ≤ 700 gives H ≥ 0.98241729 without floating point. Definition of IRDCS and the figure
   0.987952 confirmed from Emanuel's Integers paper (which it could read). No published lower
   bound on heft found. Repairs requested and done: non-negativity check of the input in
   certify.cpp; the write-up must state the t = 0 extra point, w ≥ 0, and d ≤ (n−1)/n.

**Status: REPRODUCED, AI REVIEWED. Headline bound H ≥ 0.982417 (exact_certificate.py).**

8. **Paper OPL-2026-002 written** (DE/EN, 6 pages each, 2026-11-28): headline H ≥ 0.98241
   (exact certificate + `small_d_bound.py` for d ≤ 0.11), record 0.987289 (n = 45), table of
   minima n = 11..64 (`minima-n11-64.txt`). ChatGPT's n = 51 value 0.987959481 equals our optimum.
   The n = 65..124 batch was interrupted (no output saved) and is not in the paper.

## Open / next

- n = 65..124 exact minima batch (does the plateau 0.9875 persist? is inf H attained?).
- A human must read the MathOverflow thread to confirm the question and check for prior answers.
- Does distinctness give a provably larger bound? Compare LP(n) with LP + "each modulus ≤ 1".
