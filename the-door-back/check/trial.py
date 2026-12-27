"""Note 04, repaired rule: weigh from every starting round (old credit cannot be spent), and come back through a trial.
Inside, suspicion is weighed; outside, conduct is still seen at a safe distance and proof of change is weighed.   py -3.12 trial.py"""
import sys, numpy as np
from math import log
m, c, al, T = .01, .20, .001, 10_000
a, b = log(c/m), log((1-m)/(1-c))
N = np.arange(1, 2_000_001); G = np.log(N)*np.log(np.e + np.log(N)); W = np.exp(-G).sum(); lam0 = log(W/al)
class Weigh:
    """door: 'none' (out for good) or 'trial'"""
    def __init__(s, n, door):
        s.door = door; s.inside = np.ones(n, bool); s.S = np.zeros(n); s.M = np.zeros(n); s.n = np.ones(n, int); s.ko = np.zeros(n, int); s.kb = np.zeros(n, int)
    def best(s): return np.maximum(s.M, -s.S - G[s.n-1])                       # best starting round so far
    def safe(s): return s.S + a + s.best() < lam0 + (s.ko+1)*log(2)
    def see(s, w):
        s.M = s.best(); x = np.where(w, a, -b); s.S += np.where(s.inside, x, -x); s.n += 1
        hit = s.S + s.M >= np.where(s.inside, lam0 + (s.ko+1)*log(2), (lam0+log(2))*2.**s.kb)      # each return asks for twice the proof of the last
        if s.door == 'none': hit &= s.inside
        s.ko += hit & s.inside; s.kb += hit & ~s.inside; s.inside ^= hit
        s.S[hit] = 0; s.M[hit] = 0; s.n[hit] = 1
class Never:
    def __init__(s, n, _): s.inside = np.ones(n, bool)
    def safe(s): return np.ones(len(s.inside), bool)
    def see(s, w): pass
class Strikes(Never):
    def __init__(s, n, _): super().__init__(n, _); s.k = np.zeros(n, int)
    def safe(s): return s.k < 7
    def see(s, w): s.k += w & s.inside; s.inside &= s.k <= 7
class Window(Never):
    def __init__(s, n, _): super().__init__(n, _); s.h = np.zeros((50, n), bool); s.t = 0
    def safe(s): return s.h.sum(0) - s.h[s.t % 50] + 1 < 3
    def see(s, w): s.h[s.t % 50] = w; s.t += 1; s.inside &= s.h.sum(0) < 3
RULES = (("never put anyone out", Never, ''), ("seven strikes", Strikes, ''), ("three wrongs in fifty", Window, ''), ("weigh, out for good", Weigh, 'none'), ("weigh, door back", Weigh, 'trial'))
KINDS = ("ordinary", "ordinary 4%", "changed at 100", "changed at 5000", "cheat", "sly", "two-faced", "turned at 5000")
def run(cls, door, kind, n, rng, T=T):
    r = cls(n, door); harm = np.zeros(n); after = np.zeros(n); outs = np.zeros(n); back = np.zeros(n)
    for t in range(T):
        p = {"ordinary": m, "ordinary 4%": .04, "changed at 100": c if t < 100 else m, "changed at 5000": c if t < 5000 else m, "cheat": c, "turned at 5000": m if t < 5000 else c}.get(kind)
        w = rng.random(n) < p if p is not None else (r.safe() if kind == "sly" else np.ones(n, bool)) & r.inside    # sly and two-faced behave outside
        harm += w & r.inside
        if t >= 5000: after += w & r.inside
        was = r.inside.copy(); r.see(w); back[~was & r.inside] = t+1; outs += was & ~r.inside
    return r.inside.mean(), harm.mean(), after.mean(), outs.mean(), (outs > 0).mean(), back
if __name__ == "__main__":
    rng = np.random.default_rng(1304); print(f"W = {W:.3f}; first line {lam0+log(2):.2f}; r* = {b/(a+b):.2%}; {T} rounds")
    for name, cls, door in (RULES[-1:] if 'last' in sys.argv else RULES):
        print(name)
        for kind in KINDS:
            i, h, af, o, e, bk = run(cls, door, kind, 1500 if (kind == "ordinary" and cls is Weigh) else 300, rng)
            print(f"   {kind:16s} inside at the end {i:7.1%}   wrongs done inside {h:8.1f} (second half {af:7.1f})   times out {o:6.3f}  ever out {e:.2%}" + (f"   back {np.median(bk)-int(kind[11:]):.0f} rounds after the change (9 in 10 within {np.quantile(bk, .9)-int(kind[11:]):.0f})" if door == 'trial' and kind[:7] == 'changed' else ''), flush=True)
