"""Independent implementation of the Table 2 rank certificates (Supplement Theorem 1).

Differences from the research script check_cubic_single_observability.py:
  * no python-flint: pure Python Fractions; own polynomial class; own exact rank (fraction-free over Fractions);
  * the seed is parsed from the Lean source CubicFormalSeed.lean (own regex parser), and the two repairs
    (distances 15 and 20) are re-derived from the text of Paper 04, Section 2 (19x19 system), not from the research script;
  * bracket [P,Q]=lambda is verified through distance 30 on the repaired pair by a general operator product;
  * the linearisation is formed by a general product of operators t^s f(E) in dict form, for the full expression
    delta(Q^2 - P^3) = Q v + v Q - (P P u + P u P + u P P); the vanishing of ALL Euler coefficients of degree >= 9
    is asserted (the research script does not assert it), then rows 8,6,4 are read off;
  * dependence on r is recovered by exact Newton interpolation with extra sample points checked.
Run:  python -X utf8 indep_table2.py [lean_seed_file]
Prints the six rank rows and PASS; exits non-zero on mismatch.
"""
import re, sys
from fractions import Fraction as Fr
from math import comb

# ---------------------------------------------------------------- polynomials as lists of Fractions
def trim(a):
    while a and a[-1] == 0: a.pop()
    return a
def padd(a, b):
    n = max(len(a), len(b)); return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])
def psub(a, b):
    n = max(len(a), len(b)); return trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])
def pmul(a, b):
    if not a or not b: return []
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): out[i + j] += x * y
    return trim(out)
def pscal(a, c): return trim([c * x for x in a])
def pshift(a, s):
    """a(x+s)"""
    s = Fr(s); out = [Fr(0)] * len(a)
    for k, c in enumerate(a):
        if c:
            for i in range(k + 1): out[i] += c * comb(k, i) * s ** (k - i)
    return trim(out)
def pev(a, v):
    r = Fr(0)
    for c in reversed(a): r = r * v + c
    return r
def ppow(a, n):
    r = [Fr(1)]
    for _ in range(n): r = pmul(r, a)
    return r
X = [Fr(0), Fr(1)]

# ---------------------------------------------------------------- operators  {shift: Euler polynomial}: t^s f(E)
def omul(A, B, maxshift):
    out = {}
    for s, f in A.items():
        for u, g in B.items():
            if s + u > maxshift: continue
            out[s + u] = padd(out.get(s + u, []), pmul(pshift(f, u), g))   # t^s f(E) t^u g(E) = t^{s+u} f(E+u) g(E)
    return out
def oadd(A, B, c=1):
    out = dict(A)
    for s, f in B.items(): out[s] = padd(out.get(s, []), pscal(f, Fr(c)))
    return out

# ---------------------------------------------------------------- seed from the Lean source
class PolyEval:
    """Evaluate a Horner expression symbolically as a coefficient list."""
    def __init__(self, c=None): self.c = c if c is not None else [Fr(0), Fr(1)]
    def _w(self, o): return o.c if isinstance(o, PolyEval) else trim([Fr(o)])
    def __add__(self, o): return Wrap(padd(self.c, self._w(o)))
    __radd__ = __add__
    def __mul__(self, o): return Wrap(pmul(self.c, self._w(o)))
    __rmul__ = __mul__
def Wrap(c): return PolyEval(c)
def _fix(rows): return {k: v.c if isinstance(v, PolyEval) else trim([Fr(v)]) for k, v in rows.items()}
# make plain Fractions combine with PolyEval
Fr_orig = Fr
class _F(Fr_orig):
    def __mul__(self, o):
        return PolyEval.__rmul__(o, self) if isinstance(o, PolyEval) else Fr_orig.__mul__(self, o)
    def __add__(self, o):
        return PolyEval.__radd__(o, self) if isinstance(o, PolyEval) else Fr_orig.__add__(self, o)
    def __rmul__(self, o):
        return PolyEval.__rmul__(o, self) if isinstance(o, PolyEval) else Fr_orig.__rmul__(self, o)
    def __radd__(self, o):
        return PolyEval.__radd__(o, self) if isinstance(o, PolyEval) else Fr_orig.__radd__(self, o)

def load(path):
    global Fr
    src = open(path, encoding='utf8').read()
    res = {}
    for shape in ('Consecutive', 'Gapped'):
        block = src.split('namespace ' + shape + '\n')[1].split('end ' + shape)[0]
        rows = {}
        for name, expr in re.findall(r'def ([pq]\d+) \(x : ℚ\) : ℚ := ([^\n]+)', block):
            e = re.sub(r'\((-?\d+)/(\d+)\)', r'_F(\1,\2)', expr)
            e = re.sub(r'\((-?\d+)\)', r'_F(\1)', e)
            v = eval(e, {'_F': _F, 'x': PolyEval()})
            rows[name] = v.c if isinstance(v, PolyEval) else trim([Fr_orig(v)])
        assert len(rows) == 10, len(rows)
        res[shape] = {k: [Fr_orig(c) for c in v] for k, v in rows.items()}
    return res

