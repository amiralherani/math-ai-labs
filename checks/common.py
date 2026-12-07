"""Shared helpers: every check compares a value printed in the book with the value computed here."""
import math

RESULTS = []

def check(cid, section, title_ar, title_en, expected, computed, tol):
    ok = all(abs(e - c) <= tol for e, c in zip(_seq(expected), _seq(computed)))
    RESULTS.append(dict(id=cid, section=section, title_ar=title_ar, title_en=title_en,
                        expected=expected, computed=computed, tol=tol, ok=ok))
    return ok

def _seq(x):
    return list(x) if isinstance(x, (list, tuple)) else [x]

def softmax(z):
    m = max(z)
    ex = [math.exp(v - m) for v in z]
    s = sum(ex)
    return [v / s for v in ex]

def wilson_upper(x, n, z=1.96):
    p = x / n
    den = 1 + z * z / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre + half) / den
