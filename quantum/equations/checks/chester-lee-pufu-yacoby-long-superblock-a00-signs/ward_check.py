"""Exact Ward-identity check of the long N=8 superblock of Chester, Lee, Pufu and Yacoby.

Source: arXiv:1406.4814v3, Appendix C, long multiplet (Delta, j)_{(A,0)}^{[0000]}, Eqs. (A22long)-(A00long).
The LaTeX of those equations is read verbatim from clpy-appC-long-block.tex (same directory) and parsed
mechanically, so no coefficient is retyped by hand.

For rational Delta and integer j the script expands every conformal block in Jack polynomials
(CLPY Appendix A, normalization r_00 = 4^-Delta), assembles G = sum_ab A_ab Y_ab(sigma, tau) with
sigma = alpha*alphabar, tau = (alpha-1)(alphabar-1), and evaluates the Dolan-Gallot-Sokatchev identity
(x d_x - 1/2 alpha d_alpha) G |_{alpha = 1/x} = 0 as an exact power series in x, xbar, alphabar
(Python Fractions). Every coefficient up to total degree N is exact (no truncation error).

Usage: python3 ward_check.py      (Python 3 with sympy; about 10 s)
"""
import os, re
from fractions import Fraction as Fr
from math import comb, factorial
import sympy as sp
from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
                                        implicit_multiplication, convert_xor)

HERE = os.path.dirname(os.path.abspath(__file__))
D, J = sp.symbols('D j')

# ---------------------------------------------------------------- parse the printed LaTeX
def frac_to_div(s):
    """Replace \\frac{a}{b} by ((a)/(b)) with brace matching."""
    while True:
        i = s.find('\\frac')
        if i < 0:
            return s
        def group(k):
            assert s[k] == '{'
            depth = 0
            for m in range(k, len(s)):
                depth += {'{': 1, '}': -1}.get(s[m], 0)
                if depth == 0:
                    return s[k + 1:m], m + 1
        a, k = group(i + 5)
        b, k = group(k)
        s = s[:i] + '((' + a + ')/(' + b + '))' + s[k:]

def parse_channels(tex):
    tex = tex.replace('(\\Delta+j +7))}', '(\\Delta+j +7)}')          # stray ')' in the printed A00 (cosmetic)
    tex = re.sub(r'-\s*\\notag\\\\\s*&\s*-', '-', tex)                  # '-' repeated across a line break
    tex = re.sub(r'\\phantom\{A_\{\d\d\}\(u,v\)\}', '', tex)
    tex = re.sub(r'\\label\{[^}]*\}', '', tex)
    for t in ('\\begin{align}', '\\end{align}', '\\notag', '\\ec', '\\ed', '\\\\', '&'):
        tex = tex.replace(t, ' ')
    tex = tex.replace('\\left(', '(').replace('\\right)', ')').replace('\\Big[', '(').replace('\\Big]', ')')
    tex = tex.replace('\\times', '*').replace('\\Delta', 'D')
    tex = re.sub(r'(\d)j', r'\1 j', tex)                              # '2j' would parse as a complex literal
    def gsym(m):
        a = int(m.group(1)) if m.group(1) else 0
        b = int(m.group(2).replace(' ', '')) if m.group(2) else 0
        return ' * G_%s_%s ' % (('m%d' % -a) if a < 0 else a, ('m%d' % -b) if b < 0 else b)
    tex = re.sub(r'g_\{D\s*(?:\+\s*(\d+))?\s*,\s*j\s*([+-]\s*\d+)?\s*\}\(u,v\)', gsym, tex)
    parts = re.split(r'A_\{(\d\d)\}\(u,v\)\s*=', tex)[1:]
    out = {}
    tr = standard_transformations + (implicit_multiplication, convert_xor)
    for name, body in zip(parts[0::2], parts[1::2]):
        body = ' '.join(frac_to_div(body).replace('{', '(').replace('}', ')').split())
        body = body.strip()
        if body.startswith('*'):
            body = '1 ' + body                                    # A_00 starts with a bare g_{Delta,j}
        gs = sorted(set(re.findall(r'G_\w+', body)))
        loc = {g: sp.Symbol(g) for g in gs}
        loc.update({'D': D, 'j': J})
        expr = parse_expr(body, local_dict=loc, transformations=tr)
        terms = {}
        for g in gs:                                                # the RHS is linear in the blocks
            a, b = (-int(t[1:]) if t.startswith('m') else int(t) for t in g.split('_')[1:])
            terms[(a, b)] = expr.xreplace({loc[h]: (1 if h == g else 0) for h in gs})
        # spot check of linearity at a rational point with random block values
        pt = {D: sp.Rational(37, 11), J: sp.Integer(6)}
        vals = {loc[g]: sp.Rational(k + 2, 3 * k + 7) for k, g in enumerate(gs)}
        assert expr.xreplace({**pt, **vals}) == sum(terms[k].xreplace(pt) * v for k, v in
                   zip([(lambda t: tuple(-int(x[1:]) if x.startswith('m') else int(x) for x in t))(g.split('_')[1:]) for g in gs],
                       vals.values()))
        out[name] = terms
    return out