# ---------------------------------------------------------------- P, Q as operators; bracket
def build(rows, nmax):
    P = {5 * n - 4: rows['p%d' % (5 * n)] for n in range(nmax + 1)}
    Q = {5 * n - 6: rows['q%d' % (5 * n)] for n in range(nmax + 1)}
    return P, Q
def bracket_row(P, Q, d):
    """coefficient (Euler polynomial) of t^{d-10} in [P,Q]"""
    PQ = omul(P, Q, d - 10); QP = omul(Q, P, d - 10)
    return psub(PQ.get(d - 10, []), QP.get(d - 10, []))

# ---------------------------------------------------------------- repair (Paper 04, Section 2)
def direction(op, power, d):
    base = [Fr(1 - (4 if op == 'p' else 6) + d), Fr(2)]       # 2X + 1 + d - 4 (or 6)
    return ppow(base, power)
P_DIRS = (0, 2, 4); Q_DIRS = (1, 3, 5, 7)
def solve(A, b):
    """exact Gauss-Jordan over Fractions; A square nonsingular"""
    n = len(A); M = [row[:] + [bb] for row, bb in zip(A, b)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[piv] = M[piv], M[c]
        iv = 1 / M[c][c]; M[c] = [x * iv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]
def repair(rows, r, lam):
    """Alter the seven coordinates at r, six at r+5, six at r+10 so that the bracket vanishes at r, r+5, r+10."""
    rows = {k: list(v) for k, v in rows.items()}
    top = max(int(k[1:]) for k in rows)
    nmax = max(top, r + 10) // 5
    for n in range(nmax + 1):
        for op in 'pq': rows.setdefault('%s%d' % (op, 5 * n), [])
    cols = []   # (op, dist, power)
    for s, start in enumerate((r, r + 5, r + 10)):
        for pw in P_DIRS: cols.append(('p', start, pw))
        for pw in Q_DIRS:
            if pw == 7 and s > 0: continue          # the 7th (q^7) direction is altered only at r
            cols.append(('q', start, pw))
    assert len(cols) == 7 + 6 + 6
    # linear map built directly: bracket is bilinear -> effect of adding a term to P is [term, Q_old], to Q is [P_old, term]
    P0, Q0 = build(rows, nmax)
    system = []; rhs = []
    for j, d in enumerate((r, r + 5, r + 10)):
        res = bracket_row(P0, Q0, d)
        res = padd(res, [] if d != 10 else [-lam])
        cs = []
        for col in cols:
            op, start, pw = col
            f = direction(op, pw, start)
            if op == 'p': t = psub(omul({start - 4: f}, Q0, d - 10).get(d - 10, []), omul(Q0, {start - 4: f}, d - 10).get(d - 10, []))
            else: t = psub(omul(P0, {start - 6: f}, d - 10).get(d - 10, []), omul({start - 6: f}, P0, d - 10).get(d - 10, []))
            cs.append(t)
        for y in range(7 if j == 2 else 6):
            xv = Fr(y + 9 - d, 2)
            system.append([pev(c, xv) for c in cs]); rhs.append(-pev(res, xv))
    # 19 unknowns, 6+6+7 = 19 equations
    assert len(system) == 19
    sol = solve(system, rhs)
    for c, col in zip(sol, cols):
        op, start, pw = col
        key = '%s%d' % (op, start)
        rows[key] = padd(rows.get(key, []), pscal(direction(op, pw, start), c))
    return rows

# ---------------------------------------------------------------- linearisation
def lin_rows(P, Q, j, r, levels=5):
    """rows (Euler coefficients 8,6,4) of delta(Q^2-P^3) for u = t^{r-4} prod_{i<j}(E-i)(E+r-4+j-i) in P and the
    unique v (shift grid r-6+5n, degree <= 2j+3) killing all coefficients of degree >= 9."""
    pr = [Fr(1)]
    for i in range(j): pr = pmul(pr, pmul([Fr(-i), Fr(1)], [Fr(r - 4 + j - i), Fr(1)]))
    u = {r - 4: pr}
    top = r - 12 + 5 * (levels - 1)
    t1 = omul(omul(P, P, 10 ** 6), u, top)
    t2 = omul(omul(P, u, 10 ** 6), P, top)
    t3 = omul(omul(u, P, 10 ** 6), P, top)
    R = oadd(oadd(t1, t2), t3)
    v = {}
    for n in range(levels):
        s = r - 6 + 5 * n
        v[s] = []
    # solve level by level, highest degree first (Q has leading coefficient 1 * x^9 at level 0)
    for n in range(levels):
        s = r - 6 + 5 * n; out = r - 12 + 5 * n
        for k in range(2 * j + 3, -1, -1):
            lhs = padd(omul(Q, {a: b for a, b in v.items() if b}, top).get(out, []),
                       omul({a: b for a, b in v.items() if b}, Q, top).get(out, []))
            rem = psub(R.get(out, []), lhs)
            c = rem[9 + k] / 2 if len(rem) > 9 + k else Fr(0)
            if c: v[s] = padd(v[s], pscal(ppow(X, k), c))
    vv = {a: b for a, b in v.items() if b}
    L = oadd(omul(Q, vv, top), omul(vv, Q, top))
    out_rows = []
    for n in range(levels):
        out = r - 12 + 5 * n
        e = psub(L.get(out, []), R.get(out, []))
        assert all((e[i] if i < len(e) else 0) == 0 for i in range(9, 60)), ('high rows do not vanish', j, r, n)
        out_rows.append([e[i] if i < len(e) else Fr(0) for i in (8, 6, 4)])
    return out_rows

def interpolate_newton(values):
    """values at integers 0..m -> polynomial (list) in the variable x"""
    vs = list(values); out = []; basis = [Fr(1)]; fact = 1
    for k in range(len(values)):
        out = padd(out, pscal(basis, vs[0] / fact))
        vs = [b - a for a, b in zip(vs, vs[1:])]
        basis = pmul(basis, [Fr(-k), Fr(1)]); fact *= (k + 1)
    return out

def system(P, Q, slots, levels=5):
    ops = {}
    for j in slots:
        npts = 4 + 2 * j + 4 + 3                       # max degree + 1 + 2 extra check points
        vals = [lin_rows(P, Q, j, r, levels) for r in range(npts)]
        for n in range(levels):
            for l in range(3):
                deg = 4 + 2 * j + 2 * l
                op = interpolate_newton([v[n][l] for v in vals[:deg + 1]])
                for rr in range(deg + 1, npts): assert pev(op, rr) == vals[rr][n][l], ('degree bound violated', j, n, l)
                ops[j, n, l] = op
    return ops

def matrices(ops, slots, cap, levels=5):
    mats = [[] for _ in range(levels)]
    for l in range(3):
        for k in range(cap - 4 - 2 * l + 1):
            for n in range(levels):
                row = []
                for j in slots:
                    f = pmul(ppow([Fr(5 * n), Fr(1)], k), ops[j, n, l])
                    row.extend(f[i] if i < len(f) else Fr(0) for i in range(cap + 2 * j + 1))
                mats[n].append(row)
    return mats

def exact_rank(rows):
    M = [r[:] for r in rows]; rank = 0; ncols = len(M[0]) if M else 0
    for c in range(ncols):
        piv = None
        for r in range(rank, len(M)):
            if M[r][c] != 0: piv = r; break
        if piv is None: continue
        M[rank], M[piv] = M[piv], M[rank]
        pv = M[rank][c]
        for r in range(rank + 1, len(M)):
            if M[r][c] != 0:
                f = M[r][c] / pv
                M[r] = [a - f * b for a, b in zip(M[r], M[rank])]
        rank += 1
    return rank

def block_rank(mats, s):
    m, n = len(mats[0]), len(mats[0][0]); zero = [Fr(0)] * n
    arr = []
    for i in range(s):
        for a in range(m):
            row = []
            for j in range(s):
                row += mats[i - j][a] if j <= i else zero
            arr.append(row)
    return exact_rank(arr)

EXPECT = {('Consecutive', 'a'): (4, 119, 165, 46), ('Consecutive', 'b'): (5, 167, 215, 48), ('Consecutive', 'c'): (5, 193, 249, 56),
          ('Gapped', 'a'): (3, 76, 122, 46), ('Gapped', 'b'): (4, 123, 171, 48), ('Gapped', 'c'): (5, 196, 252, 56)}

if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'CubicFormalSeed.lean')
    seeds = load(path)
    lam = {'Consecutive': Fr(-351, 56), 'Gapped': Fr(-6831, 56)}
    ok = True
    for shape, rows in seeds.items():
        print('seed', shape, 'lambda', lam[shape])
        # the Lean seed satisfies the bracket through distance 20
        P, Q = build(rows, 4)
        for d in range(0, 21, 5):
            assert bracket_row(P, Q, d) == ([lam[shape]] if d == 10 else []), ('seed bracket', shape, d)
        for r in (15, 20):
            rows = repair(rows, r, lam[shape])
        P, Q = build(rows, 6)
        for d in range(0, 35, 5):
            assert bracket_row(P, Q, d) == ([lam[shape]] if d == 10 else []), ('repaired bracket', shape, d)
        print(' repaired pair: [P,Q] = lambda through distance 30; p15 leading coeff', rows['p15'][4], ' q15 lead', rows['q15'][7])
        P, Q = build(rows, 4)
        for fixed, slots in (('a', (1, 0)), ('b', (2, 0)), ('c', (2, 1))):
            cap = 24 if fixed == 'c' else 21
            depth, lo_e, hi_e, cols_e = EXPECT[shape, fixed]
            mats = matrices(system(P, Q, slots), slots, cap)
            cols = len(mats[0][0]); lo = block_rank(mats, depth - 1); hi = block_rank(mats, depth)
            print(' ', shape, 'fixed', fixed, 'cap', cap, 'depth', depth, 'ranks', lo, hi, 'columns', cols, flush=True)
            if (lo, hi, cols) != (lo_e, hi_e, cols_e) or hi - lo != cols: ok = False; print('   MISMATCH vs Table 2')
    print('PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)
