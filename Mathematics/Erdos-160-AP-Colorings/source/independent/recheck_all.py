# Re-prove EVERY UNSAT leaf of a cnc log with a different solver (default glucose4), fresh solver per
# leaf, CNF WITHOUT symmetry-breaking clauses and with the extra equality-variable encoding.
# usage: recheck_all.py log n k out [solver] [workers]
import sys, re, time, multiprocessing as mp
from pysat.solvers import Solver
import core
def init(n, k, sv, o_):
    global CL, X, O, SV
    CL, X, _ = core.build(n, k, False, True); O = o_; SV = sv
def work(nd):
    t = time.time()
    with Solver(name=SV, bootstrap_with=CL) as s:
        r = s.solve(assumptions=[X(O[j], int(nd[j])) for j in range(len(nd))])
    return nd, r, time.time() - t
if __name__ == '__main__':
    logf, n, k, outf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    sv = sys.argv[5] if len(sys.argv) > 5 else 'glucose4'
    nw = int(sys.argv[6]) if len(sys.argv) > 6 else 8
    lines = open(logf).read().split('\n')
    o = [int(x) for x in re.search(r'order=\[(.*)\]', lines[0]).group(1).split(',')]
    un = [l.split()[0] for l in lines[1:] if l and l[0] != '#' and l.split()[1] == 'UNSAT']
    T0 = time.time(); bad = 0; done = 0; cpu = 0
    with mp.Pool(nw, initializer=init, initargs=(n, k, sv, o)) as pool, open(outf, 'w') as out:
        for nd, r, dt in pool.imap_unordered(work, un, chunksize=4):
            done += 1; cpu += dt; bad += bool(r)
            out.write('%s %s %.2f\n' % (nd, 'UNSAT' if not r else 'SAT!!', dt))
            if done % 2000 == 0: out.flush(); print(done, len(un), '%.0fs' % (time.time() - T0), flush=True)
        out.write('# DONE leaves=%d disagreements=%d wall=%.1f cpu=%.1f\n' % (len(un), bad, time.time() - T0, cpu))
    print('DONE leaves=%d rechecked=%d disagreements=%d wall=%.1fs cpu=%.1fs' % (len(un), done, bad, time.time() - T0, cpu))
