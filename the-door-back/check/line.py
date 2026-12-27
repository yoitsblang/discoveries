"""Where the line falls under the repaired rule: people who do wrong a fixed share of the time.   py -3.12 line.py"""
import numpy as np
from trial import Weigh
rng = np.random.default_rng(1305); T, n = 20_000, 200
P = np.repeat([.01, .03, .05, .06, .08, .10, .20], n); r = Weigh(len(P), 'trial'); ins = np.zeros((4, len(P))); harm = np.zeros(len(P))
for t in range(T):
    w = rng.random(len(P)) < P; harm += w & r.inside; ins[4*t//T] += r.inside; r.see(w)
print("wrong share | share of time inside, by quarter of 20,000 rounds | times put out | wrongs done inside")
for i, p in enumerate(P[::n]):
    s = slice(i*n, i*n+n); print(f"{p:6.0%}  ", " ".join(f"{x:7.1%}" for x in ins[:, s].mean(1)/(T/4)), f"| {r.ko[s].mean():6.3f} | {harm[s].mean():8.1f}")
