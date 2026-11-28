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

## Open / next

- Adversarial and independent verification agents running (results → log).
- Exact-rational version of the certificate (floats with 1e-9 margin are used now).
- n = 65..124 exact minima batch (does the plateau 0.9875 persist? is inf H attained?).
- Get ChatGPT's weight + checker from Albin and verify that certificate too.
- A human must read the MathOverflow thread to confirm the question and check for prior answers.
- Does distinctness give a provably larger bound? Compare LP(n) with LP + "each modulus ≤ 1".
