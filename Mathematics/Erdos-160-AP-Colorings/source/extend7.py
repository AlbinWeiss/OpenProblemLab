"""Find admissible k-colourings of {1..n} for increasing n (Erdős problem #160).

For each n, calls the case-split search of cnc.py and appends the colouring found to a result
file at once; stops at the first n for which no colouring is found within the time limit (which
proves nothing about that n).  Every colouring is checked directly before it is written.

  python extend7.py k n_start n_end timeout_seconds results.txt
"""
import multiprocessing as mp
import sys
import time

import cnc


def worker(n, k, q):
    q.put(cnc.run(n, k, depth=8, budget=20000, procs=10))


if __name__ == "__main__":
    k, n0, n1, limit, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    for n in range(n0, n1 + 1):
        q = mp.Queue()
        p = mp.Process(target=worker, args=(n, k, q))
        t = time.time()
        p.start()
        p.join(limit)
        if p.is_alive():
            for c in mp.active_children():
                c.terminate()
            p.terminate()
            with open(out, "a") as f:
                f.write(f"{n} {k} TIMEOUT {limit:.0f}s\n")
            print(f"n={n}: no colouring within {limit:.0f}s, stopping", flush=True)
            break
        col = q.get()
        if col is None:
            with open(out, "a") as f:
                f.write(f"{n} {k} UNSAT\n")
            print(f"n={n}: UNSAT", flush=True)
            break
        cnc.check_full(n, dict(zip(range(1, n + 1), col)))
        assert len(set(col)) <= k
        with open(out, "a") as f:
            f.write(f"{n} {k} SAT {time.time() - t:.0f}s {''.join(map(str, col))}\n")
        print(f"n={n}: colouring found in {time.time() - t:.0f}s", flush=True)