with open(os.path.join(HERE, 'clpy-appC-long-block.tex')) as f:
    PRINTED = parse_channels(f.read())

CORRECTED = {k: dict(v) for k, v in PRINTED.items()}
CORRECTED['00'][(4, -4)] = PRINTED['00'][(4, -4)] * (D - J + 5) * (D - J - 6) / ((D - J - 5) * (D - J + 6))
CORRECTED['00'][(8, 0)] = PRINTED['00'][(8, 0)] * (D - J - 6) / (D - J + 6)

# ---------------------------------------------------------------- exact series machinery
def legendre_coeffs(l):          # P_l(t) = sum_k c_k t^(l-2k)
    return [Fr((-1) ** k * factorial(2 * l - 2 * k), 2 ** l * factorial(k) * factorial(l - k) * factorial(l - 2 * k))
            for k in range(l // 2 + 1)]

def block(Db, ell, shift, N, h):
    """g_{Db,ell}(x,xb) / [4^-Delta (x xb)^((Delta-j)/2)] as {(p,q): Fraction}, total degree <= N.
    shift = Db - Delta (integer); the twist offset (Db-ell)/2 - (Delta-j)/2 is an integer."""
    eps = Fr(1, 2)
    L1, L2 = (Db + ell) / 2, (Db - ell) / 2
    base = L2 - h                              # integer offset of (x xb) power
    assert base.denominator == 1
    base = int(base)
    lead = ell + 2 * base                      # total degree of the leading Jack polynomial
    M = N - lead
    if M < 0:
        return {}
    rh = {(0, 0): Fr(1, 4 ** shift)}
    poch = lambda a, n: 1 if n == 0 else poch(a, n - 1) * (a + n - 1)
    out = {}
    for s in range(M + 1):
        for m in range(s + 1):
            n = s - m
            l = ell + m - n
            if (m, n) != (0, 0):
                if l < 0:
                    rh[(m, n)] = Fr(0); continue
                den = m * (m + Db + ell - 1) + n * (n + Db - ell - 2 * eps - 1)
                v = Fr(0)
                if m > 0: v += Fr(l) / (l - eps) * rh.get((m - 1, n), 0)
                if n > 0: v += Fr(l + 1) / (l + 1 + eps) * rh.get((m, n - 1), 0)
                rh[(m, n)] = v / den
            r = poch(L1, m) ** 2 * poch(L2 - eps, n) ** 2 * rh[(m, n)]
            if r == 0: continue
            # P_{L1+m, L2+n} = sum_k c_k (x xb)^(L2+n+k) ((x+xb)/2)^(l-2k)
            for k, ck in enumerate(legendre_coeffs(l)):
                e, p = base + n + k, l - 2 * k
                cf = r * ck / 2 ** p
                for t in range(p + 1):
                    key = (e + t, e + p - t)
                    out[key] = out.get(key, 0) + cf * comb(p, t)
    return out

al, alb = sp.symbols('al alb')
sig, tau = al * alb, (al - 1) * (alb - 1)
Y = {'00': 1, '10': sig - tau, '11': sig + tau - sp.Rational(1, 4),
     '20': sig**2 + tau**2 - 2*sig*tau - sp.Rational(1, 3)*(sig + tau) + sp.Rational(1, 21),
     '21': sig**2 - tau**2 - sp.Rational(2, 5)*(sig - tau),
     '22': sig**2 + tau**2 + 4*sig*tau - sp.Rational(2, 3)*(sig + tau) + sp.Rational(1, 15)}
Ycoef = {k: {mon: Fr(int(c.p), int(c.q)) for mon, c in sp.Poly(sp.expand(v), al, alb).terms()} for k, v in Y.items()}

def ward_residual(chan, Dv, jv, N):
    """x^2 * [(x d_x - 1/2 al d_al) G]_{al=1/x} / [4^-D (x xb)^h], coefficients of total degree <= N."""
    h = (Dv - jv) / 2
    res = {}
    for ab, terms in chan.items():
        A = {}
        for (a, b), c in terms.items():
            cv = c.xreplace({D: sp.Rational(Dv.numerator, Dv.denominator), J: sp.Integer(jv)})
            assert cv.is_Rational
            if cv == 0: continue
            assert jv + b >= 0, 'negative spin with nonzero coefficient'
            cv = Fr(int(cv.p), int(cv.q))
            for key, val in block(Dv + a, jv + b, a, N, h).items():
                A[key] = A.get(key, 0) + cv * val
        for (i, k), y in Ycoef[ab].items():
            for (p, q), v in A.items():
                tgt = (p + 2 - i, q, k)
                if tgt[0] + tgt[1] > N: continue
                res[tgt] = res.get(tgt, 0) + y * (h + p - Fr(i, 2)) * v
    return res

# ---------------------------------------------------------------- run
if __name__ == '__main__':
    print('parsed channels and number of conformal blocks:', {k: len(v) for k, v in PRINTED.items()})
    for jv in (0, 2, 4, 6):
        N = jv + 12
        for Dv in (Fr(jv) + 1 + Fr(1, 3), Fr(jv) + Fr(11, 2), Fr(jv) + Fr(37, 5)):
            out = []
            for name, chan in (('corrected', CORRECTED), ('printed', PRINTED)):
                r = ward_residual(chan, Dv, jv, N)
                nz = {k: v for k, v in r.items() if v != 0}
                if not nz:
                    out.append('%s: all %d coefficients = 0' % (name, len(r)))
                else:
                    kmin = min(nz, key=lambda t: (t[0] + t[1], t))
                    out.append('%s: %d of %d nonzero, first at x^%d xb^%d ab^%d = %s'
                               % (name, len(nz), len(r), *kmin, float(nz[kmin])))
            print('j=%d Delta=%s N=%d | %s | %s' % (jv, Dv, N, out[0], out[1]))
    # unitarity-range signs of the two A00 coefficients (Delta > j+1)
    x = sp.Symbol('x', positive=True)                      # x = Delta - j - 1 > 0
    for name, chan in (('printed', PRINTED), ('corrected', CORRECTED)):
        for key in ((4, -4), (8, 0)):
            c = sp.factor(chan['00'][key].subs(D, J + 1 + x))
            print(name, 'A00 coefficient of g_{Delta+%d,j%+d}:' % key, c)
    # CLPY Eqs. (4.9) and (4.12) of arXiv v3 (TeX label BpExmp): -1/128 lim_{j->0} lim_{Delta->-2+cj} of the long block. The only source of g_{6,0} in A00 is
    # the g_{Delta+8,j} term, and of g_{4,0} in A20 the g_{Delta+6,j} term. Compare their ratio with CLPY's printed ratio
    # [128(2c-1)(c+1)/(18375c(c-1))] / [8(2c-1)(c+1)/(45c(c-1))] = 48/1225.
    c = sp.Symbol('c')
    lim = lambda e: sp.limit(sp.factor(e.subs(D, -2 + c * J)), J, 0)
    a20 = lim(PRINTED['20'][(6, 0)])
    for name, chan in (('printed', PRINTED), ('corrected', CORRECTED)):
        print(name, 'ratio of g_{6,0} in A00 to g_{4,0} in A20 in the (B,+) limit:',
              sp.simplify(lim(chan['00'][(8, 0)]) / a20), '(CLPY (4.9),(4.12): 48/1225)')
