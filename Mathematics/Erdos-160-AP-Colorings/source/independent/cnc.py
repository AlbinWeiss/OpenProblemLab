# Cube-and-conquer driver. usage: cnc.py n k logfile [solver] [budget] [depth0] [maxminutes]
# A node = string of colours (digits) for the first len positions of order(n) (middle-outward),
# in restricted-growth form (each colour <= 1 + max of earlier colours; first is 0).
# Node outcomes written to the log:
#   INVALID  : the partial colouring already violates a 4-AP inside the assigned positions (direct check)
#   UNSAT    : SAT solver proved formula + cube unsatisfiable
#   SPLIT    : replaced by ALL children node+c, c = 0..min(k-1, max+1)
#   SAT      : colouring found (direct-checked)
import sys, time, multiprocessing as mp
from pysat.solvers import Solver
import core

def children(node, k):
    mx = max(map(int, node)) if node else -1
    return [node + str(c) for c in range(min(k-1, mx+1) + 1)]

def partial_invalid(node, o, n):
    col = {o[j]: node[j] for j in range(len(node))}
    for ap in AP:
        if all(i in col for i in ap) and len({col[i] for i in ap}) < 3:
            return True
    return False

def norm(t):
    m = {}; out = []
    for ch in t:
        if ch not in m: m[ch] = str(len(m))
        out.append(m[ch])
    return ''.join(out)

def sympruned(node, n):
    # reflection i -> n+1-i swaps order positions (0,1),(2,3),.. (n even) or (1,2),(3,4),.. (n odd)
    L = len(node); off = n % 2
    if L < 2 or (L - off) % 2: return False
    t = list(node)
    for j in range(off, L, 2): t[j], t[j+1] = t[j+1], t[j]
    return norm(t) < node

S = None
def init(n, k, solver):
    global S, N, K, O, AP
    N, K = n, k
    cl, X, O = core.build(n, k, True, False)
    AP = core.aps(n)
    S = Solver(name=solver, bootstrap_with=cl)

def work(args):
    node, budget = args
    t = time.time()
    if partial_invalid(node, O, N):
        return node, 'INVALID', 0, 0.0, None
    assum = [(O[j]-1)*K + int(node[j]) + 1 for j in range(len(node))]
    c0 = S.accum_stats()['conflicts']
    S.conf_budget(budget)
    r = S.solve_limited(assumptions=assum, expect_interrupt=False)
    nc = S.accum_stats()['conflicts'] - c0
    dt = time.time() - t
    if r is True:
        col = core.decode(S.get_model(), N, K)
        assert core.check(col, N, K)
        return node, 'SAT', nc, dt, ''.join(str(col[i]) for i in range(1, N+1))
    if r is False:
        return node, 'UNSAT', nc, dt, None
    return node, 'SPLIT', nc, dt, None

if __name__ == '__main__':
    n, k, logf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    solver = sys.argv[4] if len(sys.argv) > 4 else 'cadical153'
    budget = int(sys.argv[5]) if len(sys.argv) > 5 else 20000
    depth0 = int(sys.argv[6]) if len(sys.argv) > 6 else 8
    maxmin = float(sys.argv[7]) if len(sys.argv) > 7 else 1e9
    REFL = int(sys.argv[8]) if len(sys.argv) > 8 else 1
    NW = int(sys.argv[9]) if len(sys.argv) > 9 else 10
    stop_on_sat = True
    T0 = time.time()
    AP = core.aps(n); o = core.order(n)
    log = open(logf, 'w')
    log.write('# n=%d k=%d solver=%s budget=%d depth0=%d refl=%d order=%s\n' % (n, k, solver, budget, depth0, REFL, o))
    # initial frontier: split without solving down to depth0
    todo = []
    stack = ['']
    cnt = dict(INVALID=0, UNSAT=0, SPLIT=0, SAT=0, SYMPRUNED=0)
    while stack:
        nd = stack.pop()
        if len(nd) < depth0 and len(nd) < n:
            if nd and partial_invalid(nd, o, n):
                log.write('%s INVALID 0 0.0\n' % nd); cnt['INVALID'] += 1
            elif REFL and sympruned(nd, n):
                log.write('%s SYMPRUNED 0 0.0\n' % nd); cnt['SYMPRUNED'] += 1
            else:
                log.write('%s SPLIT 0 0.0\n' % (nd or '-')); cnt['SPLIT'] += 1
                stack.extend(children(nd, k))
        else:
            todo.append(nd)
    print('initial frontier', len(todo), flush=True)
    pool = mp.Pool(NW, initializer=init, initargs=(n, k, solver))
    pending = 0; results = mp.Queue() if False else None
    import queue
    Q = queue.Queue()
    def submit(nd):
        global pending
        if REFL and sympruned(nd, n):
            log.write('%s SYMPRUNED 0 0.0\n' % nd); cnt['SYMPRUNED'] += 1; return
        pending += 1
        pool.apply_async(work, ((nd, budget),), callback=Q.put, error_callback=lambda e: Q.put(('ERR', repr(e), 0, 0, None)))
    todo.sort(key=len)
    for nd in todo: submit(nd)
    sat = None; last = time.time(); cpu = 0.0; aborted = False
    while pending:
        node, st, nc, dt, sol = Q.get()
        pending -= 1
        if node == 'ERR': print('WORKER ERROR', st, flush=True); log.write('# ERROR %s\n' % st); continue
        cnt[st] += 1; cpu += dt
        log.write('%s %s %d %.2f%s\n' % (node, st, nc, dt, ' ' + sol if sol else '')); log.flush()
        if st == 'SAT':
            sat = sol; print('SAT', sol, flush=True)
            if stop_on_sat: break
        if st == 'SPLIT':
            if len(node) >= n: raise RuntimeError('full assignment undecided')
            for ch in children(node, k): submit(ch)
        if time.time() - last > 60:
            last = time.time()
            print('%.0fs pending=%d %s cpu=%.0fs' % (last - T0, pending, cnt, cpu), flush=True)
        if time.time() - T0 > maxmin * 60:
            aborted = True; break
    pool.terminate()
    res = 'SAT' if sat else ('ABORTED pending=%d' % pending if aborted else 'UNSAT')
    log.write('# RESULT %s wall=%.1f cpu=%.1f counts=%s\n' % (res, time.time() - T0, cpu, cnt)); log.close()
    print('RESULT', res, 'wall %.1fs cpu %.1fs' % (time.time() - T0, cpu), cnt, flush=True)
