"""Independent test of Lemma F(B): no non-integral first resonance at a finite nonzero point,
for each of the nine adjoint-symmetric pole types (Supplement Theorem 9 / Theorem 5 step 2c).

Different from the research script check_cubic_puiseux.py in these respects:
 * own enumeration of the closed semimodules S = N minus holes of <4,6,9>;
 * the unknown perturbations are written in the ordinary adjoint-parity form
   (delta P = x^(r-6) f(E), f even in w = E+(r-5)/2 of degree <= 4; delta Q odd of degree <= 7;
   delta V even of degree <= 2), NOT in the research basis (2T+1+u)^j;
 * ALL coefficient equations in E of the three linearised brackets are used (not selected rows);
 * sympy/Fractions only (no python-flint); own polynomial arithmetic in (E, r).
Linearised identities at the first non-integral distance r > 0:
   [dP,Q0]+[P0,dQ]=0, [dP,V0]+[P0,dV]=0, [dQ,V0]+[Q0,dV]=0   (P0=x^-6 p(E), Q0=x^-9 q(E), V0=x^-4 v(E)).
(the right-hand sides 2Q, 3P^2, lambda sit at integral distance or earlier, as in the supplement).
Claim tested: for every complex r with r not in Z the 9 unknowns are forced to vanish, i.e. the
coefficient matrix has rank 9. Method: rank 9 over Q(r); the rank-drop locus is contained in the root set
of the gcd of several 9x9 minors; every non-integral root of that gcd is tested by exact rank
(over Q for rational roots, over Q[r]/(factor) for irreducible nonlinear factors).
"""
import sys, itertools, random
from fractions import Fraction
import sympy as sp

E, r = sp.symbols('E r')
gaps = [1, 2, 3, 5, 7, 11]


def types():
    out = []
    for size in range(7):
        for holes in itertools.combinations(gaps, size):
            S = lambda k: k >= 0 and k not in holes
            if any(S(k) and not S(k + m) for k in range(40) for m in (4, 6, 9)):
                continue
            roots = {m: [k - size for k in range(12 + m) if S(k) and not S(k - m)] for m in (4, 6, 9)}
            assert all(len(v) == m for m, v in roots.items()), (holes, roots)
            if any(sorted(m - 1 - x for x in v) != sorted(v) for m, v in roots.items()):
                continue
            out.append((holes, roots))
    return out


def prod(rts):
    f = sp.Integer(1)
    for a in rts:
        f *= (E - a)
    return sp.expand(f)


def sh(F, a):  # F(E+a)
    return sp.expand(F.subs(E, E + a))


def comm(a, F, b, G):
    """[x^a F(E), x^b G(E)] = x^(a+b) (F(E+b) G(E) - G(E+a) F(E))."""
    return sp.expand(sh(F, b) * G - sh(G, a) * F)


def build(roots):
    p, q, v = prod(roots[6]), prod(roots[9]), prod(roots[4])
    cols = []
    wP = E + (r - 6 + 1) / sp.Integer(2)
    wQ = E + (r - 9 + 1) / sp.Integer(2)
    wV = E + (r - 4 + 1) / sp.Integer(2)
    for i in range(3):
        cols.append((sp.expand(wP ** (2 * i)), 0, 0))
    for i in range(4):
        cols.append((0, sp.expand(wQ ** (2 * i + 1)), 0))
    for i in range(2):
        cols.append((0, 0, sp.expand(wV ** (2 * i))))
    eqs = []
    for dP, dQ, dV in cols:
        e1 = e2 = e3 = sp.Integer(0)
        if dP != 0:
            e1 += comm(r - 6, dP, -9, q)
            e2 += comm(r - 6, dP, -4, v)
        if dQ != 0:
            e1 += comm(-6, p, r - 9, dQ)
            e3 += comm(r - 9, dQ, -4, v)
        if dV != 0:
            e2 += comm(-6, p, r - 4, dV)
            e3 += comm(-9, q, r - 4, dV)
        eqs.append((e1, e2, e3))
    rows = []
    for e in range(3):
        polys = [sp.Poly(c[e], E) for c in eqs]
        deg = max(pp.degree() for pp in polys)
        for h in range(deg + 1):
            rows.append([sp.Poly(sp.expand(pp.coeff_monomial(E ** h)), r) for pp in polys])
    return rows


def fr(x):
    x = sp.Rational(x)
    return Fraction(int(x.p), int(x.q))


def numrows(rows, idx, x):
    return [[fr(c.eval(x)) for c in rows[i]] for i in idx]


def rank_frac(M):
    M = [row[:] for row in M]
    rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(rk + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def det_frac(M):
    n = len(M)
    M = [row[:] for row in M]
    d = Fraction(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            if M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d


def minor_poly(rows, idx, deg):
    xs = list(range(-3, deg + 4))
    ys = []
    for x in xs:
        d = det_frac(numrows(rows, idx, x))
        ys.append(sp.Rational(d.numerator, d.denominator))
    return sp.Poly(sp.interpolate(list(zip(xs, ys)), r), r)


def rank_mod(rows, f):
    """Rank over Q[r]/(f), f irreducible."""
    fp = sp.Poly(f, r, domain='QQ')
    M = [[c.rem(fp) for c in row] for row in rows]
    rk = 0
    for col in range(9):
        piv = next((i for i in range(rk, len(M)) if not M[i][col].is_zero), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = sp.Poly(sp.invert(M[rk][col].as_expr(), fp.as_expr(), r), r, domain='QQ')
        for i in range(rk + 1, len(M)):
            if not M[i][col].is_zero:
                v = (M[i][col] * inv).rem(fp)
                M[i] = [(a - v * b).rem(fp) for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def main():
    ts = types()
    print("closed adjoint-symmetric types found:", len(ts))
    assert len(ts) == 9
    ok = True
    random.seed(1)
    pt = sp.Rational(7, 3)
    sel = [int(a) for a in sys.argv[1:]] or list(range(len(ts)))
    print('running types', sel)
    for idx, (holes, roots) in enumerate(ts):
        if idx not in sel:
            continue
        rows = build(roots)
        nz = [i for i, row in enumerate(rows) if any(not c.is_zero for c in row)]
        assert rank_frac(numrows(rows, nz, pt)) == 9
        order = sorted(nz, key=lambda i: max(c.degree() for c in rows[i] if not c.is_zero))
        subsets = []
        for trial in range(60):
            cand = order[:] if trial == 0 else random.sample(order, len(order))
            chosen = []
            for i in cand:
                if rank_frac(numrows(rows, chosen + [i], pt)) == len(chosen) + 1:
                    chosen.append(i)
                if len(chosen) == 9:
                    break
            if sorted(chosen) not in subsets:
                subsets.append(sorted(chosen))
            if len(subsets) >= 4:
                break
        G = None
        for sset in subsets:
            deg = sum(max((rows[i][j].degree() for i in sset if not rows[i][j].is_zero), default=0) for j in range(9))
            m = minor_poly(rows, sset, deg)
            assert not m.is_zero
            G = m if G is None else sp.Poly(sp.gcd(G.as_expr(), m.as_expr()), r)
        facs = sp.factor_list(G.as_expr(), r)[1]
        bad = []
        for fac, mult in facs:
            fp = sp.Poly(fac, r)
            if fp.degree() == 1:
                c1, c0 = fp.all_coeffs()
                root = -c0 / c1
                if root.q != 1:
                    if rank_frac(numrows(rows, nz, root)) < 9:
                        bad.append((root, 'rank<9'))
            elif rank_mod([rows[i] for i in nz], fac) < 9:
                bad.append((fac, 'rank<9 mod factor'))
        print("holes", holes, "subsets", len(subsets), "gcd degree", G.degree(),
              "factors", [(f, m) for f, m in facs], "non-integral rank drops:", bad, flush=True)
        if bad:
            ok = False
    # positive control: the ordinary type (no holes) has kernel dimension 3 at r = 2 (research audit) and
    # nonzero kernel at other integral resonances; the test therefore does see kernels when they exist.
    rows0 = build(ts[0][1])
    nz0 = [i for i, row in enumerate(rows0) if any(not c.is_zero for c in row)]
    ctrl = {rr: 9 - rank_frac(numrows(rows0, nz0, rr)) for rr in (1, 2, 3, 4, 6)}
    print("positive control, ordinary type: kernel dimension at r =", ctrl)
    assert ctrl[2] == 3
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
